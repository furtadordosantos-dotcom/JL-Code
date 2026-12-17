/* JL Code - Area do aluno (dashboard).
   Consome GET /api/student/dashboard e renderiza tudo com dados reais.
   Programacao defensiva: campo ausente vira estado vazio honesto, nunca numero inventado. */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (id) { return document.getElementById(id); };

  /* ---------- helpers defensivos ---------- */
  function obj(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }
  function arr(v) { return Array.isArray(v) ? v : []; }
  function num(v) {
    var n = typeof v === 'string' ? Number(v.replace(',', '.')) : Number(v);
    return Number.isFinite(n) ? n : null;
  }
  function numOr(v, fallback) { var n = num(v); return n === null ? fallback : n; }
  function str(v) { return typeof v === 'string' ? v : (v === null || v === undefined ? '' : String(v)); }
  function clampPct(v) { return Math.max(0, Math.min(100, Math.round(v))); }
  function pctOf(part, total) {
    var p = num(part), t = num(total);
    if (p === null || t === null || t <= 0) return null;
    return clampPct((p / t) * 100);
  }
  function esc(v) {
    return str(v).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function fmt(n) { return Math.round(n).toLocaleString('pt-BR'); }
  function icon(id, cls) {
    return '<svg class="ic' + (cls ? ' ' + cls : '') + '" aria-hidden="true"><use href="#' + id + '"/></svg>';
  }
  function safeHref(href, fallback) {
    var h = str(href).trim();
    // So links relativos do proprio site (sem javascript:, sem //externo).
    if (/^[a-z0-9][a-z0-9\-._~/?#=&%+]*$/i.test(h) && h.indexOf('//') !== 0) return h;
    return fallback;
  }
  function lessonHref(lesson) {
    var slug = str(obj(lesson).slug).trim();
    return slug ? 'visualizar-apostila.html?slug=' + encodeURIComponent(slug) : 'apostilas.html';
  }
  function parseDate(v) {
    if (!v) return null;
    var d = new Date(v);
    return Number.isNaN(d.getTime()) ? null : d;
  }
  function fmtWhen(v) {
    var d = parseDate(v);
    if (!d) return '';
    var now = new Date();
    var startOf = function (x) { return new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(); };
    var diffDays = Math.round((startOf(now) - startOf(d)) / 86400000);
    var time = d.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' }).replace(':', 'h');
    if (diffDays === 0) return 'hoje às ' + time;
    if (diffDays === 1) return 'ontem às ' + time;
    return 'em ' + d.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit', year: 'numeric' }) + ' às ' + time;
  }
  function fmtDate(v) {
    var d = parseDate(v);
    return d ? d.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit', year: 'numeric' }) : '';
  }

  var TECHS = [
    { key: 'HTML', label: 'HTML', short: 'HTML', cls: 'html', brasao: '&lt;/&gt;', color: '#ff8a4c', desc: 'Estrutura e semântica das páginas' },
    { key: 'CSS', label: 'CSS', short: 'CSS', cls: 'css', brasao: '{ }', color: '#38bdf8', desc: 'Layout, cores e responsividade' },
    { key: 'JAVASCRIPT', label: 'JavaScript', short: 'JS', cls: 'js', brasao: 'JS', color: '#ffd43b', desc: 'Lógica, DOM e interatividade' }
  ];
  function techOf(v) {
    var t = str(v).toUpperCase().replace(/[^A-Z]/g, '');
    if (t === 'JS' || t === 'JAVASCRIPT') return TECHS[2];
    if (t === 'CSS') return TECHS[1];
    return TECHS[0];
  }
  function byTech(container, tech) {
    var c = obj(container);
    var bt = obj(c.byTechnology || c.byTech);
    return obj(bt[tech.key] || bt[tech.label] || bt[tech.short] || bt[tech.key.toLowerCase()]);
  }

  /* ---------- toast ---------- */
  var toastTimer = null;
  function showToast(msg) {
    var toast = $('toast');
    if (!toast) return;
    $('toastText').textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 4200);
  }

  /* ---------- estados (carregando / deslogado / erro) ---------- */
  function showState(kind) {
    var panel = $('statePanel');
    $('dashApp').hidden = true;
    panel.hidden = false;
    var actions = $('stateActions');
    if (kind === 'loading') {
      $('stateIcon').innerHTML = '<span class="spinner" aria-hidden="true"></span>';
      $('stateTitle').textContent = 'Carregando seu painel...';
      $('stateText').textContent = 'Buscando seu progresso, suas aulas e suas conquistas.';
      actions.innerHTML = '';
    } else if (kind === 'auth') {
      $('stateIcon').innerHTML = icon('i-lock');
      $('stateTitle').textContent = 'Entre para ver seu painel';
      $('stateText').textContent = 'Sua sessão não está ativa. Faça login para acompanhar seus cursos, sua missão do dia e suas medalhas.';
      actions.innerHTML =
        '<a class="btn btn-primary" href="login.html">' + icon('i-arrow') + 'Entrar na minha conta</a>' +
        '<a class="btn btn-ghost" href="planos.html">Conhecer os planos</a>';
    } else {
      $('stateIcon').innerHTML = icon('i-spark');
      $('stateTitle').textContent = 'Não conseguimos carregar seu painel';
      $('stateText').textContent = 'Pode ser uma falha de conexão. Tente de novo em alguns instantes; seu progresso continua salvo.';
      actions.innerHTML =
        '<button type="button" class="btn btn-primary" id="retryBtn">' + icon('i-zap') + 'Tentar novamente</button>' +
        '<a class="btn btn-ghost" href="index.html">Voltar para a home</a>';
      var retry = $('retryBtn');
      if (retry) retry.addEventListener('click', load);
    }
  }

  /* ---------- animacoes (contadores, barras, reveal) ---------- */
  function animateCount(el) {
    var target = num(el.getAttribute('data-count'));
    if (target === null) return;
    if (reduced) { el.textContent = fmt(target); return; }
    var start = null, dur = 1300;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min(1, (ts - start) / dur);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(target * eased);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function countSpan(value) {
    var n = num(value);
    return n === null ? '—' : '<span data-count="' + Math.round(n) + '">0</span>';
  }
  function animateIn(root) {
    root.querySelectorAll('[data-count]').forEach(animateCount);
    root.querySelectorAll('.bar i[data-w]').forEach(function (b) {
      var w = clampPct(numOr(b.getAttribute('data-w'), 0));
      if (reduced) { b.style.width = w + '%'; return; }
      requestAnimationFrame(function () {
        requestAnimationFrame(function () { b.style.width = w + '%'; });
      });
    });
    var ring = root.querySelector('#ringProg');
    if (ring) {
      var circ = 452.4;
      var pct = clampPct(numOr(ring.getAttribute('data-pct'), 0));
      if (reduced) ring.style.transition = 'none';
      requestAnimationFrame(function () {
        ring.style.strokeDashoffset = String(circ * (1 - pct / 100));
      });
    }
  }
  function setupReveal() {
    var els = document.querySelectorAll('.reveal, .topbar');
    if (reduced || !('IntersectionObserver' in window)) {
      els.forEach(function (el) { el.classList.add('in'); animateIn(el); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        animateIn(en.target);
        io.unobserve(en.target);
      });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---------- contexto derivado do contrato ---------- */
  function buildContext(data) {
    var user = obj(data.user);
    var exam = obj(data.exam);
    var apostilas = obj(data.apostilas);
    var exercisesRaw = obj(data.exercises);
    var exercises = Object.assign({}, exercisesRaw, obj(exercisesRaw.summary));
    var activityRaw = obj(data.activity7Days);
    var activityDays = arr(activityRaw.days).length ? arr(activityRaw.days) : arr(data.activity7d);
    var planRaw = str(user.plan).toLowerCase();
    var allowed = arr(user.allowedTechnologies).map(function (t) { return techOf(t).key; });
    var accesses = arr(data.accesses);
    var accessByTech = {};
    accesses.forEach(function (a) {
      a = obj(a);
      if (a.technology) accessByTech[techOf(a.technology).key] = str(a.status).toLowerCase();
    });
    var isPro = planRaw.indexOf('pro') !== -1 || allowed.indexOf('CSS') !== -1 || allowed.indexOf('JAVASCRIPT') !== -1 ||
      exercises.proAccess === true;
    var paymentRaw = str(user.paymentStatus).toLowerCase();
    var paymentOk = !paymentRaw || ['paid', 'active', 'approved', 'pago', 'ativo', 'aprovado', 'confirmed', 'confirmado'].some(function (s) {
      return paymentRaw.indexOf(s) !== -1;
    });
    var overall = num(obj(data.overallProgress).percent);
    if (overall === null) overall = num(data.overallPercent);
    if (overall === null) {
      var doneParts = [], totalParts = [];
      if (num(apostilas.total)) { doneParts.push(numOr(apostilas.opened, numOr(apostilas.completed, 0))); totalParts.push(num(apostilas.total)); }
      if (exercises.proAccess !== false && num(exercises.total)) {
        doneParts.push(numOr(exercises.completed, 0)); totalParts.push(num(exercises.total));
      }
      if (totalParts.length) {
        overall = pctOf(doneParts.reduce(function (a, b) { return a + b; }, 0),
          totalParts.reduce(function (a, b) { return a + b; }, 0));
      }
    }
    return {
      data: data, user: user, exam: exam, apostilas: apostilas, exercises: exercises,
      ai: obj(data.ai), mission: obj(data.mission), level: obj(data.level),
      medals: arr(data.medals).map(obj),
      activity7d: activityDays.map(function (d) {
        d = obj(d);
        return {
          day: d.date || d.day, label: d.label,
          count: num(d.total) !== null ? num(d.total) : num(d.count),
          exercisesCompleted: d.exercisesCompleted,
          apostilasOpened: d.apostilasOpened, aiQuestions: d.aiQuestions
        };
      }),
      activityLabel: str(activityRaw.label) || 'Atividades registradas',
      isPro: isPro, paymentOk: paymentOk, paymentRaw: paymentRaw,
      planLabel: isPro ? 'Plano Pro' : (planRaw ? 'Plano Beta' : 'Sem plano ativo'),
      allowed: allowed, accessByTech: accessByTech,
      overall: overall === null ? null : clampPct(overall),
      firstName: str(user.name).trim().split(/\s+/)[0] || ''
    };
  }
  function techAllowed(ctx, tech) {
    var status = ctx.accessByTech[tech.key];
    if (status) return ['active', 'allowed', 'liberado', 'ativo', 'paid', 'pago'].some(function (s) { return status.indexOf(s) !== -1; });
    if (ctx.allowed.length) return ctx.allowed.indexOf(tech.key) !== -1;
    if (tech.key === 'HTML') return ctx.paymentOk;
    return ctx.isPro && ctx.paymentOk;
  }
  function examDaysRemaining(ctx) {
    var exam = ctx.exam;
    var direct = num(exam.daysRemainingTo85);
    if (direct === null) direct = num(exam.daysRemaining);
    if (direct !== null) return Math.max(0, Math.round(direct));
    var unlock = parseDate(exam.unlockDate);
    if (unlock) return Math.max(0, Math.ceil((unlock.getTime() - Date.now()) / 86400000));
    var daysActive = num(exam.daysActive);
    if (daysActive !== null) return Math.max(0, 85 - Math.round(daysActive));
    return null;
  }

  /* ---------- topo, badges, avatar, notificacoes ---------- */
  function renderTop(ctx) {
    var name = ctx.firstName;
    $('greeting').innerHTML = 'Olá' + (name ? ', ' + esc(name) : '') + '!<br><span class="grad">Seja bem-vindo de volta!</span>';
    var daysActive = num(ctx.exam.daysActive);
    var streak = num(ctx.exercises.streak);
    var subtitle;
    if (ctx.exam.certificate) {
      subtitle = 'Você conquistou seu certificado JL Code. Continue praticando e revisando quando quiser.';
    } else if (daysActive !== null && ctx.isPro) {
      subtitle = 'Você está no dia ' + fmt(Math.min(daysActive, 85)) + ' da sua formação de front-end. Continue de onde parou' +
        (streak ? ' e mantenha sua sequência viva.' : '.');
    } else if (ctx.isPro) {
      subtitle = 'Sua formação de front-end está liberada: HTML, CSS, JavaScript, exercícios e certificado.';
    } else if (ctx.paymentOk) {
      subtitle = 'No Plano Beta você domina o HTML. Continue de onde parou e avance na sua trilha.';
    } else {
      subtitle = 'Confirme seu pagamento para liberar seus cursos e começar a estudar.';
    }
    $('topSubtitle').textContent = subtitle;

    var badges = [];
    badges.push('<span class="badge' + (ctx.isPro ? ' pro' : '') + '">' + icon('i-star') + esc(ctx.planLabel) + '</span>');
    if (ctx.paymentOk) {
      badges.push('<span class="badge"><span class="dot" aria-hidden="true"></span>Acesso liberado</span>');
    } else {
      badges.push('<span class="badge warn">' + icon('i-card') + 'Pagamento pendente</span>');
    }
    if (ctx.isPro && daysActive !== null) {
      badges.push('<span class="badge">' + icon('i-cal') + 'Dia <b>' + countSpan(Math.min(daysActive, 85)) + '</b> de 85</span>');
    }
    if (streak !== null && streak > 0) {
      badges.push('<span class="badge">' + icon('i-flame') + '<b>' + countSpan(streak) + '</b> ' +
        (streak === 1 ? 'dia de sequência' : 'dias seguidos') + '</span>');
    }
    var level = num(ctx.level.level);
    if (level !== null) {
      badges.push('<span class="badge">' + icon('i-zap') + 'Nível <b>' + countSpan(level) + '</b></span>');
    }
    $('topBadges').innerHTML = badges.join('');

    $('avatarFace').textContent = (name || 'A').charAt(0).toUpperCase();
    $('avatarName').textContent = name || 'Aluno';
    $('avatarPlan').textContent = (ctx.isPro ? 'Aluno Pro' : 'Aluno Beta') +
      (level !== null ? ' · Nível ' + fmt(level) : '');

    if (!ctx.isPro) document.body.classList.add('beta');
    else document.body.classList.remove('beta');

    var notice = $('planNotice');
    if (!ctx.paymentOk) {
      notice.innerHTML = '<div class="notice" role="status">' + icon('i-card') +
        '<span><b>Pagamento pendente.</b> Assim que o pagamento for confirmado, seus cursos são liberados por aqui.</span>' +
        '<a class="btn btn-gold" href="planos.html">Ver planos e pagamento</a></div>';
    } else if (!ctx.isPro) {
      notice.innerHTML = '<div class="notice" role="status">' + icon('i-star') +
        '<span><b>Você está no Plano Beta.</b> HTML liberado; CSS, JavaScript, exercícios, prova final e certificado ficam no Plano Pro.</span>' +
        '<a class="btn btn-gold" href="planos.html">Conhecer o Plano Pro</a></div>';
    } else {
      notice.innerHTML = '';
    }
  }

  function nextMedalOf(ctx) {
    var locked = ctx.medals.filter(function (m) { return !m.unlocked; });
    if (!locked.length) return null;
    locked.sort(function (a, b) {
      var pa = medalPercent(a), pb = medalPercent(b);
      if (pb !== pa) return pb - pa;
      var ra = medalRemaining(a), rb = medalRemaining(b);
      return (ra === null ? 1e9 : ra) - (rb === null ? 1e9 : rb);
    });
    return locked[0];
  }
  function medalPercent(m) {
    var p = num(m.percent);
    if (p !== null) return clampPct(p);
    var derived = pctOf(m.current, m.target);
    return derived === null ? 0 : derived;
  }
  function medalRemaining(m) {
    var c = num(m.current), t = num(m.target);
    return c === null || t === null ? null : Math.max(0, Math.round(t - c));
  }

  function renderNotifications(ctx) {
    var notes = [];
    var streak = num(ctx.exercises.streak);
    if (streak !== null && streak > 0) {
      notes.push({ icon: 'i-flame', title: 'Sequência de ' + fmt(streak) + (streak === 1 ? ' dia' : ' dias'),
        text: 'Estude hoje para manter sua chama acesa.' });
    }
    if (ctx.exam.certificate) {
      notes.push({ icon: 'i-award', title: 'Certificado conquistado',
        text: 'Seu certificado JL Code já está disponível para ver e compartilhar.' });
    } else if (ctx.exam.canAttempt) {
      notes.push({ icon: 'i-clip', title: 'Prova final liberada',
        text: 'Você já pode fazer a prova final e conquistar seu certificado.' });
    } else if (ctx.isPro) {
      var remaining = examDaysRemaining(ctx);
      var paid = num(ctx.exam.paidPeriods);
      if (remaining !== null) {
        notes.push({ icon: 'i-clip', title: 'Prova final em ' + fmt(remaining) + (remaining === 1 ? ' dia' : ' dias'),
          text: paid !== null ? 'Você já pagou ' + fmt(paid) + ' de 6 períodos do curso.'
            : 'A prova libera aos 85 dias, com os 6 períodos pagos.' });
      }
    }
    var next = nextMedalOf(ctx);
    if (next) {
      var rem = medalRemaining(next);
      notes.push({ icon: 'i-trophy', title: 'Conquista quase lá',
        text: rem !== null && rem > 0
          ? 'Faltam ' + fmt(rem) + ' para desbloquear “' + str(next.name) + '”.'
          : '“' + str(next.name) + '” é sua próxima medalha (' + medalPercent(next) + '% do caminho).' });
    }
    var missionTasks = arr(ctx.mission.items).length ? arr(ctx.mission.items) : arr(ctx.mission.tasks);
    var missionDone = num(ctx.mission.completedCount);
    if (missionDone === null) missionDone = num(ctx.mission.doneCount);
    var missionTotal = num(ctx.mission.totalCount) || num(ctx.mission.total) || missionTasks.length;
    if (missionTotal > 0 && missionDone !== null && missionDone < missionTotal) {
      notes.push({ icon: 'i-target', title: 'Missão do dia em andamento',
        text: 'Você concluiu ' + fmt(missionDone) + ' de ' + fmt(missionTotal) + ' tarefas de hoje.' });
    }
    if (!ctx.paymentOk) {
      notes.push({ icon: 'i-card', title: 'Pagamento pendente',
        text: 'Confirme o pagamento para liberar seus cursos.' });
    }
    notes = notes.slice(0, 4);
    var count = $('bellCount');
    count.hidden = notes.length === 0;
    count.textContent = String(notes.length);
    $('bellList').innerHTML = notes.length
      ? notes.map(function (n) {
          return '<div class="note">' + icon(n.icon) + '<span><b>' + esc(n.title) + '</b>' + esc(n.text) + '</span></div>';
        }).join('')
      : '<div class="note">' + icon('i-spark') + '<span><b>Tudo em dia por aqui</b>Nenhuma notificação no momento. Bons estudos!</span></div>';
  }

  function renderPhrases(ctx) {
    var streak = num(ctx.exercises.streak);
    var next = obj(ctx.apostilas.nextLesson);
    var phrases = ['Você está evoluindo muito bem. Bora continuar?'];
    if (streak !== null && streak > 1) {
      phrases.push(fmt(streak) + ' dias seguidos estudando. Isso é disciplina de profissional.');
    }
    if (next.title) phrases.push('Sua próxima aula é “' + str(next.title) + '”. Quer que eu explique antes?');
    phrases.push('Travou em algum código? Me pergunta que eu explico passo a passo.');
    phrases.push(ctx.isPro
      ? 'Falta pouco pra você se formar. Não desiste agora.'
      : 'Dominar o HTML é o primeiro passo da sua formação. Continue firme.');
    var el = $('gabiPhrase');
    el.textContent = phrases[0];
    if (reduced || phrases.length < 2) return;
    var i = 0;
    setInterval(function () {
      el.style.opacity = '0';
      setTimeout(function () {
        i = (i + 1) % phrases.length;
        el.textContent = phrases[i];
        el.style.opacity = '1';
      }, 400);
    }, 5600);
    var name = ctx.firstName;
    if (name) $('orionPhrase').textContent = 'Foco total, ' + name + '. Cada exercício te aproxima do certificado.';
    if (ctx.overall !== null && ctx.overall >= 50) {
      $('auroraPhrase').textContent = 'Você já passou da metade do caminho. Acredita!';
    }
  }

  /* ---------- cards do resumo ---------- */
  function renderCardCourse(ctx) {
    var ap = ctx.apostilas, ex = ctx.exercises;
    var next = obj(ap.nextLesson);
    var overall = ctx.overall;
    var metaLeft = num(ap.total) !== null
      ? fmt(numOr(ap.opened, numOr(ap.completed, 0))) + ' de ' + fmt(num(ap.total)) + ' apostilas abertas'
      : 'Apostilas em andamento';
    var metaRight = ex.proAccess !== false && num(ex.total) !== null
      ? fmt(numOr(ex.completed, 0)) + ' de ' + fmt(num(ex.total)) + ' exercícios'
      : 'Exercícios no Plano Pro';
    $('cardCourse').innerHTML =
      '<h3>' + icon('i-grad') + 'Curso em Andamento</h3>' +
      '<p class="sub">Formação Front-End · ' + (ctx.isPro ? 'HTML, CSS e JavaScript' : 'HTML no Plano Beta') + '</p>' +
      (overall === null
        ? '<div class="big-num">— <small>progresso ainda sem registro</small></div>'
        : '<div class="big-num">' + countSpan(overall) + '% <small>concluído</small></div>' +
          '<div class="bar" role="progressbar" aria-valuenow="' + overall + '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso do curso"><i data-w="' + overall + '"></i></div>') +
      '<div class="bar-meta"><span>' + esc(metaLeft) + '</span><span>' + esc(metaRight) + '</span></div>' +
      (next.slug
        ? '<a class="btn btn-primary" href="' + esc(lessonHref(next)) + '">' + icon('i-play') + 'Continuar Aula</a>'
        : '<a class="btn btn-primary" href="apostilas.html">' + icon('i-play') + 'Ver Apostilas</a>');
  }

  function renderCardExam(ctx) {
    var exam = ctx.exam;
    var cert = obj(exam.certificate);
    var daysActive = num(exam.daysActive);
    var paid = num(exam.paidPeriods);
    var remaining = examDaysRemaining(ctx);
    var head = '<h3>' + icon('i-clip') + 'Próxima Prova Final</h3>';
    var html;
    if (exam.certificate) {
      var score = num(cert.score);
      if (score === null) score = num(cert.score_percent);
      html = head +
        '<p class="sub">Você foi aprovado e seu certificado já foi emitido.</p>' +
        '<div class="big-num">' + (score !== null ? countSpan(score) + '% <small>na prova final</small>' : 'Aprovado') + '</div>' +
        '<div class="bar gold"><i data-w="' + (score !== null ? clampPct(score) : 100) + '"></i></div>' +
        '<div class="bar-meta"><span>Certificado JL Code</span><span>' + esc(fmtDate(cert.completedAt || cert.completed_at)) + '</span></div>' +
        '<a class="btn btn-gold" href="certificado.html">' + icon('i-award') + 'Ver meu certificado</a>';
    } else if (!ctx.isPro) {
      html = head +
        '<p class="sub">A prova final e o certificado são do Plano Pro, liberados aos 85 dias do curso de 3 meses.</p>' +
        '<div class="big-num">Pro <small>prova + certificado</small></div>' +
        '<div class="bar violet"><i data-w="0"></i></div>' +
        '<div class="bar-meta"><span>40 questões + 3 desafios</span><span>certificado a partir de 80%</span></div>' +
        '<a class="btn btn-gold" href="planos.html">Conhecer o Plano Pro</a>';
    } else if (exam.canAttempt) {
      html = head +
        '<p class="sub">Você cumpriu os requisitos: a prova final está liberada para você.</p>' +
        '<div class="big-num">Liberada <small>boa prova!</small></div>' +
        '<div class="bar violet"><i data-w="100"></i></div>' +
        '<div class="bar-meta"><span>90 minutos</span><span>certificado a partir de 80%</span></div>' +
        '<a class="btn btn-primary" href="prova-final.html">' + icon('i-play') + 'Fazer a prova final</a>';
    } else {
      var retry = parseDate(exam.retryAt);
      var waitingRetry = retry && retry.getTime() > Date.now();
      var dayPct = daysActive !== null ? clampPct((Math.min(daysActive, 85) / 85) * 100) : 0;
      html = head +
        '<p class="sub">Libera aos 85 dias de curso, com os 6 períodos pagos.</p>' +
        (waitingRetry
          ? '<div class="big-num">Aguarde <small>nova tentativa em ' + esc(fmtWhen(exam.retryAt)) + '</small></div>'
          : remaining !== null
            ? '<div class="big-num">' + countSpan(remaining) + ' <small>' + (remaining === 1 ? 'dia para liberar' : 'dias para liberar') + '</small></div>'
            : '<div class="big-num">— <small>contagem ainda sem registro</small></div>') +
        '<div class="bar violet" role="progressbar" aria-valuenow="' + dayPct + '" aria-valuemin="0" aria-valuemax="100" aria-label="Dias de curso até a prova"><i data-w="' + dayPct + '"></i></div>' +
        '<div class="bar-meta"><span>' + (daysActive !== null ? 'Dia ' + fmt(Math.min(daysActive, 85)) + ' de 85' : 'Curso de 3 meses') + '</span>' +
        '<span>' + (paid !== null ? fmt(paid) + ' de 6 períodos pagos' : '6 períodos') + '</span></div>' +
        '<a class="btn btn-ghost" href="prova-final.html">Ver detalhes</a>';
    }
    $('cardExam').innerHTML = html;
  }

  function renderCardLast(ctx) {
    var last = obj(ctx.data.lastActivity);
    var next = obj(ctx.apostilas.nextLesson);
    var title = str(last.title);
    var when = fmtWhen(last.at);
    var points = num(last.points);
    var exLastRaw = obj(ctx.exercises.lastCompleted).title ? ctx.exercises.lastCompleted
      : (obj(ctx.exercises.lastAttempt).title ? ctx.exercises.lastAttempt : ctx.exercises.last);
    if (!title && obj(exLastRaw).title) {
      var exLast = obj(exLastRaw);
      title = str(exLast.title);
      when = fmtWhen(exLast.at);
      points = num(exLast.points);
    }
    if (!title && obj(ctx.apostilas.lastOpened).title) {
      var apLast = obj(ctx.apostilas.lastOpened);
      title = str(apLast.title);
      when = fmtWhen(apLast.at);
    }
    var typeLabel = {
      apostila: 'Apostila', lesson: 'Apostila', exercise: 'Exercício', exercicio: 'Exercício',
      ai: 'Pergunta à Gabriela', gabriela: 'Pergunta à Gabriela', exam: 'Prova final', prova: 'Prova final'
    }[str(last.type).toLowerCase()] || '';
    var continueBtn = next.slug
      ? '<a class="btn" href="' + esc(lessonHref(next)) + '">Continuar de onde parei' + icon('i-arrow') + '</a>'
      : '<a class="btn" href="apostilas.html">Ver apostilas' + icon('i-arrow') + '</a>';
    $('cardLast').innerHTML =
      '<h3>' + icon('i-zap') + 'Última Atividade</h3>' +
      (title
        ? '<p class="sub">' + (typeLabel ? esc(typeLabel) + ' · ' : '') + '<b>' + esc(title) + '</b>' +
          (when ? ', registrada ' + esc(when) + '.' : '.') + '</p>' +
          (points !== null && points > 0
            ? '<span class="points-pill">' + icon('i-star') + '+' + fmt(points) + ' pontos conquistados</span><br>'
            : '')
        : '<p class="sub">Nenhuma atividade registrada ainda. Que tal abrir sua primeira apostila agora?</p>') +
      continueBtn;
  }

  /* ---------- grafico de atividade (7 dias, linha/area) ---------- */
  function renderCardActivity(ctx) {
    var days = ctx.activity7d.slice(-7);
    var head = '<h3>' + icon('i-clock') + esc(ctx.activityLabel) + '</h3>' +
      '<p class="sub">Suas atividades de estudo nos últimos 7 dias.</p>';
    if (!days.length) {
      $('cardActivity').innerHTML = head +
        '<div class="chart-empty">Ainda não há atividades registradas nesta semana.<br>Estude hoje e veja seu gráfico ganhar vida.</div>';
      return;
    }
    var values = days.map(function (d) { return Math.max(0, numOr(d.count, 0)); });
    var total = values.reduce(function (a, b) { return a + b; }, 0);
    var labels = days.map(function (d) {
      return str(d.label) || (parseDate(d.day)
        ? parseDate(d.day).toLocaleDateString('pt-BR', { weekday: 'short' }).replace('.', '')
        : '');
    });
    var W = 320, H = 128, pad = 16;
    var max = Math.max.apply(null, values.concat([1]));
    var pts = values.map(function (v, i) {
      var x = days.length === 1 ? W / 2 : pad + (i * (W - pad * 2)) / (days.length - 1);
      var y = H - 24 - (v / max) * (H - 48);
      return [x, y];
    });
    var line = pts.map(function (p, i) { return (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' ');
    var area = line + ' L' + pts[pts.length - 1][0].toFixed(1) + ' ' + (H - 22) +
      ' L' + pts[0][0].toFixed(1) + ' ' + (H - 22) + ' Z';
    var dots = pts.map(function (p, i) {
      return '<circle class="h-dot" data-i="' + i + '" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) +
        '" r="4.5" fill="#06101f" stroke="#35e0ff" stroke-width="2.4" style="cursor:pointer"><title>' +
        esc(labels[i]) + ': ' + fmt(values[i]) + ' atividades</title></circle>';
    }).join('');
    var texts = labels.map(function (label, i) {
      return '<text x="' + pts[i][0].toFixed(1) + '" y="' + (H - 5) +
        '" text-anchor="middle" font-size="10.5" fill="#7189aa">' + esc(label) + '</text>';
    }).join('');
    $('cardActivity').innerHTML = head +
      '<div class="chart-wrap"><div id="activityChart">' +
      '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" role="img" aria-label="Gráfico de atividades registradas nos últimos 7 dias: ' +
      fmt(total) + ' atividades na semana">' +
      '<defs><linearGradient id="actFill" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0%" stop-color="#35e0ff" stop-opacity=".45"/><stop offset="100%" stop-color="#35e0ff" stop-opacity="0"/></linearGradient>' +
      '<linearGradient id="actLine" x1="0" x2="1"><stop offset="0%" stop-color="#2ee6a8"/><stop offset="55%" stop-color="#35e0ff"/><stop offset="100%" stop-color="#8b5cf6"/></linearGradient></defs>' +
      '<path d="' + area + '" fill="url(#actFill)"/>' +
      '<path id="activityPath" d="' + line + '" fill="none" stroke="url(#actLine)" stroke-width="3" stroke-linecap="round" style="filter:drop-shadow(0 0 7px rgba(53,224,255,.65))"/>' +
      dots + texts + '</svg></div><div class="chart-tip" id="activityTip"></div></div>' +
      '<div class="legend"><span style="color:var(--cyan)"><i style="background:var(--cyan)"></i>' +
      fmt(total) + (total === 1 ? ' atividade' : ' atividades') + ' nesta semana</span>' +
      (total === 0 ? '<span>Estude hoje para começar a sequência.</span>' : '') + '</div>';

    var path = $('activityPath');
    if (path && !reduced && path.getTotalLength) {
      try {
        var len = path.getTotalLength();
        path.style.strokeDasharray = String(len);
        path.style.strokeDashoffset = String(len);
        path.getBoundingClientRect();
        path.style.transition = 'stroke-dashoffset 1.6s cubic-bezier(.22,1,.36,1)';
        path.style.strokeDashoffset = '0';
      } catch (e) { /* grafico estatico */ }
    }
    var tip = $('activityTip');
    var wrap = tip.parentElement;
    $('cardActivity').querySelectorAll('.h-dot').forEach(function (dot) {
      dot.addEventListener('pointerenter', function () {
        var i = Number(dot.getAttribute('data-i'));
        var exDone = num(days[i].exercisesCompleted);
        var r = dot.getBoundingClientRect(), wr = wrap.getBoundingClientRect();
        tip.innerHTML = fmt(values[i]) + (values[i] === 1 ? ' atividade' : ' atividades') +
          '<small>' + esc(labels[i]) + (exDone !== null ? ' · ' + fmt(exDone) + ' exercícios concluídos' : '') + '</small>';
        tip.style.left = (r.left - wr.left + r.width / 2) + 'px';
        tip.style.top = (r.top - wr.top) + 'px';
        tip.style.opacity = '1';
      });
      dot.addEventListener('pointerleave', function () { tip.style.opacity = '0'; });
    });
  }

  /* ---------- desempenho (barras por tecnologia) + mini stats ---------- */
  function miniStats(ctx) {
    var ex = ctx.exercises, level = ctx.level;
    var points = num(level.points) !== null ? num(level.points) : (num(level.xp) !== null ? num(level.xp) : num(ex.points));
    var streak = num(ex.streak);
    var lvl = num(level.level);
    return '<div class="stat-row">' +
      '<div class="mini-stat"><b>' + icon('i-star', 'star-c') + countSpan(points) + '</b><span>pontos acumulados</span></div>' +
      '<div class="mini-stat"><b>' + icon('i-flame', 'flame') + countSpan(streak) +
      (streak !== null ? ' ' + (streak === 1 ? 'dia' : 'dias') : '') + '</b><span>sequência de estudos' +
      (num(ex.bestStreak) !== null ? ' · recorde de ' + fmt(num(ex.bestStreak)) : '') + '</span></div>' +
      '<div class="mini-stat"><b>' + icon('i-zap') + (lvl !== null ? 'Nível ' + countSpan(lvl) : '—') + '</b><span>' +
      esc(str(level.title) || 'seu nível na formação') + '</span></div></div>';
  }
  function renderPerformance(ctx) {
    var ex = ctx.exercises;
    var head = '<h3>' + icon('i-chart') + 'Desempenho</h3>';
    if (ex.proAccess === false || !ctx.isPro) {
      $('cardPerformance').innerHTML = head +
        '<p class="sub">Exercícios com correção automática, pontos e sequência de estudos.</p>' +
        '<div class="locked-note"><span class="lock-ring">' + icon('i-lock') + '</span>' +
        '<b>Exercícios são do Plano Pro</b>' +
        '<span>No Beta você estuda as apostilas de HTML. No Pro, libera os exercícios de HTML, CSS e JavaScript com correção critério a critério.</span>' +
        '<a class="btn btn-gold" href="planos.html">Conhecer o Plano Pro</a></div>' + miniStats(ctx);
      return;
    }
    var rows = TECHS.map(function (tech) {
      var bt = byTech(ex, tech);
      return { tech: tech, completed: num(bt.completed), total: num(bt.total) };
    });
    var hasData = rows.some(function (r) { return r.total !== null && r.total > 0; });
    var chart = '';
    if (!hasData) {
      chart = '<div class="chart-empty">Ainda não há exercícios registrados.<br><a href="exercicios.html" style="color:var(--cyan);font-weight:700">Começar pelos exercícios</a></div>';
    } else {
      var W = 680, H = 210, base = H - 30, top = 26;
      var slot = W / rows.length, bw = 92;
      var out = ['<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" role="img" aria-label="Gráfico de exercícios concluídos por tecnologia">'];
      [0.25, 0.5, 0.75, 1].forEach(function (f) {
        var y = base - f * (base - top);
        out.push('<line x1="0" x2="' + W + '" y1="' + y + '" y2="' + y + '" stroke="rgba(148,197,255,.12)" stroke-dasharray="4 5"/>');
      });
      rows.forEach(function (r, i) {
        var x = i * slot + (slot - bw) / 2;
        var pct = pctOf(r.completed, r.total);
        var hTotal = base - top;
        var hDone = pct === null ? 0 : (pct / 100) * hTotal;
        out.push('<rect x="' + x.toFixed(1) + '" y="' + top + '" width="' + bw + '" height="' + hTotal +
          '" rx="10" fill="rgba(148,197,255,.10)"/>');
        if (hDone > 0) {
          out.push('<rect class="bar-seg" data-i="' + i + '" x="' + x.toFixed(1) + '" y="' + (base - hDone).toFixed(1) +
            '" width="' + bw + '" height="' + hDone.toFixed(1) + '" rx="10" fill="' + r.tech.color +
            '" style="filter:drop-shadow(0 0 8px ' + r.tech.color + '66);transform-origin:' + (x + bw / 2) + 'px ' + base + 'px">' +
            '<title>' + esc(r.tech.label) + ': ' + fmt(numOr(r.completed, 0)) + ' de ' + fmt(numOr(r.total, 0)) + ' exercícios</title></rect>');
        }
        out.push('<text x="' + (x + bw / 2).toFixed(1) + '" y="' + (top - 9) + '" text-anchor="middle" font-size="13" font-weight="800" fill="#e8f2ff">' +
          (pct === null ? '—' : pct + '%') + '</text>');
        out.push('<text x="' + (x + bw / 2).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="middle" font-size="12" fill="#9db4d2">' +
          esc(r.tech.label) + ' · ' + fmt(numOr(r.completed, 0)) + '/' + fmt(numOr(r.total, 0)) + '</text>');
      });
      out.push('</svg>');
      chart = '<div class="chart-wrap"><div id="barsChart">' + out.join('') +
        '</div><div class="chart-tip" id="barsTip"></div></div>';
    }
    var legend = '<div class="legend">' + TECHS.map(function (t) {
      return '<span style="color:' + t.color + '"><i style="background:' + t.color + '"></i>' + esc(t.label) + '</span>';
    }).join('') +
      (num(ex.total) !== null
        ? '<span>' + fmt(numOr(ex.completed, 0)) + ' de ' + fmt(num(ex.total)) + ' exercícios concluídos</span>'
        : '') + '</div>';
    $('cardPerformance').innerHTML = head +
      '<p class="sub">Exercícios concluídos por tecnologia, com correção automática.</p>' +
      chart + legend + miniStats(ctx);

    if (!reduced) {
      $('cardPerformance').querySelectorAll('.bar-seg').forEach(function (seg, i) {
        seg.style.transform = 'scaleY(0)';
        seg.getBoundingClientRect();
        seg.style.transition = 'transform .9s cubic-bezier(.22,1,.36,1) ' + (i * 120) + 'ms';
        seg.style.transform = 'scaleY(1)';
      });
    }
    var tip = $('barsTip');
    if (tip) {
      var wrap = tip.parentElement;
      $('cardPerformance').querySelectorAll('.bar-seg').forEach(function (seg) {
        seg.addEventListener('pointerenter', function () {
          var r = rows[Number(seg.getAttribute('data-i'))];
          var rect = seg.getBoundingClientRect(), wr = wrap.getBoundingClientRect();
          tip.innerHTML = fmt(numOr(r.completed, 0)) + ' de ' + fmt(numOr(r.total, 0)) + ' exercícios' +
            '<small>' + esc(r.tech.label) + '</small>';
          tip.style.left = (rect.left - wr.left + rect.width / 2) + 'px';
          tip.style.top = (rect.top - wr.top) + 'px';
          tip.style.opacity = '1';
        });
        seg.addEventListener('pointerleave', function () { tip.style.opacity = '0'; });
      });
    }
  }

  /* ---------- anel de progresso + nivel ---------- */
  function renderProgress(ctx) {
    var overall = ctx.overall;
    var ap = ctx.apostilas, ex = ctx.exercises, level = ctx.level;
    var summary;
    if (num(ap.total) !== null || num(ex.total) !== null) {
      var parts = [];
      if (num(ap.total) !== null) parts.push(fmt(numOr(ap.opened, numOr(ap.completed, 0))) + ' de ' + fmt(num(ap.total)) + ' apostilas abertas');
      if (ex.proAccess !== false && num(ex.total) !== null) parts.push(fmt(numOr(ex.completed, 0)) + ' de ' + fmt(num(ex.total)) + ' exercícios');
      summary = parts.join(' e ') + '.';
    } else {
      summary = 'Seu progresso aparece aqui conforme você estuda.';
    }
    var lvl = num(level.level);
    var toNext = num(level.pointsToNext);
    var levelPct = num(level.progressPercent);
    var levelHtml = '';
    if (lvl !== null) {
      levelHtml = '<div style="width:100%">' +
        '<div class="bar-meta" style="margin:8px 0 6px"><span>Nível ' + fmt(lvl) +
        (level.title ? ' · ' + esc(level.title) : '') + '</span><span>' +
        (toNext !== null ? fmt(toNext) + ' pts p/ nível ' + fmt(lvl + 1) : '') + '</span></div>' +
        (levelPct !== null
          ? '<div class="bar gold" style="margin:0" role="progressbar" aria-valuenow="' + clampPct(levelPct) +
            '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso para o próximo nível"><i data-w="' + clampPct(levelPct) + '"></i></div>'
          : '') + '</div>';
    }
    $('cardProgress').innerHTML =
      '<h3>' + icon('i-target') + 'Progresso Geral</h3>' +
      '<div class="ring-wrap"><div class="ring">' +
      '<svg width="168" height="168" viewBox="0 0 168 168" role="img" aria-label="Progresso geral: ' +
      (overall === null ? 'sem registro ainda' : overall + '% do curso') + '">' +
      '<defs><linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">' +
      '<stop offset="0%" stop-color="#2ee6a8"/><stop offset="55%" stop-color="#35e0ff"/><stop offset="100%" stop-color="#8b5cf6"/>' +
      '</linearGradient></defs>' +
      '<circle class="track" cx="84" cy="84" r="72" fill="none" stroke-width="13"/>' +
      '<circle class="prog" id="ringProg" data-pct="' + (overall === null ? 0 : overall) +
      '" cx="84" cy="84" r="72" fill="none" stroke-width="13" stroke-dasharray="452.4" stroke-dashoffset="452.4"/>' +
      '</svg><div class="center"><b>' + (overall === null ? '—' : countSpan(overall) + '%') +
      '</b><span>do curso</span></div></div>' +
      '<p class="sub" style="text-align:center">' + esc(summary) + '</p>' + levelHtml + '</div>';
  }

  /* ---------- proximas aulas + busca ---------- */
  function renderLessons(ctx) {
    var upcoming = (arr(ctx.apostilas.upcomingLessons).length ? arr(ctx.apostilas.upcomingLessons) : arr(ctx.apostilas.upcoming)).map(obj).filter(function (l) { return l.title || l.slug; });
    if (!upcoming.length && obj(ctx.apostilas.nextLesson).slug) upcoming = [obj(ctx.apostilas.nextLesson)];
    var list = $('lessonList');
    if (!upcoming.length) {
      list.innerHTML = '<div class="empty-note">Nenhuma próxima aula na fila agora. ' +
        '<a href="apostilas.html">Ver todas as apostilas</a></div>';
      $('lessonEmpty').hidden = true;
      return;
    }
    list.innerHTML = upcoming.map(function (lesson) {
      var tech = techOf(lesson.technology);
      var number = num(lesson.number);
      var title = str(lesson.title) || ('Apostila' + (number !== null ? ' ' + fmt(number) : ''));
      var searchText = (tech.label + ' ' + title + ' apostila ' + (number !== null ? number : '')).toLowerCase();
      return '<a class="lesson" href="' + esc(lessonHref(lesson)) + '" data-search="' + esc(searchText) + '">' +
        '<span class="ico ' + tech.cls + '" aria-hidden="true">' + esc(tech.short) + '</span>' +
        '<span><b>' + esc(title) + '</b><small>' + esc(tech.label) +
        (number !== null ? ' · Apostila ' + fmt(number) : '') + ' · leitura e mão na massa</small></span>' +
        '<span class="go">' + icon('i-arrow') + '</span></a>';
    }).join('');
    $('lessonEmpty').hidden = true;
  }
  function setupSearch() {
    var input = $('searchInput');
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      var visible = 0;
      document.querySelectorAll('#lessonList .lesson').forEach(function (l) {
        var hit = !q || (str(l.getAttribute('data-search')) + ' ' + l.textContent.toLowerCase()).indexOf(q) !== -1;
        l.style.display = hit ? '' : 'none';
        if (hit) visible++;
      });
      $('lessonEmpty').hidden = visible !== 0;
    });
  }

  /* ---------- cursos ---------- */
  function renderCourses(ctx) {
    var apTotal = num(ctx.apostilas.total);
    var exTotal = num(ctx.exercises.total);
    if (apTotal !== null) {
      $('coursesSubtitle').textContent = 'Três trilhas e ' + fmt(apTotal) + ' apostilas' +
        (ctx.isPro && exTotal !== null ? ', com ' + fmt(exTotal) + ' exercícios de correção automática.' : '.');
    }
    var next = obj(ctx.apostilas.nextLesson);
    $('courseGrid').innerHTML = TECHS.map(function (tech) {
      var ap = byTech(ctx.apostilas, tech);
      var ex = byTech(ctx.exercises, tech);
      var allowed = techAllowed(ctx, tech);
      var pct = num(ap.percentOpened) !== null ? clampPct(num(ap.percentOpened)) : pctOf(ap.opened, ap.total);
      var metaAp = num(ap.total) !== null ? fmt(numOr(ap.opened, numOr(ap.completed, 0))) + '/' + fmt(num(ap.total)) : '—';
      var metaEx = ctx.isPro && num(ex.total) !== null ? fmt(numOr(ex.completed, 0)) + '/' + fmt(num(ex.total)) : 'Pro';
      var continueHref = next.slug && techOf(next.technology).key === tech.key ? lessonHref(next) : 'apostilas.html';
      var overlay = '';
      if (!allowed) {
        var title, text;
        if (!ctx.paymentOk) {
          title = tech.label + ' aguardando pagamento';
          text = 'Assim que o pagamento for confirmado, este curso é liberado para você.';
        } else {
          title = tech.label + ' é do Plano Pro';
          text = tech.key === 'CSS'
            ? 'No Beta você domina o HTML. No Pro, libera CSS, JavaScript, exercícios e certificado.'
            : 'Complete a formação front-end com lógica, DOM, prova final e certificado.';
        }
        overlay = '<div class="locked-overlay" style="display:flex">' +
          '<span class="lock-ring">' + icon('i-lock') + '</span><b>' + esc(title) + '</b>' +
          '<p>' + esc(text) + '</p>' +
          '<a class="btn btn-gold" href="planos.html">' + (ctx.paymentOk ? 'Conhecer o Plano Pro' : 'Ver planos e pagamento') + '</a></div>';
      }
      return '<article class="card course reveal in">' +
        '<div class="head"><span class="brasao ico ' + tech.cls + '" aria-hidden="true">' + tech.brasao + '</span>' +
        '<div><h3>' + esc(tech.label) + '</h3><p class="sub">' + esc(tech.desc) + '</p></div></div>' +
        '<div class="body">' +
        (pct !== null
          ? '<div class="bar" role="progressbar" aria-valuenow="' + pct + '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso de ' +
            esc(tech.label) + '"><i data-w="' + pct + '"></i></div>' +
            '<div class="bar-meta"><span>' + pct + '% aberto</span><span>' +
            fmt(numOr(ap.opened, numOr(ap.completed, 0))) + ' de ' + fmt(num(ap.total)) + ' apostilas abertas</span></div>'
          : '<p class="sub" style="margin-top:14px">Progresso ainda sem registro.</p>') +
        '<div class="meta"><div><b>' + esc(metaAp) + '</b><span>apostilas abertas</span></div>' +
        '<div><b>' + esc(metaEx) + '</b><span>exercícios feitos</span></div></div>' +
        (allowed
          ? '<a class="btn btn-primary btn-block" style="margin-top:14px" href="' + esc(continueHref) + '">Continuar ' +
            esc(tech.label) + icon('i-arrow') + '</a>'
          : '<span class="btn btn-ghost btn-block" style="margin-top:14px" aria-hidden="true">Continuar ' + esc(tech.label) + '</span>') +
        '</div>' + overlay + '</article>';
    }).join('');
  }

  /* ---------- missao do dia (estado real, sem recompensa em pontos) ---------- */
  function missionHref(ctx, item) {
    var key = (str(item.id) + ' ' + str(item.title)).toLowerCase();
    if (/gabriela|pergunta|\bia\b|duvida|dúvida/.test(key)) return 'ia-gabriela.html';
    if (/exerc/.test(key)) return ctx.isPro ? 'exercicios.html' : 'planos.html';
    if (/prova|simulado|certific/.test(key)) return ctx.isPro ? 'prova-final.html' : 'planos.html';
    var next = obj(ctx.apostilas.nextLesson);
    if (/apostila|aula|ler|leitura|revis/.test(key)) return next.slug ? lessonHref(next) : 'apostilas.html';
    return safeHref(item.href, 'apostilas.html');
  }
  function renderMission(ctx) {
    var items = (arr(ctx.mission.items).length ? arr(ctx.mission.items) : arr(ctx.mission.tasks)).map(obj);
    var done = num(ctx.mission.completedCount);
    if (done === null) done = num(ctx.mission.doneCount);
    if (done === null) done = items.filter(function (t) { return t.done; }).length;
    var total = num(ctx.mission.totalCount) || num(ctx.mission.total) || items.length;
    var head = '<h3>' + icon('i-target') + 'Missão do Dia</h3>';
    if (!items.length) {
      $('cardMission').innerHTML = head +
        '<p class="sub">Suas tarefas de hoje aparecem aqui.</p>' +
        '<div class="empty-note">Nenhuma missão registrada para hoje ainda.<br>' +
        '<a href="apostilas.html">Abrir as apostilas</a> e começar pelo próximo passo.</div>';
      return;
    }
    var pct = total > 0 ? clampPct((done / total) * 100) : 0;
    $('cardMission').innerHTML = head +
      '<p class="sub">' + (done >= total
        ? 'Missão de hoje completa. A Gabriela está orgulhosa de você.'
        : 'Complete as tarefas de hoje para manter o ritmo da formação.') + '</p>' +
      '<div id="missionList">' + items.map(function (item) {
        var current = num(item.current), target = num(item.target);
        var progress = current !== null && target !== null
          ? fmt(current) + ' de ' + fmt(target)
          : (item.done ? 'feito' : 'a fazer');
        return '<a class="task' + (item.done ? ' done' : '') + '" href="' + esc(missionHref(ctx, item)) + '"' +
          ' aria-label="' + esc(str(item.title) || 'Tarefa da missão') + (item.done ? ' (concluída)' : '') + '">' +
          '<span class="box">' + icon('i-check') + '</span>' +
          '<span><b>' + esc(str(item.title) || str(item.label) || 'Tarefa') + '</b>' +
          '<small>' + (item.done ? 'Concluída hoje' : 'Toque para fazer agora') + '</small></span>' +
          '<span class="prog">' + esc(progress) + '</span></a>';
      }).join('') + '</div>' +
      '<div class="bar" style="margin-top:18px" role="progressbar" aria-valuenow="' + pct +
      '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso da missão do dia"><i data-w="' + pct + '"></i></div>' +
      '<div class="bar-meta" style="margin-bottom:0"><span>' + fmt(done) + ' de ' + fmt(total) +
      ' tarefas concluídas</span><span>' + pct + '%</span></div>';
  }

  /* ---------- medalhas ---------- */
  var TIER = {
    gold: { cls: 'gold', label: 'Ouro', rank: 4 },
    neon: { cls: 'neon', label: 'Neon JL Code', rank: 3 },
    silver: { cls: 'silver', label: 'Prata', rank: 2 },
    bronze: { cls: 'bronze', label: 'Bronze', rank: 1 }
  };
  function tierOf(m) {
    var t = str(m.tier).toLowerCase();
    if (t.indexOf('gold') !== -1 || t.indexOf('ouro') !== -1) return TIER.gold;
    if (t.indexOf('neon') !== -1) return TIER.neon;
    if (t.indexOf('silver') !== -1 || t.indexOf('prata') !== -1) return TIER.silver;
    return TIER.bronze;
  }
  function medalPhoto(m, locked) {
    var tier = tierOf(m);
    return '<span class="medal3d medal-photo ' + tier.cls + (locked ? ' locked-state' : '') +
      '" role="img" aria-label="Medalha ' + esc(str(m.name)) + (locked ? ' (bloqueada)' : '') + '">' +
      '<span class="medal-img" aria-hidden="true"></span>' +
      (locked ? '<span class="medal-lock">' + icon('i-lock') + '</span>' : '') + '</span>';
  }
  function renderShowcase(ctx) {
    var medals = ctx.medals;
    var unlocked = medals.filter(function (m) { return m.unlocked; });
    var head = '<div class="showcase-head"><div>' +
      '<h3>' + icon('i-medal') + 'Vitrine de medalhas</h3>' +
      '<p class="sub">Suas maiores conquistas até aqui. Continue estudando para encher o pódio.</p></div>' +
      (medals.length
        ? '<span class="medal-count">' + icon('i-trophy') + fmt(unlocked.length) + ' de ' + fmt(medals.length) + ' medalhas</span>'
        : '') + '</div>';
    if (!medals.length) {
      $('cardShowcase').innerHTML = head +
        '<div class="empty-note">Suas medalhas aparecem aqui conforme você avança na formação.</div>';
      return;
    }
    // Podio: 3 desbloqueadas de maior tier; se faltarem, completa com as proximas (bloqueadas).
    var podiumPool = unlocked.slice().sort(function (a, b) {
      return tierOf(b).rank - tierOf(a).rank || medalPercent(b) - medalPercent(a);
    });
    var fillers = medals.filter(function (m) { return !m.unlocked; })
      .sort(function (a, b) { return medalPercent(b) - medalPercent(a); });
    var top3 = podiumPool.slice(0, 3);
    while (top3.length < 3 && fillers.length) top3.push(fillers.shift());
    var order = [1, 0, 2]; // 2o, 1o, 3o
    var placeCls = ['first', 'second', 'third'];
    var podium = '<div class="podium" aria-label="Três principais medalhas">' + order.map(function (idx) {
      var m = top3[idx];
      if (!m) return '<div class="podium-item ' + placeCls[idx] + '"><span class="place">' + (idx + 1) +
        '</span><div class="podium-base"></div></div>';
      var locked = !m.unlocked;
      return '<div class="podium-item ' + placeCls[idx] + (locked ? ' locked-podium' : '') + '">' +
        '<span class="place">' + (idx + 1) + '</span>' + medalPhoto(m, locked) +
        '<b>' + esc(str(m.name)) + '</b><small>' +
        (locked ? 'A caminho · ' + medalPercent(m) + '%' : esc(str(m.description))) + '</small>' +
        '<div class="podium-base"></div></div>';
    }).join('') + '</div>';

    var next = nextMedalOf(ctx);
    var nextHtml;
    if (next) {
      var rem = medalRemaining(next);
      var pct = medalPercent(next);
      nextHtml = '<div class="next-medal">' + medalPhoto(next, true) +
        '<div><b>Próxima medalha: ' + esc(str(next.name)) + '</b>' +
        '<p>' + esc(str(next.description)) +
        (rem !== null && rem > 0 ? ' Faltam ' + fmt(rem) + ' para desbloquear.' : '') + '</p>' +
        '<div class="bar" role="progressbar" aria-valuenow="' + pct + '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso para a próxima medalha"><i data-w="' + pct + '"></i></div>' +
        '<div class="bar-meta" style="margin:0"><span>' +
        (num(next.current) !== null && num(next.target) !== null
          ? fmt(num(next.current)) + ' de ' + fmt(num(next.target))
          : 'Em andamento') +
        '</span><span>' + pct + '%</span></div></div>' +
        '<div class="reward">' + esc(tierOf(next).label) + '<small>medalha</small></div></div>';
    } else {
      nextHtml = '<div class="next-medal"><div><b>Todas as medalhas desbloqueadas!</b>' +
        '<p>Você completou a coleção de conquistas da formação. Que orgulho.</p></div></div>';
    }
    $('cardShowcase').innerHTML = head + podium + nextHtml;
  }

  function renderMedalGrid(ctx) {
    var grid = $('achGrid');
    if (!ctx.medals.length) {
      grid.innerHTML = '<div class="empty-note medal-empty">Nenhuma medalha registrada ainda. ' +
        'Estude, pratique e pergunte à Gabriela para começar sua coleção.</div>';
      return;
    }
    grid.innerHTML = ctx.medals.map(function (m) {
      var tier = tierOf(m);
      var locked = !m.unlocked;
      var pct = medalPercent(m);
      return '<div class="ach' + (locked ? ' locked' : '') + '" data-state="' + (locked ? 'next' : 'unlocked') +
        '" data-medal-id="' + esc(str(m.id)) + '">' +
        medalPhoto(m, locked) +
        '<b>' + esc(str(m.name)) + '</b><small>' + esc(str(m.description)) + '</small>' +
        '<span class="tier ' + tier.cls + '">' + esc(tier.label) + '</span>' +
        (locked
          ? '<div class="bar" role="progressbar" aria-valuenow="' + pct + '" aria-valuemin="0" aria-valuemax="100" aria-label="Progresso da medalha ' +
            esc(str(m.name)) + '"><i data-w="' + pct + '"></i></div><small>' +
            (num(m.current) !== null && num(m.target) !== null
              ? fmt(num(m.current)) + ' de ' + fmt(num(m.target)) + ' · ' + pct + '%'
              : pct + '% do caminho') + '</small>'
          : '<small>Desbloqueada</small>') +
        '</div>';
    }).join('');
  }
  function setupMedalFilter() {
    document.querySelectorAll('[data-filter]').forEach(function (chip) {
      chip.addEventListener('click', function () {
        document.querySelectorAll('[data-filter]').forEach(function (c) {
          c.classList.remove('active');
          c.setAttribute('aria-pressed', 'false');
        });
        chip.classList.add('active');
        chip.setAttribute('aria-pressed', 'true');
        var f = chip.getAttribute('data-filter');
        document.querySelectorAll('#achGrid .ach').forEach(function (a) {
          a.style.display = (f === 'all' || a.getAttribute('data-state') === f) ? '' : 'none';
        });
      });
    });
  }

  /* ---------- celebracao de desbloqueio (uma vez por medalha nova) ---------- */
  function burstConfetti() {
    if (reduced) return;
    var colors = ['#ffd84d', '#35e0ff', '#8b5cf6', '#ff4fa3', '#2ee6a8', '#ffffff'];
    for (var i = 0; i < 70; i++) {
      var piece = document.createElement('span');
      piece.className = 'confetti-piece';
      piece.style.background = colors[i % colors.length];
      piece.style.left = '50%';
      piece.style.top = '42%';
      if (i % 3 === 0) piece.style.borderRadius = '50%';
      document.body.appendChild(piece);
      var angle = Math.random() * Math.PI * 2;
      var distance = 150 + Math.random() * 330;
      var x = Math.cos(angle) * distance;
      var y = Math.sin(angle) * distance - 130;
      var rot = (Math.random() * 720 - 360) + 'deg';
      var anim = piece.animate([
        { transform: 'translate(-50%,-50%) rotate(0deg)', opacity: 1 },
        { transform: 'translate(calc(-50% + ' + x + 'px), calc(-50% + ' + (y + 260) + 'px)) rotate(' + rot + ')', opacity: 0 }
      ], { duration: 1250 + Math.random() * 750, easing: 'cubic-bezier(.16,.84,.3,1)' });
      anim.onfinish = (function (el) { return function () { el.remove(); }; })(piece);
    }
  }
  var unlockQueue = [];
  function showNextUnlock() {
    var overlay = $('unlockOverlay');
    var medal = unlockQueue.shift();
    if (!medal) {
      overlay.classList.remove('show');
      overlay.setAttribute('aria-hidden', 'true');
      return;
    }
    $('unlockMedal').innerHTML = medalPhoto(medal, false);
    $('unlockTitle').textContent = str(medal.name);
    $('unlockText').textContent = str(medal.description) +
      ' A Gabriela, o Orion e a Aurora estão comemorando com você.';
    $('unlockReward').textContent = 'Medalha de ' + tierOf(medal).label;
    overlay.classList.add('show');
    overlay.setAttribute('aria-hidden', 'false');
    burstConfetti();
    showToast('Conquista desbloqueada: ' + str(medal.name));
    var card = document.querySelector('#achGrid .ach[data-medal-id="' + str(medal.id).replace(/"/g, '') + '"]');
    if (card) {
      card.classList.add('just-unlocked');
      setTimeout(function () { card.classList.remove('just-unlocked'); }, 1400);
    }
    var close = $('unlockClose');
    if (close) close.focus();
  }
  function setupUnlock() {
    var overlay = $('unlockOverlay');
    $('unlockClose').addEventListener('click', showNextUnlock);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) showNextUnlock(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && overlay.classList.contains('show')) showNextUnlock();
    });
  }
  function checkNewMedals(ctx) {
    var userId = ctx.user.id;
    if (userId === null || userId === undefined || userId === '') return;
    var key = 'jlcode-medals-seen-' + str(userId);
    var unlocked = ctx.medals.filter(function (m) { return m.unlocked && m.id !== null && m.id !== undefined; });
    var seen = null;
    try {
      var raw = window.localStorage.getItem(key);
      if (raw) seen = JSON.parse(raw);
    } catch (e) { seen = null; }
    var unlockedIds = unlocked.map(function (m) { return str(m.id); });
    if (!Array.isArray(seen)) {
      // Primeira visita: so registra, sem celebrar retroativo.
      try { window.localStorage.setItem(key, JSON.stringify(unlockedIds)); } catch (e) { /* sem storage */ }
      return;
    }
    var fresh = unlocked.filter(function (m) { return seen.indexOf(str(m.id)) === -1; });
    try { window.localStorage.setItem(key, JSON.stringify(unlockedIds)); } catch (e) { /* sem storage */ }
    if (fresh.length) {
      unlockQueue = fresh.slice();
      setTimeout(showNextUnlock, reduced ? 0 : 700);
    }
  }

  /* ---------- reta final (Orion/Aurora) ---------- */
  function renderFinal(ctx) {
    var exam = ctx.exam;
    var daysActive = num(exam.daysActive);
    var paid = num(exam.paidPeriods);
    var dayPct = daysActive !== null ? clampPct((Math.min(daysActive, 85) / 85) * 100) : 0;
    var paidPct = paid !== null ? clampPct((Math.min(paid, 6) / 6) * 100) : 0;
    var title, text, actions;
    if (exam.certificate) {
      title = 'Você se formou na JL Code';
      text = 'Certificado emitido e formação concluída. Continue revisando e praticando para manter o ritmo de programador front-end.';
      actions = '<a class="btn btn-gold" href="certificado.html">' + icon('i-award') + 'Ver meu certificado</a>' +
        '<a class="btn btn-ghost" href="exercicios.html">Continuar praticando</a>';
    } else if (!ctx.isPro) {
      title = 'Sua formação completa está no Plano Pro';
      text = 'No Pro você libera CSS, JavaScript, os exercícios com correção automática e, aos 85 dias do curso de 3 meses com os 6 períodos pagos, a prova final com certificado a partir de 80%.';
      actions = '<a class="btn btn-gold" href="planos.html">Conhecer o Plano Pro</a>' +
        '<a class="btn btn-ghost" href="apostilas.html">Continuar no HTML</a>';
    } else if (exam.canAttempt) {
      title = 'Sua prova final está liberada';
      text = 'São 40 questões sorteadas de um banco de 150, mais 3 desafios práticos, em 90 minutos. Com 80% ou mais, seu certificado sai automaticamente. Boa prova!';
      actions = '<a class="btn btn-primary" href="prova-final.html">' + icon('i-play') + 'Fazer a prova final</a>' +
        '<a class="btn btn-ghost" href="exercicios.html">Treinar mais um pouco</a>';
    } else {
      var remaining = examDaysRemaining(ctx);
      title = 'Sua prova final está chegando';
      text = 'A prova libera aos 85 dias do curso de 3 meses, com os 6 períodos pagos. São 40 questões sorteadas de um banco de 150, mais 3 desafios práticos, em 90 minutos. Com 80% ou mais, seu certificado sai automaticamente.' +
        (remaining !== null ? ' Faltam ' + fmt(remaining) + (remaining === 1 ? ' dia.' : ' dias.') : '');
      actions = '<a class="btn btn-primary" href="exercicios.html">' + icon('i-target') + 'Treinar para a prova</a>' +
        '<a class="btn btn-ghost" href="prova-final.html">Ver como é a prova</a>';
    }
    var bars = '';
    if (ctx.isPro || exam.certificate) {
      bars =
        '<div style="margin-top:20px"><div class="bar-meta" style="margin:0 0 7px"><span>Dias de curso</span><span>' +
        (daysActive !== null ? '<b style="color:var(--text)">' + fmt(Math.min(daysActive, 85)) + '</b> de 85 dias' : '85 dias') +
        '</span></div><div class="bar" style="margin:0" role="progressbar" aria-valuenow="' + dayPct +
        '" aria-valuemin="0" aria-valuemax="100" aria-label="Dias de curso"><i data-w="' + dayPct + '"></i></div></div>' +
        '<div style="margin-top:16px"><div class="bar-meta" style="margin:0 0 7px"><span>Períodos pagos</span><span>' +
        (paid !== null ? '<b style="color:var(--text)">' + fmt(paid) + '</b> de 6 períodos' : '6 períodos') +
        '</span></div><div class="bar violet" style="margin:0" role="progressbar" aria-valuenow="' + paidPct +
        '" aria-valuemin="0" aria-valuemax="100" aria-label="Períodos pagos"><i data-w="' + paidPct + '"></i></div></div>';
      var best = num(exam.bestScore);
      var attempts = num(exam.attempts);
      if (attempts !== null && attempts > 0) {
        bars += '<p class="sub" style="margin-top:14px">Tentativas realizadas: ' + fmt(attempts) +
          (best !== null ? ' · melhor nota: ' + fmt(best) + '%' : '') + '.</p>';
      }
    }
    $('finalLeft').innerHTML =
      '<span class="eyebrow">Reta final</span>' +
      '<h2 style="font-size:clamp(22px,2.4vw,30px);letter-spacing:-.02em;margin:8px 0">' + esc(title) + '</h2>' +
      '<p class="sub" style="max-width:560px">' + esc(text) + '</p>' + bars +
      '<div style="display:flex;gap:11px;flex-wrap:wrap;margin-top:22px">' + actions + '</div>';
  }

  /* ---------- interacoes fixas ---------- */
  function setupBell() {
    var btn = $('bellBtn'), pop = $('bellPop');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = pop.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('click', function (e) {
      if (!pop.contains(e.target)) {
        pop.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        pop.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
      }
    });
  }
  function setupParallax() {
    if (reduced || !window.matchMedia('(pointer: fine)').matches) return;
    var topbar = $('topbar'), heroBg = $('heroBg');
    if (!topbar || !heroBg) return;
    topbar.addEventListener('pointermove', function (e) {
      var r = topbar.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      heroBg.style.transform = 'translate(' + (x * -14) + 'px,' + (y * -10) + 'px) scale(1.03)';
    });
    topbar.addEventListener('pointerleave', function () { heroBg.style.transform = ''; });
  }
  function setupLogout() {
    var btn = $('logoutBtn');
    if (!btn) return;
    btn.addEventListener('click', function () {
      btn.disabled = true;
      fetch('/api/auth/logout', { method: 'POST', credentials: 'same-origin' })
        .catch(function () { /* sai mesmo se a rede falhar */ })
        .then(function () { window.location.href = 'login.html'; });
    });
  }

  /* ---------- render geral + carga ---------- */
  function render(data) {
    var ctx = buildContext(obj(data));
    $('statePanel').hidden = true;
    $('dashApp').hidden = false;
    renderTop(ctx);
    renderNotifications(ctx);
    renderPhrases(ctx);
    renderCardCourse(ctx);
    renderCardExam(ctx);
    renderCardLast(ctx);
    renderCardActivity(ctx);
    renderPerformance(ctx);
    renderProgress(ctx);
    renderLessons(ctx);
    renderCourses(ctx);
    renderMission(ctx);
    renderShowcase(ctx);
    renderMedalGrid(ctx);
    renderFinal(ctx);
    setupReveal();
    // Cursos sao renderizados ja visiveis: anima barras/contadores deles tambem.
    animateIn($('courseGrid'));
    checkNewMedals(ctx);
  }

  function load() {
    showState('loading');
    fetch('/api/student/dashboard', {
      method: 'GET',
      credentials: 'same-origin',
      headers: { Accept: 'application/json' }
    }).then(function (res) {
      if (res.status === 401 || res.status === 403) {
        showState('auth');
        return null;
      }
      if (!res.ok) throw new Error('dashboard ' + res.status);
      return res.json();
    }).then(function (data) {
      if (data === null) return;
      render(data);
    }).catch(function () {
      showState('error');
    });
  }

  setupBell();
  setupSearch();
  setupMedalFilter();
  setupUnlock();
  setupParallax();
  setupLogout();
  load();
})();
