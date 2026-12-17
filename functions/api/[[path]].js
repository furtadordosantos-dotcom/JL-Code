import bcrypt from 'bcryptjs';
import { drawQuestions, drawChallenges, publicSession, gradeTheory, gradePractice, finalScore, EXAM_DURATION_MS, EXAM_GRACE_MS, PASS_PERCENT } from './exam-engine.js';
import { exerciseCatalog } from './exercise-catalog.js';

const plans = {
  BETA: { price: 12990, name: 'Plano Beta', description: 'Acesso ao Plano Beta JL Code por 15 dias' },
  PRO: { price: 19990, name: 'Plano Pro', description: 'Acesso ao Plano Pro JL Code por 15 dias' }
};
const INFINITEPAY_CHECKOUT_URL = 'https://api.checkout.infinitepay.io/links';
const INFINITEPAY_CHECK_URL = 'https://api.checkout.infinitepay.io/payment_check';
const PLAN_PERIOD_DAYS = 15;
const PLAN_DURATION_MS = PLAN_PERIOD_DAYS * 24 * 60 * 60 * 1000;
function subscriptionTerms(planCode, periods) {
  const quantity = Number(periods);
  if (!plans[planCode] || !Number.isSafeInteger(quantity) || quantity < 1) throw Error('Quantidade de períodos inválida.');
  if (planCode === 'BETA' && quantity !== 1) throw Error('O Plano Beta é um curso de 15 dias, somente HTML, sem certificado: um único período de R$ 129,90 no total.');
  const amountCents = plans[planCode].price * quantity;
  const accessDays = PLAN_PERIOD_DAYS * quantity;
  if (!Number.isSafeInteger(amountCents) || !Number.isSafeInteger(accessDays)) throw Error('Quantidade de períodos inválida.');
  return { periods: quantity, accessDays, amountCents };
}
/* ===== Exercícios profissionais: progresso, pontos e gabarito ===== */
const exerciseById = new Map(exerciseCatalog.map((exercise) => [exercise.id, exercise]));
const hasProAccess = (u) => isAdmin(u) || (u.plan === 'PRO' && u.payment_status === 'CONFIRMED');
let exerciseTablesReady = null;
function ensureExerciseTables(env) {
  if (!exerciseTablesReady) {
    exerciseTablesReady = env.DB.batch([
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS exercise_progress (
        user_id INTEGER NOT NULL,
        exercise_id TEXT NOT NULL,
        completed INTEGER NOT NULL DEFAULT 0,
        attempts INTEGER NOT NULL DEFAULT 0,
        hints_used INTEGER NOT NULL DEFAULT 0,
        points INTEGER NOT NULL DEFAULT 0,
        first_completed_at TEXT,
        last_attempt_at TEXT,
        PRIMARY KEY (user_id, exercise_id)
      )`),
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS exercise_activity (
        user_id INTEGER NOT NULL,
        day TEXT NOT NULL,
        PRIMARY KEY (user_id, day)
      )`)
    ]).catch((error) => { exerciseTablesReady = null; throw error; });
  }
  return exerciseTablesReady;
}

/* ===== Nova prova final: sessões sorteadas, rascunho e correção no servidor ===== */
let examTablesReady = null;
function ensureExamTables(env) {
  if (!examTablesReady) {
    examTablesReady = env.DB.batch([
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS final_exam_sessions (
        id TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL,
        status TEXT NOT NULL DEFAULT 'IN_PROGRESS',
        questions_json TEXT NOT NULL,
        challenges_json TEXT NOT NULL,
        answers_json TEXT NOT NULL DEFAULT '{}',
        code_json TEXT NOT NULL DEFAULT '{}',
        started_at TEXT NOT NULL,
        expires_at TEXT NOT NULL,
        submitted_at TEXT,
        theory_percent REAL,
        practice_percent REAL,
        percentage REAL,
        result_json TEXT
      )`),
      env.DB.prepare('CREATE INDEX IF NOT EXISTS idx_final_exam_sessions_user ON final_exam_sessions(user_id, status)')
    ]).catch((error) => { examTablesReady = null; throw error; });
  }
  return examTablesReady;
}
async function activeExamSession(env, userId) {
  await ensureExamTables(env);
  return env.DB.prepare("SELECT * FROM final_exam_sessions WHERE user_id=? AND status='IN_PROGRESS' ORDER BY started_at DESC LIMIT 1").bind(userId).first();
}
const exerciseDay = (date = new Date()) => new Date(date.getTime() - 3 * 60 * 60 * 1000).toISOString().slice(0, 10);
async function exerciseProgressMap(env, userId) {
  const rows = (await env.DB.prepare('SELECT exercise_id,completed,attempts,hints_used,points,first_completed_at,last_attempt_at FROM exercise_progress WHERE user_id=?').bind(userId).all()).results;
  const map = {};
  for (const row of rows) map[row.exercise_id] = { completed: !!row.completed, attempts: row.attempts, hintsUsed: row.hints_used, points: row.points, firstCompletedAt: row.first_completed_at, lastAttemptAt: row.last_attempt_at };
  return map;
}
async function exerciseSummary(env, userId) {
  const totals = await env.DB.prepare('SELECT COALESCE(SUM(points),0) points, COALESCE(SUM(completed),0) completed FROM exercise_progress WHERE user_id=?').bind(userId).first();
  const days = (await env.DB.prepare('SELECT day FROM exercise_activity WHERE user_id=? ORDER BY day DESC LIMIT 400').bind(userId).all()).results.map((row) => row.day);
  const daySet = new Set(days);
  let streak = 0;
  const cursor = new Date(`${exerciseDay()}T12:00:00Z`);
  if (!daySet.has(exerciseDay())) cursor.setUTCDate(cursor.getUTCDate() - 1);
  while (daySet.has(cursor.toISOString().slice(0, 10))) { streak += 1; cursor.setUTCDate(cursor.getUTCDate() - 1); }
  return { points: Number(totals.points) || 0, completed: Number(totals.completed) || 0, total: exerciseCatalog.length, streak };
}
async function recordExerciseAttempt(env, userId, exercise, completed, hintsUsed) {
  await ensureExerciseTables(env);
  const existing = await env.DB.prepare('SELECT * FROM exercise_progress WHERE user_id=? AND exercise_id=?').bind(userId, exercise.id).first();
  const nowIso = now();
  const firstCompletion = completed && !(existing && existing.completed);
  const points = firstCompletion ? exercise.points : (existing ? existing.points : 0);
  await env.DB.batch([
    env.DB.prepare(`INSERT INTO exercise_progress (user_id,exercise_id,completed,attempts,hints_used,points,first_completed_at,last_attempt_at)
      VALUES (?,?,?,?,?,?,?,?)
      ON CONFLICT(user_id,exercise_id) DO UPDATE SET
        completed=MAX(completed,excluded.completed),
        attempts=attempts+1,
        hints_used=MAX(hints_used,excluded.hints_used),
        points=excluded.points,
        first_completed_at=COALESCE(first_completed_at,excluded.first_completed_at),
        last_attempt_at=excluded.last_attempt_at`)
      .bind(userId, exercise.id, completed ? 1 : 0, 1, Math.max(0, Math.min(3, Number(hintsUsed) || 0)), points, completed ? nowIso : null, nowIso),
    env.DB.prepare('INSERT OR IGNORE INTO exercise_activity (user_id,day) VALUES (?,?)').bind(userId, exerciseDay())
  ]);
  const row = await env.DB.prepare('SELECT * FROM exercise_progress WHERE user_id=? AND exercise_id=?').bind(userId, exercise.id).first();
  return { completed: !!row.completed, attempts: row.attempts, hintsUsed: row.hints_used, points: row.points, firstCompletedAt: row.first_completed_at, lastAttemptAt: row.last_attempt_at };
}
function publicExercise(exercise, userId) {
  const { solution, solutionNote, answer, explanation, blanks, lines, ...rest } = exercise;
  const pub = { ...rest, allowed: true };
  if (exercise.type === 'fill') pub.blankCount = (blanks || []).length;
  if (exercise.type === 'order') {
    // Embaralha de forma determinística por aluno+exercício, sem revelar a ordem certa.
    const shuffled = [...(lines || [])];
    let seed = 0;
    const key = `${userId}:${exercise.id}`;
    for (let i = 0; i < key.length; i += 1) seed = (seed * 31 + key.charCodeAt(i)) >>> 0;
    for (let i = shuffled.length - 1; i > 0; i -= 1) {
      seed = (seed * 1103515245 + 12345) >>> 0;
      const j = seed % (i + 1);
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    if (shuffled.every((line, index) => line === lines[index]) && shuffled.length > 1) [shuffled[0], shuffled[1]] = [shuffled[1], shuffled[0]];
    pub.lines = shuffled;
  }
  return pub;
}
const normalizeAnswer = (value) => String(value ?? '').trim().replace(/\s+/g, ' ').toLowerCase();

const json = (value, status = 200, headers = {}) => new Response(JSON.stringify(value), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers } });
const now = () => new Date().toISOString();
const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const emailLayout = (content) => `<!doctype html><html lang="pt-BR"><body style="margin:0;background:#07111f;font-family:Arial,Helvetica,sans-serif;color:#eaf3ff"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="padding:28px 12px"><tr><td align="center"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="max-width:560px;background:#0d1d33;border:1px solid #24476f;border-radius:18px;overflow:hidden"><tr><td align="center" style="padding:26px 24px 8px"><img src="https://jlcode.pages.dev/logo-jlcode.jpg" width="112" height="112" alt="JL Code" style="display:block;border-radius:56px;border:2px solid #2687ff"><h1 style="margin:16px 0 0;font-size:26px;color:#ffffff">JL Code</h1><p style="margin:6px 0 0;color:#66caff;font-weight:700;letter-spacing:1px;font-size:12px">CRIAR · APRENDER · EVOLUIR</p></td></tr><tr><td style="padding:22px 32px 34px;color:#dceaff;font-size:16px;line-height:1.6">${content}<p style="margin:28px 0 0;color:#9db2cc;font-size:13px">Se você não solicitou esta ação, pode ignorar este e-mail.</p></td></tr></table></td></tr></table></body></html>`;
function cookie(request, name) { return request.headers.get('cookie')?.split(';').map(x => x.trim()).find(x => x.startsWith(`${name}=`))?.slice(name.length + 1); }
function b64(data) { return btoa(String.fromCharCode(...new Uint8Array(data))).replaceAll('+','-').replaceAll('/','_').replaceAll('=',''); }
function ub64(value) { const raw = atob(value.replaceAll('-','+').replaceAll('_','/') + '==='.slice((value.length + 3) % 4)); return Uint8Array.from(raw, c => c.charCodeAt(0)); }
async function sha(value) { return b64(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(value))); }
async function key(secret) { return crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name:'HMAC', hash:'SHA-256' }, false, ['sign','verify']); }
async function sessionToken(id, secret) { const header=btoa('{"alg":"HS256","typ":"JWT"}').replaceAll('=',''); const body=btoa(JSON.stringify({sub:id,exp:Math.floor(Date.now()/1000)+604800})).replaceAll('=',''); const data=`${header}.${body}`; return `${data}.${b64(await crypto.subtle.sign('HMAC', await key(secret), new TextEncoder().encode(data)))}`; }
async function session(request, env) { try { const value=cookie(request,'jlcode_session'); if(!value) return null; const [a,b,s]=value.split('.'); if(!a||!b||!s||!(await crypto.subtle.verify('HMAC',await key(env.JWT_SECRET),ub64(s),new TextEncoder().encode(`${a}.${b}`)))) return null; const payload=JSON.parse(new TextDecoder().decode(ub64(b))); return payload.exp > Date.now()/1000 ? Number(payload.sub) : null; } catch { return null; } }
const lifetimeProEmails = new Set(['julianolucas004@gmail.com']);
const planTechnologies = (plan) => plan === 'PRO' ? ['HTML','CSS','JAVASCRIPT'] : plan === 'BETA' ? ['HTML'] : [];
function accessStatements(env, userId, plan) {
  const enabled = planTechnologies(plan);
  const disabled = ['HTML','CSS','JAVASCRIPT'].filter((technology) => !enabled.includes(technology));
  return [
    ...enabled.map((technology) => env.DB.prepare("INSERT INTO accesses (user_id,course,technology,status) VALUES (?,?,?,'ACTIVE') ON CONFLICT(user_id,technology) DO UPDATE SET status='ACTIVE'").bind(userId,technology,technology)),
    ...disabled.map((technology) => env.DB.prepare("INSERT INTO accesses (user_id,course,technology,status) VALUES (?,?,?,'BLOCKED') ON CONFLICT(user_id,technology) DO UPDATE SET status='BLOCKED'").bind(userId,technology,technology))
  ];
}
async function syncScheduledPlan(env, account) {
  if (!account || lifetimeProEmails.has(String(account.email).toLowerCase())) return account;
  const active = await env.DB.prepare("SELECT * FROM plan_access_periods WHERE user_id=? AND starts_at<=? AND ends_at>? ORDER BY starts_at DESC LIMIT 1").bind(account.id,now(),now()).first();
  if (active) {
    const keepStartedAt = account.plan === active.plan_code && account.payment_status === 'CONFIRMED' && account.plan_started_at;
    if (account.plan !== active.plan_code || account.payment_status !== 'CONFIRMED' || account.plan_ends_at !== active.ends_at || (!keepStartedAt && account.plan_started_at !== active.starts_at)) {
      await env.DB.batch([
        env.DB.prepare("UPDATE users SET plan=?, payment_status='CONFIRMED', plan_started_at=?, plan_ends_at=? WHERE id=?").bind(active.plan_code,keepStartedAt ? account.plan_started_at : active.starts_at,active.ends_at,account.id),
        ...accessStatements(env,account.id,active.plan_code)
      ]);
      return env.DB.prepare('SELECT * FROM users WHERE id=?').bind(account.id).first();
    }
    return account;
  }
  if (account.payment_status==='CONFIRMED'&&account.plan_ends_at&&Date.parse(account.plan_ends_at)<=Date.now()) {
    await env.DB.batch([
      env.DB.prepare("UPDATE users SET plan='FREE', payment_status='EXPIRED' WHERE id=?").bind(account.id),
      env.DB.prepare("UPDATE accesses SET status='EXPIRED' WHERE user_id=?").bind(account.id)
    ]);
    return env.DB.prepare('SELECT * FROM users WHERE id=?').bind(account.id).first();
  }
  return account;
}
async function user(env,id) {
  let account=await env.DB.prepare('SELECT * FROM users WHERE id=?').bind(id).first();
  if(!account) return account;
  if(lifetimeProEmails.has(String(account.email).toLowerCase())) {
    if(account.plan!=='PRO'||account.payment_status!=='CONFIRMED'||account.plan_ends_at!==null) {
      await env.DB.batch([
        env.DB.prepare("UPDATE users SET plan='PRO', payment_status='CONFIRMED', plan_started_at=COALESCE(plan_started_at, ?), plan_ends_at=NULL WHERE id=?").bind(now(),account.id),
        ...['HTML','CSS','JAVASCRIPT'].map(t=>env.DB.prepare("INSERT INTO accesses (user_id,course,technology,status) VALUES (?,?,?,'ACTIVE') ON CONFLICT(user_id,technology) DO UPDATE SET status='ACTIVE'").bind(account.id,t,t))
      ]);
      account=await env.DB.prepare('SELECT * FROM users WHERE id=?').bind(id).first();
    }
    return account;
  }
  return syncScheduledPlan(env,account);
}
function allowed(u) { return u.payment_status === 'CONFIRMED' ? u.plan === 'PRO' ? ['HTML','CSS','JAVASCRIPT'] : u.plan === 'BETA' ? ['HTML'] : [] : []; }
function isAdmin(u) { return String(u?.email || '').toLowerCase() === 'julianolucas004@gmail.com'; }
async function finalExamEligibility(env,u) { const started=Date.parse(u.plan_started_at||u.created_at); const paidPeriods=Number((await env.DB.prepare("SELECT COALESCE(SUM(periods),0) periods FROM payments WHERE user_id=? AND plan_code='PRO' AND status='CONFIRMED'").bind(u.id).first()).periods)||0; const eligible=isAdmin(u)||(u.plan==='PRO'&&u.payment_status==='CONFIRMED'&&Date.now()-started>=85*86400000&&paidPeriods>=6); const lastFailed=await env.DB.prepare("SELECT created_at FROM final_exam_attempts WHERE user_id=? AND status='FAILED' ORDER BY id DESC LIMIT 1").bind(u.id).first(); const retryAt=!isAdmin(u)&&lastFailed?new Date(Date.parse(lastFailed.created_at)+86400000).toISOString():null; return {eligible,started,paidPeriods,payments:paidPeriods,daysActive:Math.max(0,Math.floor((Date.now()-started)/86400000)),retryAt,canAttempt:isAdmin(u)||!retryAt||Date.now()>=Date.parse(retryAt)}; }
function publicUser(u) { return { id:u.id,name:u.name,email:u.email,plan:u.plan,paymentStatus:u.payment_status,allowedTechnologies:allowed(u),planStartedAt:u.plan_started_at,planEndsAt:u.plan_ends_at,isAdmin:isAdmin(u) }; }
async function mail(env,to,subject,html) { if(!env.BREVO_API_KEY || !env.EMAIL_FROM) throw Error('O envio de e-mail não está configurado.'); const r=await fetch('https://api.brevo.com/v3/smtp/email',{method:'POST',headers:{'api-key':env.BREVO_API_KEY,'content-type':'application/json','accept':'application/json'},body:JSON.stringify({sender:{name:'JL Code',email:env.EMAIL_FROM},to:[{email:to}],subject,htmlContent:html})}); const data=await r.json().catch(()=>({})); if(!r.ok) throw Error(data.message || data.code || 'O Brevo recusou o envio.'); }
async function requireUser(context) { const id=await session(context.request,context.env); if(!id) return null; return user(context.env,id); }
async function createVerification(env,u,origin) { await env.DB.prepare('DELETE FROM email_verifications WHERE user_id=? AND used_at IS NULL').bind(u.id).run(); const token=crypto.randomUUID()+crypto.randomUUID(); await env.DB.prepare('INSERT INTO email_verifications (user_id,token_hash,expires_at) VALUES (?,?,?)').bind(u.id,await sha(token),new Date(Date.now()+86400000).toISOString()).run(); const link=`${origin}/api/auth/verify-email?token=${encodeURIComponent(token)}`; await mail(env,u.email,'Confirme seu cadastro — JL Code',emailLayout(`<p>Olá, ${escapeHtml(u.name)}.</p><p>Seu cadastro foi criado com sucesso. Confirme seu e-mail para ativar a sua conta:</p><p style="text-align:center;margin:28px 0"><a href="${link}" style="display:inline-block;background:#2687ff;color:#ffffff;text-decoration:none;border-radius:9px;padding:13px 22px;font-weight:700">CONFIRMAR MEU E-MAIL</a></p><p style="font-size:13px;color:#9db2cc">Este link é válido por 24 horas. Use sempre o botão do e-mail mais recente.</p>`)); }
function topic(message) { const text=message.toLowerCase(); if(/\b(css|flexbox|grid|stylesheet|estilo|seletor|box model|media query|responsiv)/.test(text)) return 'CSS'; if(/\b(javascript|js\b|dom|array|função|funcao|variável|variavel|objeto|evento|api|fetch|loop)/.test(text)) return 'JAVASCRIPT'; return 'HTML'; }
function betaAnswerLeaks(answer) {
  return /<\/?(?:script|style)\b|\b(?:const|let|var|function|addEventListener|querySelector|document\.|window\.|fetch\(|localStorage|sessionStorage|onclick\s*=|onchange\s*=|@media|display\s*:|color\s*:|margin\s*:|padding\s*:|font-family\s*:|grid-template|flex(?:-direction|-wrap|-grow|-shrink)?\s*:)/i.test(String(answer || ''));
}
function betaHtmlOnlyFallback(message) {
  const request = escapeHtml(String(message || '').slice(0, 140));
  return `Você está usando o Plano Beta; vou ajudar somente na parte de HTML. Sobre “${request}”, comece criando a estrutura da página com títulos, campos, botões e áreas de resultado em HTML. Para aparência, interações e comportamentos, assine o Plano Pro para estudar CSS e JavaScript com a IA Gabriela.`;
}

async function createPasswordReset(env,u,origin) {
  await env.DB.prepare('DELETE FROM password_reset_tokens WHERE user_id=? AND used_at IS NULL').bind(u.id).run();
  const token=crypto.randomUUID()+crypto.randomUUID();
  await env.DB.prepare('INSERT INTO password_reset_tokens (user_id,token_hash,expires_at) VALUES (?,?,?)').bind(u.id,await sha(token),new Date(Date.now()+3600000).toISOString()).run();
  await mail(env,u.email,'Redefina sua senha — JL Code',emailLayout(`<p>Olá, ${escapeHtml(u.name)}.</p><p>Recebemos um pedido para redefinir a senha da sua conta JL Code.</p><p style="text-align:center;margin:28px 0"><a href="${origin}/login.html?redefinir=1&amp;token=${encodeURIComponent(token)}" style="display:inline-block;background:#2687ff;color:#ffffff;text-decoration:none;border-radius:9px;padding:13px 22px;font-weight:700">REDEFINIR MINHA SENHA</a></p><p style="font-size:13px;color:#9db2cc">Este link expira em uma hora e pode ser usado uma única vez.</p>`));
}

function apiOrigin(env, url) { return String(env.APP_URL || url.origin).replace(/\/$/, ''); }
function infinitePayConfigured(env) { return Boolean(env.INFINITEPAY_HANDLE); }
async function infinitePayRequest(endpoint, payload) {
  const response=await fetch(endpoint,{method:'POST',headers:{'content-type':'application/json','accept':'application/json'},body:JSON.stringify(payload)});
  const data=await response.json().catch(()=>({}));
  if(!response.ok) throw Error(data.message||data.error||'A InfinitePay não conseguiu criar ou confirmar o checkout.');
  return data;
}
async function activateInfinitePayOrder(env, order, payment) {
  if(order.status==='PAID') return order;
  if(!payment?.success||payment.paid!==true||Number(payment.amount)!==Number(order.amount_cents)) throw Error('A InfinitePay ainda não confirmou este pagamento com o valor correto.');
  const method=String(payment.capture_method||'').toLowerCase()==='credit_card'?'CARD':'PIX';
  const account=await user(env,order.user_id);
  const periods=Number(order.periods)||1;
  const accessDays=Number(order.access_days)||PLAN_PERIOD_DAYS;
  const currentEnd=Date.parse(account?.plan_ends_at||'');
  const hasActiveAccess=Number.isFinite(currentEnd)&&currentEnd>Date.now();
  if (hasActiveAccess) {
    await env.DB.prepare("INSERT INTO plan_access_periods (user_id,plan_code,starts_at,ends_at) SELECT ?,?,?,? WHERE NOT EXISTS (SELECT 1 FROM plan_access_periods WHERE user_id=?)")
      .bind(account.id,account.plan,account.plan_started_at||now(),account.plan_ends_at,account.id).run();
  }
  const queued = await env.DB.prepare("SELECT ends_at FROM plan_access_periods WHERE user_id=? AND ends_at>? ORDER BY ends_at DESC LIMIT 1").bind(account.id,now()).first();
  const start=new Date(queued?.ends_at||Date.now()).toISOString();
  const end=new Date(Date.parse(start)+accessDays*24*60*60*1000).toISOString();
  const paid=await env.DB.prepare("UPDATE payment_orders SET status='PAID', transaction_nsu=?, invoice_slug=COALESCE(invoice_slug,?), receipt_url=?, capture_method=?, confirmed_at=?, expires_at=? WHERE id=? AND status='PENDING'")
    .bind(String(payment.transaction_nsu||order.transaction_nsu||''),String(payment.slug||payment.invoice_slug||order.invoice_slug||'')||null,String(payment.receipt_url||order.receipt_url||'')||null,String(payment.capture_method||order.capture_method||'')||null,now(),end,order.id).run();
  if(!paid.meta.changes) return env.DB.prepare('SELECT * FROM payment_orders WHERE id=?').bind(order.id).first();
  await env.DB.batch([
    env.DB.prepare("INSERT OR IGNORE INTO payments (user_id,plan_code,amount_cents,periods,access_days,method,status,transaction_id) VALUES (?,?,?,?,?,?,?,?)").bind(order.user_id,order.plan_code,order.amount_cents,periods,accessDays,method,'CONFIRMED',String(payment.transaction_nsu||order.order_nsu)),
    env.DB.prepare("INSERT OR IGNORE INTO plan_access_periods (user_id,payment_order_id,plan_code,starts_at,ends_at) VALUES (?,?,?,?,?)").bind(order.user_id,order.id,order.plan_code,start,end)
  ]);
  await syncScheduledPlan(env,await env.DB.prepare('SELECT * FROM users WHERE id=?').bind(order.user_id).first());
  return env.DB.prepare('SELECT * FROM payment_orders WHERE id=?').bind(order.id).first();
}
async function verifyInfinitePayOrder(env, order, details) {
  if(order.status==='PAID') return order;
  const transaction_nsu=String(details.transaction_nsu||'').trim();
  const slug=String(details.slug||details.invoice_slug||order.invoice_slug||'').trim();
  if(!transaction_nsu||!slug) throw Error('Dados de confirmação do pagamento incompletos.');
  const payment=await infinitePayRequest(INFINITEPAY_CHECK_URL,{handle:env.INFINITEPAY_HANDLE,order_nsu:order.order_nsu,transaction_nsu,slug});
  return activateInfinitePayOrder(env,order,{...payment,transaction_nsu,slug,receipt_url:details.receipt_url||''});
}

/* ===== Dashboard da área do aluno: GET /api/student/dashboard (somente leitura) =====
   Retorna apenas dados do próprio aluno autenticado. Nenhum dado é inventado:
   tudo vem de users/accesses/apostilas/user_apostila_access/exercise_progress/
   exercise_activity/ai_conversations/final_exam_attempts/final_exam_sessions/
   certificates/payments. Definições dos cálculos:
   - Apostila "aberta": progress_percent > 0 (abrir o PDF marca 5). "Concluída":
     progress_percent >= 100 (hoje nada grava 100, então tende a ficar 0).
   - Tecnologia da apostila: prefixo do slug (html-/css-/javascript-), com
     fallback para o nome do curso.
   - Próxima aula: primeira apostila não aberta, na ordem HTML -> CSS ->
     JAVASCRIPT e número crescente, restrita às tecnologias liberadas no plano.
     Se todas as liberadas já foram abertas, é a última aberta (mais recente).
   - Atividade de 7 dias: contagem de registros reais datados por dia no fuso
     -3 (mesmo exerciseDay da sequência). Apostilas contam pela última abertura
     (last_opened_at guarda só a mais recente de cada apostila), exercícios pela
     última tentativa e pela primeira conclusão, IA pela data da pergunta.
   - Missão do dia: metas medidas nos registros de hoje (fuso -3), sem pontos
     de recompensa. Pro: abrir 1 apostila, concluir 3 exercícios, perguntar à
     Gabriela. Beta (sem exercícios): abrir 1 apostila, abrir 2 apostilas no
     total e perguntar à Gabriela. Sem acesso ativo, a lista vem vazia.
   - Medalhas (12): primeira apostila aberta; primeira pergunta à Gabriela;
     10/50/100 exercícios concluídos; 7/30 dias de sequência usando a MAIOR
     sequência histórica de exercise_activity (não só a atual); trilhas HTML,
     CSS e JavaScript completas = todas as apostilas da trilha abertas
     (progresso = abertas/total da trilha); primeira tentativa na prova final;
     certificado emitido.
   - Nível: xp = pontos dos exercícios + 10 por exercício concluído;
     nível = floor(sqrt(xp/100)) + 1 (nível n começa em 100*(n-1)^2 de xp).
   - Progresso geral: Pro = média entre % de apostilas liberadas abertas e %
     de exercícios concluídos; Beta = só % de apostilas HTML abertas; sem
     acesso ativo = 0. */
const DASHBOARD_TECHNOLOGIES = ['HTML', 'CSS', 'JAVASCRIPT'];
const DASHBOARD_LEVEL_TITLES = ['Iniciante', 'Explorador', 'Construtor', 'Desenvolvedor', 'Especialista', 'Mestre', 'Lenda'];
function apostilaTechnology(row) {
  const slug = String(row.slug || '').toLowerCase();
  if (slug.startsWith('html')) return 'HTML';
  if (slug.startsWith('css')) return 'CSS';
  if (slug.startsWith('javascript') || slug.startsWith('js-') || slug.startsWith('js_')) return 'JAVASCRIPT';
  const course = String(row.course || '').toUpperCase();
  if (course.includes('JAVASCRIPT')) return 'JAVASCRIPT';
  if (course.includes('CSS')) return 'CSS';
  if (course.includes('HTML')) return 'HTML';
  return null;
}
function parseTimestamp(value) {
  if (!value) return null;
  const text = String(value);
  const ms = Date.parse(/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}/.test(text) ? `${text.replace(' ', 'T')}Z` : text);
  return Number.isFinite(ms) ? ms : null;
}
const isoOrNull = (value) => { const ms = parseTimestamp(value); return ms === null ? null : new Date(ms).toISOString(); };
const dayKeyOf = (ms) => exerciseDay(new Date(ms));
const percentOf = (current, target) => target > 0 ? Math.min(100, Math.round((current / target) * 1000) / 10) : 0;
function bestStreakOf(activityDays) {
  const days = [...new Set((activityDays || []).filter(Boolean))].sort();
  let best = 0; let run = 0; let previous = null;
  for (const day of days) {
    const ms = Date.parse(`${day}T12:00:00Z`);
    run = previous !== null && ms - previous === 86400000 ? run + 1 : 1;
    if (run > best) best = run;
    previous = ms;
  }
  return best;
}
export function dashboardCalculations(input) {
  const nowMs = input.nowMs;
  const today = dayKeyOf(nowMs);
  const allowedTechnologies = input.allowedTechnologies || [];
  const apostilas = input.apostilas || [];
  const exerciseProgress = input.exerciseProgress || [];
  const aiTimestamps = (input.aiTimestamps || []).map(parseTimestamp).filter((ms) => ms !== null);

  /* Apostilas: totais por tecnologia, próxima aula e última abertura */
  const byTechnology = {};
  for (const technology of DASHBOARD_TECHNOLOGIES) byTechnology[technology] = { total: 0, opened: 0, completed: 0, percentOpened: 0 };
  for (const apostila of apostilas) {
    const bucket = byTechnology[apostila.technology];
    if (!bucket) continue;
    bucket.total += 1;
    if (apostila.progressPercent > 0) bucket.opened += 1;
    if (apostila.progressPercent >= 100) bucket.completed += 1;
  }
  for (const technology of DASHBOARD_TECHNOLOGIES) byTechnology[technology].percentOpened = percentOf(byTechnology[technology].opened, byTechnology[technology].total);
  const apostilaTotals = {
    total: apostilas.length,
    opened: apostilas.filter((a) => a.progressPercent > 0).length,
    completed: apostilas.filter((a) => a.progressPercent >= 100).length
  };
  const lessonOrder = (a, b) => DASHBOARD_TECHNOLOGIES.indexOf(a.technology) - DASHBOARD_TECHNOLOGIES.indexOf(b.technology)
    || (a.number ?? Number.MAX_SAFE_INTEGER) - (b.number ?? Number.MAX_SAFE_INTEGER)
    || String(a.slug).localeCompare(String(b.slug));
  const publicLesson = (a) => a ? { slug: a.slug, title: a.title, technology: a.technology, number: a.number, progressPercent: a.progressPercent } : null;
  const allowedApostilas = apostilas.filter((a) => allowedTechnologies.includes(a.technology)).sort(lessonOrder);
  const upcoming = allowedApostilas.filter((a) => !(a.progressPercent > 0)).slice(0, 4);
  const openedAllowed = allowedApostilas.filter((a) => a.progressPercent > 0);
  const lastOpenedRow = apostilas
    .filter((a) => parseTimestamp(a.lastOpenedAt) !== null)
    .sort((a, b) => parseTimestamp(b.lastOpenedAt) - parseTimestamp(a.lastOpenedAt))[0] || null;
  const lastOpenedAllowedRow = openedAllowed
    .filter((a) => parseTimestamp(a.lastOpenedAt) !== null)
    .sort((a, b) => parseTimestamp(b.lastOpenedAt) - parseTimestamp(a.lastOpenedAt))[0] || openedAllowed[openedAllowed.length - 1] || null;
  const nextLesson = upcoming[0] || lastOpenedAllowedRow;

  /* Exercícios: concluídos por tecnologia e últimas tentativa/conclusão */
  const exerciseByTechnology = {};
  for (const technology of DASHBOARD_TECHNOLOGIES) {
    exerciseByTechnology[technology] = { completed: 0, total: (input.exerciseTotalsByTechnology || {})[technology] || 0 };
  }
  for (const row of exerciseProgress) {
    if (row.completed && exerciseByTechnology[row.technology]) exerciseByTechnology[row.technology].completed += 1;
  }
  const publicExerciseEvent = (row, at) => row ? {
    exerciseId: row.exerciseId, title: row.title, technology: row.technology,
    at: isoOrNull(at), completed: !!row.completed, points: row.completed ? Number(row.points) || 0 : 0
  } : null;
  const lastAttemptRow = exerciseProgress
    .filter((row) => parseTimestamp(row.lastAttemptAt) !== null)
    .sort((a, b) => parseTimestamp(b.lastAttemptAt) - parseTimestamp(a.lastAttemptAt))[0] || null;
  const lastCompletedRow = exerciseProgress
    .filter((row) => row.completed && parseTimestamp(row.firstCompletedAt) !== null)
    .sort((a, b) => parseTimestamp(b.firstCompletedAt) - parseTimestamp(a.firstCompletedAt))[0] || null;
  const bestStreak = bestStreakOf(input.activityDays);

  /* Contagens de hoje e série de 7 dias (fuso -3) */
  const dayKeys = [];
  const cursor = new Date(`${today}T12:00:00Z`);
  for (let i = 6; i >= 0; i -= 1) {
    const day = new Date(cursor.getTime() - i * 86400000).toISOString().slice(0, 10);
    dayKeys.push(day);
  }
  const buckets = new Map(dayKeys.map((day) => [day, { date: day, apostilasOpened: 0, exerciseAttempts: 0, exercisesCompleted: 0, aiQuestions: 0, total: 0 }]));
  const bump = (ms, field) => {
    if (ms === null) return;
    const bucket = buckets.get(dayKeyOf(ms));
    if (bucket) bucket[field] += 1;
  };
  for (const apostila of apostilas) bump(parseTimestamp(apostila.lastOpenedAt), 'apostilasOpened');
  for (const row of exerciseProgress) {
    bump(parseTimestamp(row.lastAttemptAt), 'exerciseAttempts');
    if (row.completed) bump(parseTimestamp(row.firstCompletedAt), 'exercisesCompleted');
  }
  for (const ms of aiTimestamps) bump(ms, 'aiQuestions');
  const activityDays7 = [...buckets.values()].map((bucket) => ({
    ...bucket,
    total: bucket.apostilasOpened + bucket.exerciseAttempts + bucket.aiQuestions
  }));
  const todayBucket = buckets.get(today);
  const aiToday = todayBucket.aiQuestions;

  /* Última atividade geral entre apostila, exercício, IA e prova */
  const candidates = [];
  if (lastOpenedRow) candidates.push({ type: 'apostila', title: lastOpenedRow.title, slug: lastOpenedRow.slug, technology: lastOpenedRow.technology, at: isoOrNull(lastOpenedRow.lastOpenedAt), points: null });
  if (lastCompletedRow) candidates.push({ type: 'exercise', title: lastCompletedRow.title, exerciseId: lastCompletedRow.exerciseId, technology: lastCompletedRow.technology, at: isoOrNull(lastCompletedRow.firstCompletedAt), points: Number(lastCompletedRow.points) || 0 });
  else if (lastAttemptRow) candidates.push({ type: 'exercise', title: lastAttemptRow.title, exerciseId: lastAttemptRow.exerciseId, technology: lastAttemptRow.technology, at: isoOrNull(lastAttemptRow.lastAttemptAt), points: null });
  if (input.aiLastQuestionAt) candidates.push({ type: 'ai', title: 'Pergunta à IA Gabriela', at: isoOrNull(input.aiLastQuestionAt), points: null });
  if (input.examLastAttempt?.at) candidates.push({ type: 'exam', title: 'Prova final', at: isoOrNull(input.examLastAttempt.at), points: null, score: input.examLastAttempt.score ?? null, status: input.examLastAttempt.status ?? null });
  const lastActivity = candidates
    .filter((candidate) => candidate.at)
    .sort((a, b) => Date.parse(b.at) - Date.parse(a.at))[0] || null;

  /* Missão do dia a partir dos registros de hoje */
  const missionItem = (id, title, current, target) => ({ id, title, current: Math.min(current, target), target, done: current >= target });
  let missionItems = [];
  if (allowedTechnologies.length) {
    missionItems = input.isPro
      ? [
        missionItem('open-apostila', 'Abrir 1 apostila hoje', todayBucket.apostilasOpened, 1),
        missionItem('complete-exercises', 'Concluir 3 exercícios hoje', todayBucket.exercisesCompleted, 3),
        missionItem('ask-gabriela', 'Perguntar à Gabriela hoje', aiToday, 1)
      ]
      : [
        missionItem('open-apostila', 'Abrir 1 apostila hoje', todayBucket.apostilasOpened, 1),
        missionItem('open-two-apostilas', 'Abrir 2 apostilas hoje', todayBucket.apostilasOpened, 2),
        missionItem('ask-gabriela', 'Perguntar à Gabriela hoje', aiToday, 1)
      ];
  }

  /* Medalhas calculadas (12) */
  const medal = (id, name, description, tier, current, target) => ({
    id, name, description, tier, unlocked: target > 0 && current >= target,
    current, target, percent: percentOf(current, target)
  });
  const trackMedal = (technology, id, name, tier) => medal(
    id, name, `Abrir todas as apostilas da trilha ${technology === 'JAVASCRIPT' ? 'JavaScript' : technology}`,
    tier, byTechnology[technology].opened, byTechnology[technology].total || 100
  );
  const medals = [
    medal('first-apostila', 'Primeira apostila', 'Abrir a primeira apostila', 'bronze', apostilaTotals.opened, 1),
    medal('first-question', 'Primeira pergunta', 'Fazer a primeira pergunta à IA Gabriela', 'bronze', input.aiTotal || 0, 1),
    medal('exercises-10', 'Aquecendo os dedos', 'Concluir 10 exercícios', 'bronze', input.exercisesCompleted || 0, 10),
    medal('exercises-50', 'Ritmo de código', 'Concluir 50 exercícios', 'silver', input.exercisesCompleted || 0, 50),
    medal('exercises-100', 'Centena de código', 'Concluir 100 exercícios', 'gold', input.exercisesCompleted || 0, 100),
    medal('streak-7', 'Uma semana de foco', 'Estudar exercícios por 7 dias seguidos', 'silver', bestStreak, 7),
    medal('streak-30', 'Um mês de foco', 'Estudar exercícios por 30 dias seguidos', 'gold', bestStreak, 30),
    trackMedal('HTML', 'html-track-complete', 'Trilha HTML completa', 'silver'),
    trackMedal('CSS', 'css-track-complete', 'Trilha CSS completa', 'gold'),
    trackMedal('JAVASCRIPT', 'javascript-track-complete', 'Trilha JavaScript completa', 'neon'),
    medal('exam-attempt', 'Rumo ao certificado', 'Fazer a primeira tentativa na prova final', 'gold', input.examAttempts || 0, 1),
    medal('certificate', 'Certificado JL Code', 'Ser aprovado na prova final e emitir o certificado', 'neon', input.hasCertificate ? 1 : 0, 1)
  ];

  /* Nível a partir de pontos + exercícios concluídos */
  const xp = (Number(input.points) || 0) + (Number(input.exercisesCompleted) || 0) * 10;
  const levelNumber = Math.floor(Math.sqrt(xp / 100)) + 1;
  const currentLevelXp = 100 * (levelNumber - 1) * (levelNumber - 1);
  const nextLevelXp = 100 * levelNumber * levelNumber;
  const level = {
    level: levelNumber,
    title: DASHBOARD_LEVEL_TITLES[Math.min(levelNumber - 1, DASHBOARD_LEVEL_TITLES.length - 1)],
    xp,
    points: Number(input.points) || 0,
    exercisesCompleted: Number(input.exercisesCompleted) || 0,
    currentLevelXp,
    nextLevelXp,
    xpIntoLevel: xp - currentLevelXp,
    xpForNextLevel: nextLevelXp - currentLevelXp,
    progressPercent: percentOf(xp - currentLevelXp, nextLevelXp - currentLevelXp)
  };

  /* Progresso geral */
  const allowedTotal = allowedApostilas.length;
  const allowedOpened = openedAllowed.length;
  const apostilasPercent = percentOf(allowedOpened, allowedTotal);
  const exercisesPercent = input.isPro ? percentOf(input.exercisesCompleted || 0, input.exerciseTotal || 0) : null;
  let overallPercent = 0;
  let basis = 'sem acesso ativo';
  if (allowedTechnologies.length && input.isPro) {
    overallPercent = Math.round(((apostilasPercent + exercisesPercent) / 2) * 10) / 10;
    basis = 'média entre apostilas liberadas abertas e exercícios concluídos';
  } else if (allowedTechnologies.length) {
    overallPercent = apostilasPercent;
    basis = 'apostilas HTML abertas';
  }

  return {
    apostilas: {
      ...apostilaTotals,
      byTechnology,
      nextLesson: publicLesson(nextLesson),
      upcomingLessons: upcoming.map(publicLesson),
      lastOpened: lastOpenedRow ? { ...publicLesson(lastOpenedRow), at: isoOrNull(lastOpenedRow.lastOpenedAt) } : null
    },
    exercises: {
      byTechnology: exerciseByTechnology,
      lastAttempt: publicExerciseEvent(lastAttemptRow, lastAttemptRow?.lastAttemptAt),
      lastCompleted: publicExerciseEvent(lastCompletedRow, lastCompletedRow?.firstCompletedAt),
      bestStreak
    },
    ai: { total: input.aiTotal || 0, today: aiToday, lastQuestionAt: isoOrNull(input.aiLastQuestionAt) },
    activity7Days: { label: 'Atividades registradas', days: activityDays7 },
    lastActivity,
    mission: {
      date: today,
      items: missionItems,
      completedCount: missionItems.filter((item) => item.done).length,
      totalCount: missionItems.length
    },
    medals,
    level,
    overallProgress: { percent: overallPercent, apostilasPercent, exercisesPercent, basis }
  };
}
async function studentDashboard(env, u) {
  const proAccess = hasProAccess(u);
  const allowedTechnologies = isAdmin(u) ? [...DASHBOARD_TECHNOLOGIES] : allowed(u);
  const accesses = (await env.DB.prepare('SELECT technology,status FROM accesses WHERE user_id=?').bind(u.id).all()).results;
  const apostilaRows = (await env.DB.prepare('SELECT a.slug,a.title,a.required_plan,c.name course,COALESCE(ua.progress_percent,0) progress_percent,ua.last_opened_at FROM apostilas a JOIN courses c ON c.id=a.course_id LEFT JOIN user_apostila_access ua ON ua.apostila_id=a.id AND ua.user_id=? ORDER BY a.id').bind(u.id).all()).results;
  const apostilas = apostilaRows.map((row) => {
    const numberMatch = String(row.slug || '').match(/(\d+)\s*$/);
    return {
      slug: row.slug, title: row.title, technology: apostilaTechnology(row),
      number: numberMatch ? Number(numberMatch[1]) : null,
      progressPercent: Number(row.progress_percent) || 0, lastOpenedAt: row.last_opened_at || null
    };
  });

  let summary = { points: 0, completed: 0, total: exerciseCatalog.length, streak: 0 };
  let exerciseProgress = [];
  let activityDays = [];
  if (proAccess) {
    await ensureExerciseTables(env);
    summary = await exerciseSummary(env, u.id);
    const rows = (await env.DB.prepare('SELECT exercise_id,completed,points,first_completed_at,last_attempt_at FROM exercise_progress WHERE user_id=?').bind(u.id).all()).results;
    exerciseProgress = rows.map((row) => {
      const exercise = exerciseById.get(row.exercise_id);
      return {
        exerciseId: row.exercise_id,
        title: exercise?.title || row.exercise_id,
        technology: exercise?.technology || null,
        completed: !!row.completed,
        points: Number(row.points) || 0,
        firstCompletedAt: row.first_completed_at || null,
        lastAttemptAt: row.last_attempt_at || null
      };
    });
    activityDays = (await env.DB.prepare('SELECT day FROM exercise_activity WHERE user_id=? ORDER BY day').bind(u.id).all()).results.map((row) => row.day);
  }
  const exerciseTotalsByTechnology = {};
  for (const exercise of exerciseCatalog) exerciseTotalsByTechnology[exercise.technology] = (exerciseTotalsByTechnology[exercise.technology] || 0) + 1;

  const aiTotals = await env.DB.prepare('SELECT COUNT(*) total, MAX(created_at) last_at FROM ai_conversations WHERE user_id=?').bind(u.id).first();
  const aiRecent = (await env.DB.prepare("SELECT created_at FROM ai_conversations WHERE user_id=? AND date(created_at)>=date('now','-9 days') ORDER BY id DESC LIMIT 5000").bind(u.id).all()).results;

  const eligibility = await finalExamEligibility(env, u);
  const certificateRow = await env.DB.prepare('SELECT certificate_code,status,score_percent,completed_at FROM certificates WHERE user_id=?').bind(u.id).first();
  const certificate = certificateRow ? {
    code: certificateRow.certificate_code, status: certificateRow.status,
    score: certificateRow.score_percent === null ? null : Number(certificateRow.score_percent),
    completedAt: isoOrNull(certificateRow.completed_at)
  } : null;
  const attemptTotals = await env.DB.prepare('SELECT COUNT(*) count, MAX(percentage) best_score FROM final_exam_attempts WHERE user_id=?').bind(u.id).first();
  const lastAttemptRow = await env.DB.prepare('SELECT percentage,status,created_at FROM final_exam_attempts WHERE user_id=? ORDER BY id DESC LIMIT 1').bind(u.id).first();
  let activeSession = null;
  try {
    const active = await activeExamSession(env, u.id);
    if (active && Date.now() <= Date.parse(active.expires_at) + EXAM_GRACE_MS) {
      activeSession = { id: active.id, startedAt: isoOrNull(active.started_at), expiresAt: isoOrNull(active.expires_at) };
    }
  } catch { activeSession = null; }
  const startedMs = Number.isFinite(eligibility.started) ? eligibility.started : null;
  const unlockMs = startedMs === null ? null : startedMs + 85 * 86400000;
  const exam = {
    daysActive: eligibility.daysActive,
    paidPeriods: eligibility.paidPeriods,
    eligible: eligibility.eligible,
    canAttempt: eligibility.eligible && eligibility.canAttempt && !certificate,
    retryAt: eligibility.retryAt,
    daysRemainingTo85: unlockMs === null ? 85 : Math.max(0, Math.ceil((unlockMs - Date.now()) / 86400000)),
    unlockDate: unlockMs === null ? null : new Date(unlockMs).toISOString(),
    certificate,
    attempts: Number(attemptTotals?.count) || 0,
    bestScore: attemptTotals?.best_score === null || attemptTotals?.best_score === undefined ? null : Number(attemptTotals.best_score),
    lastAttempt: lastAttemptRow ? { status: lastAttemptRow.status, score: Number(lastAttemptRow.percentage), at: isoOrNull(lastAttemptRow.created_at) } : null,
    activeSession
  };

  const calculated = dashboardCalculations({
    nowMs: Date.now(),
    isPro: proAccess,
    allowedTechnologies,
    apostilas,
    exerciseProgress,
    exerciseTotalsByTechnology,
    exerciseTotal: exerciseCatalog.length,
    points: summary.points,
    exercisesCompleted: summary.completed,
    activityDays,
    aiTotal: Number(aiTotals?.total) || 0,
    aiTimestamps: aiRecent.map((row) => row.created_at),
    aiLastQuestionAt: aiTotals?.last_at || null,
    examAttempts: exam.attempts,
    examLastAttempt: exam.lastAttempt,
    hasCertificate: !!certificate
  });

  return {
    user: publicUser(u),
    accesses,
    exam,
    apostilas: calculated.apostilas,
    exercises: { proAccess, summary, ...calculated.exercises },
    ai: calculated.ai,
    activity7Days: calculated.activity7Days,
    lastActivity: calculated.lastActivity,
    mission: calculated.mission,
    medals: calculated.medals,
    level: calculated.level,
    overallProgress: calculated.overallProgress,
    generatedAt: now()
  };
}

export async function onRequest(context) {
  const { request, env } = context; const url=new URL(request.url); const path=url.pathname.replace(/^\/api\/?/,'').split('/').filter(Boolean); const method=request.method; const body=method==='GET'||method==='HEAD'?{}:await request.json().catch(()=>({}));
  const auth=async()=>{ const u=await requireUser(context); return u || json({error:'Faça login para continuar.'},401); };
  try {
    if(method==='POST'&&path.join('/')==='auth/forgot-password') {
      const email=String(body.email||'').trim().toLowerCase();
      if(!/^\S+@\S+\.\S+$/.test(email)) return json({error:'Informe um e-mail válido.'},400);
      const u=await env.DB.prepare('SELECT * FROM users WHERE email=?').bind(email).first();
      if(u) await createPasswordReset(env,u,env.APP_URL||url.origin);
      return json({message:'Se este e-mail estiver cadastrado, você receberá um link para redefinir a senha.'});
    }
    if(method==='POST'&&path.join('/')==='auth/reset-password') {
      const token=String(body.token||''), password=String(body.password||'');
      if(!token||password.length<8||password!==body.confirmPassword) return json({error:'Use uma senha de pelo menos 8 caracteres e confirme-a corretamente.'},400);
      const reset=await env.DB.prepare('SELECT * FROM password_reset_tokens WHERE token_hash=? AND used_at IS NULL AND expires_at>?').bind(await sha(token),now()).first();
      if(!reset) return json({error:'Este link é inválido, já foi usado ou expirou.'},400);
      await env.DB.batch([
        env.DB.prepare('UPDATE users SET password_hash=? WHERE id=?').bind(await bcrypt.hash(password,12),reset.user_id),
        env.DB.prepare('UPDATE password_reset_tokens SET used_at=? WHERE id=?').bind(now(),reset.id)
      ]);
      return json({message:'Senha alterada com sucesso. Entre usando sua nova senha.'});
    }
    if(method==='POST'&&path.join('/')==='auth/register') { const name=String(body.name||'').trim(), email=String(body.email||'').trim().toLowerCase(), password=String(body.password||''); if(!name||!/^\S+@\S+\.\S+$/.test(email)||password.length<8||password!==body.confirmPassword) return json({error:'Revise nome, e-mail e senha (mínimo de 8 caracteres).'},400); if(await env.DB.prepare('SELECT id FROM users WHERE email=?').bind(email).first()) return json({error:'Este e-mail já está cadastrado.'},409); const result=await env.DB.prepare('INSERT INTO users (name,email,password_hash) VALUES (?,?,?)').bind(name,email,await bcrypt.hash(password,12)).run(); const u=await user(env,result.meta.last_row_id); try { await createVerification(env,u,env.APP_URL||url.origin); } catch(error) { return json({error:`Conta criada, mas o e-mail não pôde ser enviado: ${error.message}`},502); } return json({message:'Cadastro criado. Confirme seu e-mail antes de entrar.'},201); }
    if(method==='GET'&&path.join('/')==='auth/verify-email') { const row=await env.DB.prepare('SELECT * FROM email_verifications WHERE token_hash=? AND used_at IS NULL AND expires_at>?').bind(await sha(url.searchParams.get('token')||''),now()).first(); if(!row) return new Response('Link inválido ou expirado.',{status:400}); await env.DB.prepare('UPDATE email_verifications SET used_at=? WHERE id=?').bind(now(),row.id).run(); return Response.redirect(`${url.origin}/login.html?verified=1`,302); }
    if(method==='POST'&&path.join('/')==='auth/resend-verification') { const u=await env.DB.prepare('SELECT * FROM users WHERE email=?').bind(String(body.email||'').trim().toLowerCase()).first(); if(!u) return json({message:'Se necessário, enviamos um novo e-mail de confirmação.'}); const verified=await env.DB.prepare('SELECT id FROM email_verifications WHERE user_id=? AND used_at IS NOT NULL').bind(u.id).first(); if(verified) return json({message:'Este e-mail já foi confirmado. Você já pode entrar.'}); await createVerification(env,u,env.APP_URL||url.origin); return json({message:'E-mail de confirmação reenviado. Confira a caixa de entrada e o spam.'}); }
    if(method==='POST'&&path.join('/')==='auth/login') { const u=await env.DB.prepare('SELECT * FROM users WHERE email=?').bind(String(body.email||'').trim().toLowerCase()).first(); if(!u||!(await bcrypt.compare(String(body.password||''),u.password_hash))) return json({error:'E-mail ou senha inválidos.'},401); if(!await env.DB.prepare('SELECT id FROM email_verifications WHERE user_id=? AND used_at IS NOT NULL').bind(u.id).first()) return json({error:'Confirme seu e-mail antes de entrar.'},403); const account=await user(env,u.id); const secure=url.protocol==='https:'?'; Secure':''; return json({user:publicUser(account)},200,{'set-cookie':`jlcode_session=${await sessionToken(u.id,env.JWT_SECRET)}; HttpOnly; SameSite=Lax; Path=/; Max-Age=604800${secure}`}); }
    if(method==='POST'&&path.join('/')==='auth/logout') return new Response(null,{status:204,headers:{'set-cookie':'jlcode_session=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0'}});
    if(method==='GET'&&path.join('/')==='auth/me') { const u=await auth(); return u instanceof Response?u:json({user:publicUser(u)}); }
    if(method==='GET'&&path.join('/')==='plans') return json({plans:(await env.DB.prepare('SELECT * FROM plans ORDER BY id').all()).results});
    if(method==='POST'&&path.join('/')==='payments/infinitepay/checkout') {
      const u=await auth(); if(u instanceof Response)return u;
      const plan=String(body.plan||'').toUpperCase();
      const paymentMethod=String(body.paymentMethod||'').toUpperCase();
      if(!plans[plan]) return json({error:'Plano inválido.'},400);
      let terms;
      try { terms=subscriptionTerms(plan,body.periods); } catch(error) { return json({error:error.message},400); }
      if(paymentMethod && !['PIX','CARD'].includes(paymentMethod)) return json({error:'Forma de pagamento inválida.'},400);
      if(!infinitePayConfigured(env)) return json({error:'O checkout da InfinitePay ainda não foi configurado.'},503);
      const origin=apiOrigin(env,url), orderNsu=`JL-${crypto.randomUUID()}`;
      await env.DB.prepare('INSERT INTO payment_orders (user_id,plan_code,amount_cents,periods,access_days,order_nsu) VALUES (?,?,?,?,?,?)').bind(u.id,plan,terms.amountCents,terms.periods,terms.accessDays,orderNsu).run();
      try {
        const checkout=await infinitePayRequest(INFINITEPAY_CHECKOUT_URL,{
          handle:env.INFINITEPAY_HANDLE,
          order_nsu:orderNsu,
          redirect_url:`${origin}/pagamento-aprovado.html?order_nsu=${encodeURIComponent(orderNsu)}`,
          webhook_url:`${origin}/api/payments/infinitepay/webhook`,
          customer:{name:u.name,email:u.email},
          items:[{quantity:terms.periods,price:plans[plan].price,description:`${plans[plan].description} — ${terms.accessDays} dias`}]
        });
        if(!checkout.url) throw Error('A InfinitePay não retornou o link de checkout.');
        await env.DB.prepare('UPDATE payment_orders SET checkout_url=?, invoice_slug=? WHERE order_nsu=?').bind(checkout.url,checkout.invoice_slug||checkout.slug||null,orderNsu).run();
        return json({checkoutUrl:checkout.url,orderNsu,plan,periods:terms.periods,accessDays:terms.accessDays,amountCents:terms.amountCents},201);
      } catch(error) {
        await env.DB.prepare("UPDATE payment_orders SET status='FAILED' WHERE order_nsu=? AND status='PENDING'").bind(orderNsu).run();
        throw error;
      }
    }
    if(method==='GET'&&path.join('/')==='payments/infinitepay/status') {
      const u=await auth(); if(u instanceof Response)return u;
      const orderNsu=String(url.searchParams.get('order_nsu')||'');
      const order=await env.DB.prepare('SELECT order_nsu,plan_code,amount_cents,periods,access_days,status,receipt_url,expires_at FROM payment_orders WHERE order_nsu=? AND user_id=?').bind(orderNsu,u.id).first();
      if(!order)return json({error:'Pedido não encontrado.'},404);
      return json({order});
    }
    if(method==='POST'&&path.join('/')==='payments/infinitepay/verify-return') {
      const u=await auth(); if(u instanceof Response)return u;
      const order=await env.DB.prepare('SELECT * FROM payment_orders WHERE order_nsu=? AND user_id=?').bind(String(body.order_nsu||''),u.id).first();
      if(!order)return json({error:'Pedido não encontrado.'},404);
      if(order.status==='PAID') return json({order});
      const confirmed=await verifyInfinitePayOrder(env,order,body);
      return json({order:confirmed});
    }
    if(method==='POST'&&path.join('/')==='payments/infinitepay/webhook') {
      const order=await env.DB.prepare('SELECT * FROM payment_orders WHERE order_nsu=?').bind(String(body.order_nsu||'')).first();
      if(!order)return json({success:false,message:'Pedido não encontrado.'},400);
      try {
        const confirmed=await verifyInfinitePayOrder(env,order,body);
        if(confirmed.status!=='PAID') return json({success:false,message:'Pagamento ainda não confirmado.'},400);
        const account=await user(env,order.user_id);
        mail(env,account.email,`Pagamento confirmado — ${plans[order.plan_code].name} JL Code`,emailLayout(`<p>Olá, ${escapeHtml(account.name)}.</p><p>Seu pagamento foi confirmado. O ${plans[order.plan_code].name} está ativo por ${Number(confirmed.access_days)||PLAN_PERIOD_DAYS} dias.</p><p style="text-align:center;margin:28px 0"><a href="${apiOrigin(env,url)}/aluno.html" style="display:inline-block;background:#2687ff;color:#ffffff;text-decoration:none;border-radius:9px;padding:13px 22px;font-weight:700">ACESSAR ÁREA DO ALUNO</a></p>`)).catch(console.error);
        return json({success:true,message:null});
      } catch(error) { return json({success:false,message:error.message||'Não foi possível confirmar o pagamento.'},400); }
    }
    if(method==='GET'&&path.join('/')==='final-exam/status') { const u=await auth(); if(u instanceof Response)return u; const exam=await finalExamEligibility(env,u); const certificate=await env.DB.prepare('SELECT certificate_code,status,score_percent,completed_at,training_days FROM certificates WHERE user_id=?').bind(u.id).first(); const active=exam.eligible?await activeExamSession(env,u.id):null; return json({eligible:exam.eligible,canAttempt:exam.canAttempt,retryAt:exam.retryAt,daysActive:exam.daysActive,paidPeriods:exam.paidPeriods,confirmedPayments:exam.paidPeriods,certificate,structure:{theoryQuestions:40,practicalChallenges:3,durationMinutes:90,theoryWeight:70,practiceWeight:30,passPercent:80},activeSession:active&&Date.now()<=Date.parse(active.expires_at)+EXAM_GRACE_MS?{id:active.id,expiresAt:active.expires_at}:null,user:{name:u.name,isAdmin:isAdmin(u)}}); }
    if(method==='POST'&&path.join('/')==='final-exam/start') { const u=await auth(); if(u instanceof Response)return u; const exam=await finalExamEligibility(env,u); if(!exam.eligible)return json({error:'A Prova Final estará disponível após 85 dias de acesso Pro ativo e 3 meses pagos (6 períodos, de uma vez ou de 15 em 15 dias).'},403); if(!exam.canAttempt)return json({error:`Você poderá tentar novamente após ${exam.retryAt}.`},429); const certificate=await env.DB.prepare('SELECT certificate_code FROM certificates WHERE user_id=?').bind(u.id).first(); if(certificate)return json({error:'Você já possui o certificado emitido.'},409); await ensureExamTables(env); const active=await activeExamSession(env,u.id); if(active&&Date.now()<=Date.parse(active.expires_at)+EXAM_GRACE_MS)return json({session:publicSession(active),resumed:true}); if(active)await env.DB.prepare("UPDATE final_exam_sessions SET status='EXPIRED' WHERE id=?").bind(active.id).run(); const id=crypto.randomUUID(); const startedAt=now(); const expiresAt=new Date(Date.now()+EXAM_DURATION_MS).toISOString(); await env.DB.prepare('INSERT INTO final_exam_sessions (id,user_id,status,questions_json,challenges_json,answers_json,code_json,started_at,expires_at) VALUES (?,?,?,?,?,?,?,?,?)').bind(id,u.id,'IN_PROGRESS',JSON.stringify(drawQuestions()),JSON.stringify(drawChallenges()),'{}','{}',startedAt,expiresAt).run(); const session=await env.DB.prepare('SELECT * FROM final_exam_sessions WHERE id=?').bind(id).first(); return json({session:publicSession(session),resumed:false}); }
    if(method==='POST'&&path.join('/')==='final-exam/draft') { const u=await auth(); if(u instanceof Response)return u; await ensureExamTables(env); const session=await env.DB.prepare('SELECT * FROM final_exam_sessions WHERE id=? AND user_id=?').bind(String(body.sessionId||''),u.id).first(); if(!session)return json({error:'Sessão de prova não encontrada.'},404); if(session.status!=='IN_PROGRESS')return json({error:'Esta tentativa já foi enviada.'},409); if(Date.now()>Date.parse(session.expires_at)+EXAM_GRACE_MS)return json({error:'O tempo da prova acabou.'},410); const answers=body.answers&&typeof body.answers==='object'?body.answers:{}; const code=body.code&&typeof body.code==='object'?body.code:{}; await env.DB.prepare('UPDATE final_exam_sessions SET answers_json=?,code_json=? WHERE id=?').bind(JSON.stringify(answers).slice(0,20000),JSON.stringify(code).slice(0,80000),session.id).run(); return json({saved:true,expiresAt:session.expires_at}); }
    if(method==='POST'&&path.join('/')==='final-exam/submit') { const u=await auth(); if(u instanceof Response)return u; const exam=await finalExamEligibility(env,u); if(!exam.eligible)return json({error:'Você ainda não cumpre os requisitos da prova.'},403); await ensureExamTables(env); const session=await env.DB.prepare('SELECT * FROM final_exam_sessions WHERE id=? AND user_id=?').bind(String(body.sessionId||''),u.id).first(); if(!session)return json({error:'Sessão de prova não encontrada. Inicie a prova para gerar suas questões.'},404); if(session.status!=='IN_PROGRESS')return json({error:'Esta tentativa já foi enviada e não pode ser alterada.'},409); const answers=body.answers&&typeof body.answers==='object'?body.answers:JSON.parse(session.answers_json||'{}'); const code=body.code&&typeof body.code==='object'?body.code:JSON.parse(session.code_json||'{}'); const theory=gradeTheory(session,answers); const practice=gradePractice(session,code); const percentage=finalScore(theory.percent,practice.percent); const status=percentage>=PASS_PERCENT?'PASSED':'FAILED'; const missedByTech={}; for(const item of theory.missedTopics){ missedByTech[item.tech]=missedByTech[item.tech]||[]; if(!missedByTech[item.tech].includes(item.review))missedByTech[item.tech].push(item.review); } const result={status,percentage,theory:{correct:theory.correct,total:theory.total,percent:theory.percent,weight:70,byTech:theory.byTech},practice:{passedCriteria:practice.passedCriteria,totalCriteria:practice.totalCriteria,percent:practice.percent,weight:30,details:practice.details},reviewTopics:status==='FAILED'?missedByTech:{},requiresCertificateName:status==='PASSED',retryAt:status==='FAILED'&&!isAdmin(u)?new Date(Date.now()+86400000).toISOString():null}; const previous=(await env.DB.prepare('SELECT COUNT(*) count FROM final_exam_attempts WHERE user_id=?').bind(u.id).first()).count; await env.DB.batch([env.DB.prepare("UPDATE final_exam_sessions SET status='SUBMITTED',submitted_at=?,answers_json=?,code_json=?,theory_percent=?,practice_percent=?,percentage=?,result_json=? WHERE id=? AND status='IN_PROGRESS'").bind(now(),JSON.stringify(answers).slice(0,20000),JSON.stringify(code).slice(0,80000),theory.percent,practice.percent,percentage,JSON.stringify(result),session.id),env.DB.prepare('INSERT INTO final_exam_attempts (user_id,attempt_number,answers_json,correct_answers,percentage,status) VALUES (?,?,?,?,?,?)').bind(u.id,previous+1,JSON.stringify({sessionId:session.id,answers}),theory.correct,percentage,status)]); return json(result); }
    if(method==='POST'&&path.join('/')==='final-exam/admin-pass') { const u=await auth(); if(u instanceof Response)return u; if(!isAdmin(u))return json({error:'Atalho de teste disponível somente para a administração.'},403); const previous=(await env.DB.prepare('SELECT COUNT(*) count FROM final_exam_attempts WHERE user_id=?').bind(u.id).first()).count; await env.DB.prepare('INSERT INTO final_exam_attempts (user_id,attempt_number,answers_json,correct_answers,percentage,status) VALUES (?,?,?,?,?,?)').bind(u.id,previous+1,JSON.stringify({adminTest:true}),40,100,'PASSED').run(); return json({status:'PASSED',percentage:100,theory:{correct:40,total:40,percent:100,weight:70,byTech:{}},practice:{passedCriteria:15,totalCriteria:15,percent:100,weight:30,details:[]},reviewTopics:{},requiresCertificateName:true}); }
    if(method==='POST'&&path.join('/')==='final-exam/certificate') { const u=await auth(); if(u instanceof Response)return u; const fullName=String(body.fullName||'').trim().replace(/\s+/g,' '); if(fullName.length<5||fullName.length>120||fullName.split(' ').length<2)return json({error:'Informe seu nome completo para o certificado.'},400); const eligibility=await finalExamEligibility(env,u); if(!eligibility.eligible)return json({error:'Você ainda não cumpriu os requisitos necessários para emitir o certificado.'},403); const existing=await env.DB.prepare('SELECT * FROM certificates WHERE user_id=?').bind(u.id).first(); if(existing)return json({certificate:existing}); const passed=await env.DB.prepare("SELECT percentage FROM final_exam_attempts WHERE user_id=? AND status='PASSED' ORDER BY id DESC LIMIT 1").bind(u.id).first(); if(!passed||Number(passed.percentage)<80)return json({error:'Conclua a prova com pelo menos 80% antes de emitir o certificado.'},403); const started=Date.parse(u.plan_started_at||u.created_at); const code=`JLC-${new Date().toISOString().slice(0,10).replaceAll('-','')}-${crypto.randomUUID().slice(0,8).toUpperCase()}`; await env.DB.batch([env.DB.prepare('UPDATE users SET name=? WHERE id=?').bind(fullName,u.id),env.DB.prepare("INSERT INTO certificates (user_id,certificate_code,completed_at,training_days,score_percent) VALUES (?,?,?,?,?)").bind(u.id,code,now(),Math.max(0,Math.floor((Date.now()-started)/86400000)),passed.percentage)]); const certificate=await env.DB.prepare('SELECT * FROM certificates WHERE user_id=?').bind(u.id).first(); return json({certificate}); }
    if(method==='GET'&&path[0]==='certificates'&&path[1]) { const c=await env.DB.prepare('SELECT c.*,u.name FROM certificates c JOIN users u ON u.id=c.user_id WHERE c.certificate_code=?').bind(path[1]).first(); if(!c||c.status!=='VALID')return json({error:'Certificado não encontrado.'},404); return json({certificate:{code:c.certificate_code,name:c.name,course:c.course_name,level:c.level,completedAt:c.completed_at,trainingDays:c.training_days,scorePercent:c.score_percent,status:c.status}}); }
    if(method==='GET'&&path.join('/')==='admin/certificates') { const u=await auth(); if(u instanceof Response)return u; if(!isAdmin(u))return json({error:'Acesso administrativo necessário.'},403); const search=String(url.searchParams.get('q')||'').trim(); const like=`%${search}%`; const rows=(await env.DB.prepare("SELECT c.certificate_code,c.course_name,c.level,c.completed_at,c.training_days,c.score_percent,c.status,u.name,u.email FROM certificates c JOIN users u ON u.id=c.user_id WHERE u.name LIKE ? OR u.email LIKE ? OR c.certificate_code LIKE ? ORDER BY c.created_at DESC LIMIT 100").bind(like,like,like).all()).results; return json({certificates:rows}); }
    if(method==='GET'&&path.join('/')==='student') { const u=await auth(); if(u instanceof Response)return u; return json({user:publicUser(u),accesses:(await env.DB.prepare('SELECT technology,status FROM accesses WHERE user_id=?').bind(u.id).all()).results}); }
    if(method==='GET'&&path.join('/')==='student/dashboard') { const u=await auth(); if(u instanceof Response)return u; return json(await studentDashboard(env,u)); }
    if(method==='GET'&&path.join('/')==='exercises') { const u=await auth(); if(u instanceof Response)return u; const proAccess=hasProAccess(u); if(!proAccess)return json({proAccess:false,exercises:[],progress:{},summary:{points:0,completed:0,total:exerciseCatalog.length,streak:0}}); await ensureExerciseTables(env); return json({proAccess:true,exercises:exerciseCatalog.map(exercise=>publicExercise(exercise,u.id)),progress:await exerciseProgressMap(env,u.id),summary:await exerciseSummary(env,u.id)}); }
    if(method==='GET'&&path.join('/')==='exercises/summary') { const u=await auth(); if(u instanceof Response)return u; if(!hasProAccess(u))return json({proAccess:false,summary:null}); await ensureExerciseTables(env); return json({proAccess:true,summary:await exerciseSummary(env,u.id)}); }
    if(method==='POST'&&path.join('/')==='exercises/progress') { const u=await auth(); if(u instanceof Response)return u; if(!hasProAccess(u))return json({error:'Exercícios interativos são exclusivos do Plano Pro.'},403); const exercise=exerciseById.get(String(body.exerciseId||'')); if(!exercise)return json({error:'Exercício não encontrado.'},404); const progress=await recordExerciseAttempt(env,u.id,exercise,body.completed===true,body.hintsUsed); return json({progress,summary:await exerciseSummary(env,u.id)}); }
    if(method==='POST'&&path.join('/')==='exercises/check') { const u=await auth(); if(u instanceof Response)return u; if(!hasProAccess(u))return json({error:'Exercícios interativos são exclusivos do Plano Pro.'},403); const exercise=exerciseById.get(String(body.exerciseId||'')); if(!exercise)return json({error:'Exercício não encontrado.'},404); let correct=false,correctCount=0,total=1; if(exercise.type==='quiz'){ correct=Number(body.answer)===exercise.answer; correctCount=correct?1:0; } else if(exercise.type==='fill'){ const answers=Array.isArray(body.answers)?body.answers:[]; total=(exercise.blanks||[]).length; correctCount=(exercise.blanks||[]).filter((blank,index)=>[blank.answer,...(blank.alternatives||[])].some(option=>normalizeAnswer(option)===normalizeAnswer(answers[index]))).length; correct=total>0&&correctCount===total; } else if(exercise.type==='order'){ const lines=Array.isArray(body.lines)?body.lines:[]; total=(exercise.lines||[]).length; correctCount=(exercise.lines||[]).filter((line,index)=>lines[index]===line).length; correct=total>0&&correctCount===total; } else return json({error:'Este exercício é corrigido no navegador.'},400); const progress=await recordExerciseAttempt(env,u.id,exercise,correct,body.hintsUsed); return json({correct,correctCount,total,explanation:correct||progress.attempts>=3?(exercise.explanation||exercise.solutionNote||''):null,progress,summary:await exerciseSummary(env,u.id)}); }
    if(method==='GET'&&path[0]==='exercises'&&path[2]==='solution'&&path.length===3) { const u=await auth(); if(u instanceof Response)return u; if(!hasProAccess(u))return json({error:'Exercícios interativos são exclusivos do Plano Pro.'},403); const exercise=exerciseById.get(path[1]); if(!exercise)return json({error:'Exercício não encontrado.'},404); await ensureExerciseTables(env); const row=await env.DB.prepare('SELECT completed,attempts FROM exercise_progress WHERE user_id=? AND exercise_id=?').bind(u.id,exercise.id).first(); if(!row||(!row.completed&&row.attempts<3))return json({error:'Conclua o exercício ou tente 3 vezes para liberar o gabarito.'},403); return json({solution:exercise.solution||null,solutionNote:exercise.solutionNote||null,explanation:exercise.explanation||null}); }
    if(method==='GET'&&path[0]==='apostilas'&&path.length===1) { const u=await auth(); if(u instanceof Response)return u; const items=(await env.DB.prepare('SELECT a.slug,a.title,a.description,a.required_plan,c.name course,COALESCE(ua.progress_percent,0) progress_percent FROM apostilas a JOIN courses c ON c.id=a.course_id LEFT JOIN user_apostila_access ua ON ua.apostila_id=a.id AND ua.user_id=? ORDER BY a.id').bind(u.id).all()).results; return json({apostilas:items.map(x=>({...x,allowed:allowed(u).length>0&&(u.plan==='PRO'||x.required_plan==='BETA'&&u.plan==='BETA')}))}); }
    if((method==='GET'||method==='HEAD')&&path[0]==='apostilas'&&path[2]==='pdf') { const u=await auth(); if(u instanceof Response)return u; const a=await env.DB.prepare('SELECT * FROM apostilas WHERE slug=?').bind(path[1]).first(); if(!a)return json({error:'Apostila não encontrada.'},404); if(!(isAdmin(u)||(u.plan==='PRO'&&u.payment_status==='CONFIRMED')||(u.plan==='BETA'&&u.payment_status==='CONFIRMED'&&a.required_plan==='BETA')))return json({error:'Esta apostila não está liberada para o seu plano.'},403); if(!env.APOSTILAS)return json({error:'O armazenamento privado das apostilas ainda não está conectado.'},503); const object=await env.APOSTILAS.get(`apostilas/${a.private_filename}`,{range:request.headers}); if(!object)return json({error:'Esta apostila ainda não foi enviada ao armazenamento privado.'},503); const headers=new Headers({'content-type':'application/pdf','content-disposition':'inline','cache-control':'private, no-store','x-content-type-options':'nosniff','accept-ranges':'bytes'}); object.writeHttpMetadata(headers); if(!headers.get('content-type'))headers.set('content-type','application/pdf'); if(method==='HEAD')return new Response(null,{headers,status:200}); await env.DB.prepare('INSERT INTO user_apostila_access (user_id,apostila_id,progress_percent,last_opened_at) VALUES (?,?,5,?) ON CONFLICT(user_id,apostila_id) DO UPDATE SET progress_percent=MAX(progress_percent,5),last_opened_at=excluded.last_opened_at').bind(u.id,a.id,now()).run(); return new Response(object.body,{headers,status:object.range?206:200}); }
    if(method==='GET'&&path.join('/')==='ai/history') { const u=await auth(); if(u instanceof Response)return u; const results=(await env.DB.prepare('SELECT message,response,created_at FROM ai_conversations WHERE user_id=? ORDER BY id DESC LIMIT 30').bind(u.id).all()).results.reverse(); return json({messages:results}); }
    if(method==='POST'&&path.join('/')==='ai/chat') {
      const u=await auth(); if(u instanceof Response)return u;
      const message=String(body.message||'').trim(), permitted=allowed(u), t=topic(message), beta=u.plan==='BETA';
      if(!message||message.length>4000)return json({error:'Envie uma pergunta de até 4.000 caracteres.'},400);
      if(!permitted.length)return json({error:'Seu acesso à IA Gabriela está bloqueado. Assine um plano para liberar o acesso.'},403);
      if(!permitted.includes(t))return json({error:beta?'Assine o Plano Pro para estudar CSS e JavaScript com a IA Gabriela.':`Seu plano libera somente ${permitted.join(', ')}.`},403);
      if(!env.AI)return json({error:'IA not configured.'},503);
      const allHistory=(await env.DB.prepare('SELECT message,response FROM ai_conversations WHERE user_id=? ORDER BY id DESC LIMIT 8').bind(u.id).all()).results.reverse();
      const history=beta ? allHistory.filter(item=>topic(item.message)==='HTML'&&!betaAnswerLeaks(item.response)) : allHistory;
      const betaInstruction=beta
        ? ' Você está atendendo uma pessoa do Plano Beta. Responda SOMENTE com explicações e código HTML puro. Não use, não inclua e não ensine CSS, JavaScript, tags style ou script, atributos de evento, links de stylesheet ou qualquer comportamento dinâmico. Mesmo se a pessoa pedir um site, calculadora, jogo, formulário ou projeto completo, entregue exclusivamente a estrutura HTML e informe que CSS e JavaScript exigem o Plano Pro.'
        : '';
      const messages=[{role:'system',content:`Você é Gabriela, professora de programação para iniciantes. Responda apenas sobre ${permitted.join(', ')}; ensine passo a passo em português.${betaInstruction}`},...history.flatMap(x=>[{role:'user',content:x.message},{role:'assistant',content:x.response}]),{role:'user',content:message}];
      const data=await env.AI.run('@cf/meta/llama-3.2-3b-instruct',{messages,max_tokens:700,temperature:0.35});
      const generated=String(data.response||data.result?.response||'Não consegui gerar uma resposta agora.');
      const answer=beta&&betaAnswerLeaks(generated)?betaHtmlOnlyFallback(message):generated;
      await env.DB.prepare('INSERT INTO ai_conversations (user_id,message,response,user_plan) VALUES (?,?,?,?)').bind(u.id,message,answer,u.plan).run();
      return json({answer});
    }
    return json({error:'Rota não encontrada.'},404);
  } catch(error) { console.error(error); return json({error:error.message||'Erro interno.'},500); }
}
