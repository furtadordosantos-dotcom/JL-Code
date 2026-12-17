const api = async (url, options = {}) => {
  let response;
  try {
    response = await fetch(url, { credentials: 'same-origin', headers: { Accept: 'application/json', 'Content-Type': 'application/json', ...(options.headers || {}) }, ...options });
  } catch {
    throw new Error('Não foi possível conectar ao servidor. Atualize a página e tente novamente.');
  }
  const raw = response.status === 204 ? '' : await response.text();
  let data = {};
  try { data = raw ? JSON.parse(raw) : {}; } catch { /* resposta de infraestrutura sem JSON */ }
  if (!response.ok) throw new Error(data.error || `O servidor não respondeu corretamente (erro ${response.status}). Tente novamente em instantes.`);
  return data;
};
const money = (cents) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(cents / 100);
const escapeHtml = (value) => String(value ?? '').replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[char]));
document.querySelectorAll('.nav-toggle').forEach((button) => button.addEventListener('click', () => button.nextElementSibling.classList.toggle('open')));
document.querySelectorAll('#logout-link').forEach((link) => link.addEventListener('click', async (event) => { event.preventDefault(); await api('/api/auth/logout', { method: 'POST' }); location.href = 'index.html'; }));
async function loadNavigationUser() {
  const navigation = document.querySelector('.nav-links');
  if (!navigation) return;
  try {
    const { user } = await api('/api/auth/me');
    const name = user.name.split(' ')[0];
    if (!navigation.querySelector('.user-nav')) {
      const greeting = document.createElement('span');
      greeting.className = 'user-nav';
      greeting.textContent = `Olá, ${name}`;
      greeting.style.cssText = 'display:inline-flex;align-items:center;padding:8px 11px;border:1px solid #2b5a84;border-radius:999px;background:#0b213b;color:#dceeff;font-size:.85rem;white-space:nowrap';
      navigation.prepend(greeting);
    }
    if (!navigation.querySelector('[href="apostilas.html"]')) {
      const apostilas = document.createElement('a');
      apostilas.href = 'apostilas.html';
      apostilas.textContent = 'Apostilas';
      const exercicios = document.createElement('a');
      exercicios.href = 'exercicios.html';
      exercicios.textContent = 'Exercícios';
      navigation.prepend(exercicios);
      navigation.prepend(apostilas);
    }
    const loginLink = navigation.querySelector('a[href="login.html"]');
    const registerLink = navigation.querySelector('a[href="cadastro.html"]');
    if (loginLink) { loginLink.href = 'aluno.html'; loginLink.textContent = 'Minha área'; }
    if (registerLink) {
      registerLink.href = '#sair';
      registerLink.textContent = 'Sair';
      registerLink.addEventListener('click', async (event) => {
        event.preventDefault();
        await api('/api/auth/logout', { method: 'POST' });
        location.href = 'index.html';
      }, { once: true });
    }
  } catch { /* visitante permanece com os links públicos */ }
}
loadNavigationUser();

const feedback = (element, message, type = 'error') => { if (element) { element.textContent = message; element.className = `form-feedback ${type}`; } };
// Camada visual do login aurora (login-aurora.js), quando presente na página.
// Só apresentação: endpoints, payloads, mensagens e redirecionamentos são os mesmos de sempre.
const aurora = () => window.JLAuthAurora || null;
const authError = (area, message) => { feedback(area, message); aurora()?.storm(); };
const authSuccess = (area, message) => { feedback(area, message, 'success'); aurora()?.flood(); };
const loginForm = document.querySelector('#login-form');
if (loginForm) loginForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(loginForm));
  const area = document.querySelector('#form-feedback');
  feedback(area, 'Entrando…', '');
  aurora()?.busy(loginForm, 'Conectando...');
  aurora()?.say('Conectando você com a aurora...', true);
  try {
    await api('/api/auth/login', { method: 'POST', body: JSON.stringify(data) });
    authSuccess(area, 'Bem-vindo de volta, programador!');
    aurora()?.say('Você conseguiu! Bem-vindo de volta!', true);
    setTimeout(() => { location.href = 'aluno.html'; }, aurora()?.successDelay ?? 0);
  } catch (error) {
    aurora()?.idle(loginForm);
    authError(area, error.message);
  }
});
const registerForm = document.querySelector('#register-form');
if (registerForm) registerForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(registerForm));
  const area = document.querySelector('#form-feedback');
  if (data.password !== data.confirmPassword) return authError(area, 'As senhas não coincidem.');
  feedback(area, 'Criando sua conta…', '');
  aurora()?.busy(registerForm, 'Criando sua conta...');
  try {
    const result = await api('/api/auth/register', { method: 'POST', body: JSON.stringify(data) });
    authSuccess(area, result.message);
    setTimeout(() => { location.href = 'login.html'; }, 1200);
  } catch (error) {
    aurora()?.idle(registerForm);
    authError(area, error.message);
  }
});
const authParams = new URLSearchParams(location.search);
const loginPanel = document.querySelector('#login-panel');
const forgotPasswordPanel = document.querySelector('#forgot-password-panel');
const resetPasswordPanel = document.querySelector('#reset-password-panel');
if (authParams.get('recuperar') === '1' && forgotPasswordPanel) { loginPanel.hidden = true; forgotPasswordPanel.hidden = false; }
if (authParams.get('redefinir') === '1' && resetPasswordPanel) { loginPanel.hidden = true; resetPasswordPanel.hidden = false; }
const forgotPasswordForm = document.querySelector('#forgot-password-form');
if (forgotPasswordForm) forgotPasswordForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const area = document.querySelector('#forgot-feedback') || document.querySelector('#form-feedback');
  feedback(area, 'Enviando link seguro…', '');
  aurora()?.busy(forgotPasswordForm, 'Enviando link seguro...');
  try {
    const data = await api('/api/auth/forgot-password', { method: 'POST', body: JSON.stringify(Object.fromEntries(new FormData(forgotPasswordForm))) });
    aurora()?.idle(forgotPasswordForm);
    authSuccess(area, data.message);
  } catch (error) {
    aurora()?.idle(forgotPasswordForm);
    authError(area, error.message);
  }
});
const resetPasswordForm = document.querySelector('#reset-password-form');
if (resetPasswordForm) resetPasswordForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const area = document.querySelector('#reset-feedback') || document.querySelector('#form-feedback');
  const data = Object.fromEntries(new FormData(resetPasswordForm));
  const token = new URLSearchParams(location.search).get('token');
  if (!token) return authError(area, 'Link de recuperação inválido. Solicite um novo e-mail.');
  if (data.password !== data.confirmPassword) return authError(area, 'As senhas não coincidem.');
  feedback(area, 'Salvando nova senha…', '');
  aurora()?.busy(resetPasswordForm, 'Salvando nova senha...');
  try {
    const result = await api('/api/auth/reset-password', { method: 'POST', body: JSON.stringify({ ...data, token }) });
    authSuccess(area, result.message);
    setTimeout(() => { location.href = 'login.html'; }, 1400);
  } catch (error) {
    aurora()?.idle(resetPasswordForm);
    authError(area, error.message);
  }
});
const resendVerification = document.querySelector('#resend-verification');
if (resendVerification) resendVerification.addEventListener('click', async () => {
  const area = document.querySelector('#form-feedback');
  const email = loginForm?.elements.email?.value.trim();
  if (!email) return authError(area, 'Informe o seu e-mail para reenviar a confirmação.');
  feedback(area, 'Enviando e-mail de confirmação…', '');
  resendVerification.disabled = true;
  try {
    const data = await api('/api/auth/resend-verification', { method: 'POST', body: JSON.stringify({ email }) });
    authSuccess(area, data.message);
  } catch (error) {
    authError(area, error.message);
  } finally {
    resendVerification.disabled = false;
  }
});

let selectedPlan = null;
const plans = { BETA: { name: 'Plano Beta', price: 12990 }, PRO: { name: 'Plano Pro', price: 19990 } };
const planPeriods = { BETA: 1, PRO: 1 };
const accessText = (days) => { const months = Math.floor(days / 30), remaining = days % 30; return !months ? `${days} dias` : `${days} dias — ${months} ${months === 1 ? 'mês' : 'meses'}${remaining ? ` e ${remaining} dias` : ''}`; };
function planTerms(plan) { const periods = planPeriods[plan], accessDays = periods * 15, amountCents = plans[plan].price * periods; return { periods, accessDays, amountCents }; }
function updateCheckoutSummary() { if (!selectedPlan) return; const item = plans[selectedPlan], terms = planTerms(selectedPlan), planLabel = document.querySelector('#checkout-plan'), accessLabel = document.querySelector('#checkout-access'), valueLabel = document.querySelector('#checkout-value'); if (planLabel) planLabel.textContent = `${item.name} · ${terms.periods} ${terms.periods === 1 ? 'período' : 'períodos'}`; if (accessLabel) accessLabel.textContent = accessText(terms.accessDays); if (valueLabel) valueLabel.textContent = money(terms.amountCents); }
function renderPlanTerms(plan) { const terms = planTerms(plan), periodsLabel = document.querySelector(`[data-plan-periods="${plan}"]`), priceLabel = document.querySelector(`[data-plan-price="${plan}"]`), accessLabel = document.querySelector(`[data-plan-access="${plan}"]`), summaryLabel = document.querySelector(`[data-plan-summary="${plan}"]`), decrease = document.querySelector(`[data-period-change="-1"][data-plan="${plan}"]`); if (periodsLabel) periodsLabel.textContent = terms.periods; if (priceLabel) priceLabel.textContent = money(terms.amountCents); if (accessLabel) accessLabel.textContent = `${accessText(terms.accessDays)} de acesso`; if (summaryLabel) summaryLabel.textContent = `${accessText(terms.accessDays)} de acesso · Total ${money(terms.amountCents)}`; if (decrease) decrease.disabled = terms.periods === 1; if (selectedPlan === plan) updateCheckoutSummary(); }
function selectPlan(plan) { selectedPlan = plan; const item = plans[plan], terms = planTerms(plan); updateCheckoutSummary(); const message = document.querySelector('#payment-message'); if (message) message.textContent = `${item.name} selecionado para ${accessText(terms.accessDays)}. Você poderá escolher Pix ou cartão no checkout seguro.`; document.querySelector('#pagamento')?.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
document.querySelectorAll('.select-plan').forEach((button) => button.addEventListener('click', () => selectPlan(button.dataset.plan)));
document.querySelectorAll('[data-period-change]').forEach((button) => button.addEventListener('click', () => { const plan = button.dataset.plan, change = Number(button.dataset.periodChange); planPeriods[plan] = plan === 'BETA' ? 1 : Math.max(1, planPeriods[plan] + change); renderPlanTerms(plan); }));
Object.keys(plans).forEach(renderPlanTerms);
async function startInfinitePayCheckout(paymentMethod, button) {
  const notice = document.querySelector('#payment-notice');
  if (!selectedPlan) { notice.textContent = 'Escolha um plano antes de continuar.'; notice.className = 'payment-notice error'; return; }
  const checkoutButtons = [...document.querySelectorAll('[data-payment-method]')];
  checkoutButtons.forEach((item) => { item.disabled = true; });
  const label = paymentMethod === 'PIX' ? 'Pix' : 'cartão';
  notice.textContent = `Criando checkout seguro para pagamento com ${label}…`; notice.className = 'payment-notice';
  try {
    const result = await api('/api/payments/infinitepay/checkout', { method: 'POST', body: JSON.stringify({ plan: selectedPlan, periods: planPeriods[selectedPlan], paymentMethod }) });
    location.assign(result.checkoutUrl);
  } catch (error) {
    notice.textContent = error.message.includes('login') ? 'Faça login ou crie uma conta antes de assinar.' : error.message;
    notice.className = 'payment-notice error'; checkoutButtons.forEach((item) => { item.disabled = false; });
  }
}
document.querySelectorAll('[data-payment-method]').forEach((button) => button.addEventListener('click', () => startInfinitePayCheckout(button.dataset.paymentMethod, button)));

async function loadPaymentResult() {
  const title = document.querySelector('#payment-result-title');
  if (!title) return;
  const feedback = document.querySelector('#payment-result-feedback');
  const message = document.querySelector('#payment-result-message');
  const action = document.querySelector('#payment-result-action');
  const params = new URLSearchParams(location.search);
  const orderNsu = params.get('order_nsu');
  if (!orderNsu) { title.textContent = 'Pagamento não identificado'; message.textContent = 'Volte aos planos e inicie um novo checkout seguro.'; return; }
  try {
    if (params.get('transaction_nsu') && (params.get('slug') || params.get('invoice_slug'))) {
      await api('/api/payments/infinitepay/verify-return', { method: 'POST', body: JSON.stringify({ order_nsu: orderNsu, transaction_nsu: params.get('transaction_nsu'), slug: params.get('slug') || params.get('invoice_slug'), receipt_url: params.get('receipt_url') || '' }) });
    }
    const { order } = await api(`/api/payments/infinitepay/status?order_nsu=${encodeURIComponent(orderNsu)}`);
    if (order.status === 'PAID') { title.textContent = 'Pagamento confirmado!'; message.textContent = `Seu Plano ${order.plan_code === 'BETA' ? 'Beta' : 'Pro'} foi liberado por ${accessText(Number(order.access_days) || 15)}.`; feedback.textContent = 'Seu acesso já está disponível.'; feedback.className = 'form-feedback success'; action.hidden = false; return; }
    title.textContent = 'Aguardando confirmação'; message.textContent = 'A InfinitePay ainda está confirmando o pagamento. Atualize esta página em instantes; o acesso será liberado automaticamente após a confirmação.';
  } catch (error) { title.textContent = 'Não foi possível confirmar agora'; message.textContent = error.message; }
}
loadPaymentResult();

/* Prova final: lógica em prova-final.js (nova prova sorteada + prática). */
const waitForImages=(element)=>Promise.all([...element.querySelectorAll('img')].map((image)=>image.complete&&image.naturalWidth?Promise.resolve():new Promise((resolve)=>{image.addEventListener('load',resolve,{once:true});image.addEventListener('error',resolve,{once:true});setTimeout(resolve,12000)})));
const certificateImage=(source)=>new Promise((resolve)=>{const image=new Image();image.crossOrigin='anonymous';image.onload=()=>resolve(image);image.onerror=()=>resolve(null);image.src=source});
const certificateText=(target,fallback='—')=>document.querySelector(target)?.textContent?.trim()||fallback;
async function createCertificateCanvas(certificate){const canvas=document.createElement('canvas'),width=1600,height=900,ctx=canvas.getContext('2d'),publicView=certificate.id==='public-certificate-document';canvas.width=width;canvas.height=height;const gradient=ctx.createLinearGradient(0,0,width,height);gradient.addColorStop(0,'#06142a');gradient.addColorStop(.48,'#0c3570');gradient.addColorStop(1,'#161041');ctx.fillStyle=gradient;ctx.fillRect(0,0,width,height);ctx.save();ctx.globalAlpha=.17;ctx.strokeStyle='#50c8ff';ctx.lineWidth=1;for(let x=-height;x<width;x+=62){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x+height,height);ctx.stroke()}ctx.restore();ctx.strokeStyle='#6ee1ff';ctx.lineWidth=4;ctx.strokeRect(25,25,width-50,height-50);ctx.strokeStyle='#f2c756';ctx.lineWidth=2;ctx.strokeRect(40,40,width-80,height-80);const [logo,html,css,js,qr]=await Promise.all([certificateImage(certificate.querySelector('.certificate-logo')?.src),certificateImage(certificate.querySelector('.certificate-technologies article:nth-child(1) img')?.src),certificateImage(certificate.querySelector('.certificate-technologies article:nth-child(2) img')?.src),certificateImage(certificate.querySelector('.certificate-technologies article:nth-child(3) img')?.src),certificateImage(certificate.querySelector('.certificate-qr')?.src)]);const draw=(image,x,y,w,h)=>{if(image)ctx.drawImage(image,x,y,w,h)};draw(logo,82,72,100,100);ctx.fillStyle='#eaf8ff';ctx.font='800 31px Arial';ctx.fillText('JL CODE ACADEMY',202,110);ctx.fillStyle='#65cfff';ctx.font='700 15px Arial';ctx.fillText('EDUCAÇÃO · TECNOLOGIA · FUTURO',204,141);ctx.strokeStyle='#71d5ff';ctx.lineWidth=2;ctx.strokeRect(1322,70,190,70);ctx.fillStyle='#d9f7ff';ctx.font='800 16px Arial';ctx.textAlign='center';ctx.fillText('CERTIFICADO',1417,100);ctx.fillText('OFICIAL',1417,126);ctx.fillStyle='#68d7ff';ctx.font='800 20px Arial';ctx.fillText('CERTIFICADO DE CONCLUSÃO',800,190);const course=certificateText(publicView?'#public-certificate-course':'.certificate-title-new h2','PROGRAMAÇÃO WEB');ctx.font='900 76px Arial';ctx.fillStyle='#82d8ff';ctx.fillText(course.toUpperCase(),800,270);ctx.font='700 18px Arial';ctx.fillStyle='#d9efff';ctx.fillText(certificateText(publicView?'#public-certificate-level':'.certificate-title-new span','TRILHA PROFISSIONAL · NÍVEL JÚNIOR'),800,305);ctx.font='600 22px Arial';ctx.fillStyle='#eaf6ff';ctx.fillText('Certificamos que',800,372);const name=certificateText(publicView?'#public-certificate-name':'#certificate-name');ctx.font='bold 68px Georgia';ctx.fillStyle='#fff4c8';ctx.fillText(name,800,450);const nameWidth=ctx.measureText(name).width;const line=ctx.createLinearGradient(800-nameWidth*.58,0,800+nameWidth*.58,0);line.addColorStop(0,'transparent');line.addColorStop(.5,'#5fd6ff');line.addColorStop(1,'transparent');ctx.fillStyle=line;ctx.fillRect(800-nameWidth*.62,468,nameWidth*1.24,3);ctx.font='500 22px Arial';ctx.fillStyle='#e5f5ff';ctx.fillText('concluiu a trilha de desenvolvimento web com aproveitamento comprovado na avaliação final.',800,510);const icons=[html,css,js],labels=['HTML5','CSS3','JAVASCRIPT'];icons.forEach((image,index)=>{const x=610+index*150;draw(image,x,548,55,55);ctx.font='800 16px Arial';ctx.fillStyle='#effaff';ctx.fillText(labels[index],x+96,582)});ctx.fillStyle='#061a36cc';ctx.fillRect(90,650,1420,110);ctx.strokeStyle='#5bcaff';ctx.lineWidth=2;ctx.strokeRect(90,650,1420,110);const values=[['DATA DE CONCLUSÃO',certificateText(publicView?'#public-certificate-date':'#certificate-date')],['CARGA HORÁRIA',certificateText(publicView?'#public-certificate-hours':'#certificate-hours')],['DESEMPENHO',certificateText(publicView?'#public-certificate-score':'#certificate-score')],['CÓDIGO DO CERTIFICADO',certificateText(publicView?'#public-certificate-code':'#certificate-code')]];values.forEach(([label,value],index)=>{const x=120+index*(index===3?360:330);if(index){ctx.strokeStyle='#54caff';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x-25,670);ctx.lineTo(x-25,742);ctx.stroke()}ctx.textAlign='left';ctx.fillStyle='#83d8ff';ctx.font='800 14px Arial';ctx.fillText(label,x,688);ctx.fillStyle='#fff';ctx.font=index===3?'800 17px Arial':'700 19px Arial';ctx.fillText(value,x,722)});ctx.textAlign='center';ctx.strokeStyle='#8be4ff';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(110,790);ctx.lineTo(700,790);ctx.stroke();ctx.fillStyle='#fff';ctx.font='italic 34px Georgia';ctx.fillText('JL Code',400,822);ctx.font='700 15px Arial';ctx.fillStyle='#bde6ff';ctx.fillText('Equipe JL Code · Excelência em educação',400,848);if(qr){ctx.fillStyle='#fff';ctx.fillRect(1102,785,112,112);draw(qr,1108,791,100,100)}ctx.textAlign='left';ctx.fillStyle='#9ae4ff';ctx.font='800 16px Arial';ctx.fillText('VALIDAÇÃO DIGITAL',1235,820);ctx.fillStyle='#e0f4ff';ctx.font='500 15px Arial';ctx.fillText('Escaneie o QR Code para abrir a',1235,846);ctx.fillText('validação oficial.',1235,867);draw(logo,1440,790,78,78);return canvas}
function certificatePdfBlob(canvas){const base64=canvas.toDataURL('image/jpeg',.96).split(',')[1],binary=atob(base64),imageBytes=new Uint8Array(binary.length);for(let i=0;i<binary.length;i++)imageBytes[i]=binary.charCodeAt(i);const encoder=new TextEncoder(),parts=[],offsets=[0],add=(value)=>{const bytes=typeof value==='string'?encoder.encode(value):value;parts.push(bytes);return bytes.length};let length=add('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n');const object=(id,content)=>{offsets[id]=length;length+=add(`${id} 0 obj\n`);length+=add(content);length+=add('\nendobj\n')};object(1,'<< /Type /Catalog /Pages 2 0 R >>');object(2,'<< /Type /Pages /Kids [3 0 R] /Count 1 >>');object(3,`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${canvas.width} ${canvas.height}] /Resources << /ProcSet [/PDF /ImageC] /XObject << /Im0 5 0 R >> >> /Contents 4 0 R >>`);const content=`q\n${canvas.width} 0 0 ${canvas.height} 0 0 cm\n/Im0 Do\nQ`;object(4,`<< /Length ${encoder.encode(content).length} >>\nstream\n${content}\nendstream`);offsets[5]=length;length+=add('5 0 obj\n');length+=add(`<< /Type /XObject /Subtype /Image /Width ${canvas.width} /Height ${canvas.height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${imageBytes.length} >>\nstream\n`);length+=add(imageBytes);length+=add('\nendstream\nendobj\n');const xref=length;length+=add(`xref\n0 6\n0000000000 65535 f \n${offsets.slice(1).map((offset)=>`${String(offset).padStart(10,'0')} 00000 n \n`).join('')}trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);return new Blob(parts,{type:'application/pdf'})}
const saveCertificateBlob=(blob,fileName)=>{const url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download=fileName;link.style.display='none';document.body.append(link);link.click();setTimeout(()=>{URL.revokeObjectURL(url);link.remove()},60000)};
async function downloadCertificatePdf(selector,fileName,button,status){const certificate=document.querySelector(selector);if(!certificate)return;if(!window.html2canvas)throw Error('O gerador do certificado ainda está carregando. Aguarde alguns segundos e tente novamente.');const originalLabel=button.textContent;button.disabled=true;button.textContent='Gerando PDF colorido…';try{await waitForImages(certificate);const canvas=await window.html2canvas(certificate,{backgroundColor:'#071425',scale:2,useCORS:true,allowTaint:false,logging:false,imageTimeout:15000,scrollX:0,scrollY:0,windowWidth:1280,windowHeight:820,onclone:(documentClone)=>{const title=documentClone.querySelector(`${selector} .certificate-title-new h2`);if(title){title.style.background='none';title.style.backgroundImage='none';title.style.backgroundClip='border-box';title.style.webkitBackgroundClip='border-box';title.style.color='#82d8ff';title.style.webkitTextFillColor='#82d8ff';}}});saveCertificateBlob(certificatePdfBlob(canvas),fileName);if(status)status.textContent='PDF horizontal, colorido e válido baixado com sucesso.'}catch(error){throw Error(`Não foi possível gerar o PDF: ${error.message}`)}finally{button.disabled=false;button.textContent=originalLabel}}
async function loadCertificate(){const status=document.querySelector('#certificate-status');if(!status)return;try{const state=await api('/api/final-exam/status');const c=state.certificate;if(!c){status.textContent='Você ainda não possui um certificado emitido.';return}const fullName=String(state.user.name||'').trim().replace(/\s+/g,' ');const nameParts=fullName.split(' ').filter(Boolean);const displayName=nameParts.length>1?`${nameParts[0]} ${nameParts.at(-1)}`:fullName;const validation=`https://jlcode.pages.dev/validar-certificado.html?code=${encodeURIComponent(c.certificate_code)}`;document.querySelector('#certificate-name').textContent=displayName;document.querySelector('#certificate-date').textContent=new Date(c.completed_at).toLocaleDateString('pt-BR');document.querySelector('#certificate-hours').textContent=`${c.training_days} dias de estudo`;document.querySelector('#certificate-score').textContent=`Aprovado (${c.score_percent}%)`;document.querySelector('#certificate-code').textContent=c.certificate_code;const qr=document.querySelector('#certificate-qr');qr.crossOrigin='anonymous';qr.src=`https://api.qrserver.com/v1/create-qr-code/?size=240x240&data=${encodeURIComponent(validation)}`;document.querySelector('#certificate-qr-link').href=validation;document.querySelector('#validate-certificate').href=validation;document.querySelector('#certificate-document').hidden=false;document.querySelector('#certificate-actions').hidden=false;status.textContent='Certificado emitido e protegido pela sua conta.';document.querySelector('#print-certificate').textContent='Baixar certificado em PDF';document.querySelector('#print-certificate').addEventListener('click',async(event)=>{try{await downloadCertificatePdf('#certificate-document',`certificado-jl-code-${c.certificate_code}.pdf`,event.currentTarget,status)}catch(error){status.textContent=error.message}})}catch(e){status.textContent=e.message}}
loadCertificate();
async function loadAdminCertificates(){const form=document.querySelector('#admin-certificate-form');if(!form)return;const results=document.querySelector('#admin-certificate-results');async function search(){try{const q=document.querySelector('#admin-certificate-query').value;const {certificates}=await api(`/api/admin/certificates?q=${encodeURIComponent(q)}`);results.innerHTML=certificates.length?certificates.map(c=>`<article class="student-course"><span class="tag">${escapeHtml(c.certificate_code)}</span><h3>${escapeHtml(c.name)}</h3><p>${escapeHtml(c.email)}<br>${escapeHtml(c.course_name)} · ${escapeHtml(c.score_percent)}%<br>${new Date(c.completed_at).toLocaleDateString('pt-BR')}</p><a class="text-link" href="validar-certificado.html?code=${encodeURIComponent(c.certificate_code)}">Validar</a></article>`).join(''):'<p>Nenhum certificado encontrado.</p>'}catch(e){results.innerHTML=`<p class="form-feedback error">${escapeHtml(e.message)}</p>`}}form.addEventListener('submit',e=>{e.preventDefault();search()});search()}
loadAdminCertificates();
async function loadCertificateValidation(){const target=document.querySelector('#certificate-validation-content');if(!target)return;const code=new URLSearchParams(location.search).get('code');if(!code){target.textContent='Informe um código de certificado válido.';return}try{const {certificate:c}=await api(`/api/certificates/${encodeURIComponent(code)}`);document.querySelector('#certificate-validation-title').textContent='Certificado válido';target.innerHTML=`<strong>${escapeHtml(c.name)}</strong><br>${escapeHtml(c.course)} - ${escapeHtml(c.level)}<br>Conclusão: ${new Date(c.completedAt).toLocaleString('pt-BR')}<br>${escapeHtml(c.trainingDays)} dias de formação - ${escapeHtml(c.scorePercent)}%<br>Código: ${escapeHtml(c.code)}`;const actions=document.querySelector('#certificate-validation-actions'),download=document.querySelector('#download-validated-certificate');if(actions&&download){download.href=`certificado-publico.html?code=${encodeURIComponent(c.code)}`;actions.hidden=false}}catch(e){target.textContent=e.message}}
loadCertificateValidation();
async function loadPublicCertificate(){const status=document.querySelector('#public-certificate-status');if(!status)return;const code=new URLSearchParams(location.search).get('code');if(!code){status.textContent='Informe um código de certificado válido.';return}try{const {certificate:c}=await api(`/api/certificates/${encodeURIComponent(code)}`),fullName=String(c.name||'').trim().replace(/\s+/g,' '),parts=fullName.split(' ').filter(Boolean),displayName=parts.length>1?`${parts[0]} ${parts.at(-1)}`:fullName,validation=`${location.origin}/validar-certificado.html?code=${encodeURIComponent(c.code)}`;document.querySelector('#public-certificate-name').textContent=displayName;document.querySelector('#public-certificate-course').textContent=c.course;document.querySelector('#public-certificate-level').textContent=`TRILHA PROFISSIONAL · ${c.level}`;document.querySelector('#public-certificate-date').textContent=new Date(c.completedAt).toLocaleDateString('pt-BR');document.querySelector('#public-certificate-hours').textContent=`${c.trainingDays} dias de estudo`;document.querySelector('#public-certificate-score').textContent=`Aprovado (${c.scorePercent}%)`;document.querySelector('#public-certificate-code').textContent=c.code;const qr=document.querySelector('#public-certificate-qr');qr.crossOrigin='anonymous';qr.src=`https://api.qrserver.com/v1/create-qr-code/?size=240x240&data=${encodeURIComponent(validation)}`;document.querySelector('#public-certificate-qr-link').href=validation;document.querySelector('#back-to-validation').href=validation;document.querySelector('#public-certificate-document').hidden=false;document.querySelector('#public-certificate-actions').hidden=false;status.textContent='Certificado verificado. Use o botão abaixo para baixar o PDF oficial.';document.querySelector('#download-public-certificate').addEventListener('click',async(event)=>{try{await downloadCertificatePdf('#public-certificate-document',`certificado-jl-code-${c.code}.pdf`,event.currentTarget,status)}catch(error){status.textContent=error.message}})}catch(e){status.textContent=e.message}}
loadPublicCertificate();

async function loadStudent() { const greeting = document.querySelector('#student-greeting'); if (!greeting) return; try { const { user, accesses } = await api('/api/student'); greeting.textContent = `Olá, ${user.name.split(' ')[0]}!`; document.querySelector('#student-plan').textContent = user.plan === 'FREE' ? 'Sem plano' : `Plano ${user.plan === 'BETA' ? 'Beta' : 'Pro'}`; document.querySelector('#student-status').textContent = user.paymentStatus === 'CONFIRMED' ? 'Acesso liberado' : 'Aguardando pagamento'; const active = new Set(accesses.filter((a) => a.status === 'ACTIVE').map((a) => a.technology)); const container = document.querySelector('#student-courses'); container.innerHTML = ['HTML', 'CSS', 'JAVASCRIPT'].map((technology) => { const unlocked = active.has(technology); return `<article class="student-course ${unlocked ? '' : 'locked'}"><div class="course-icon">${unlocked ? '✓' : '🔒'}</div><h3>${technology === 'JAVASCRIPT' ? 'JavaScript' : technology}</h3><p>${unlocked ? 'Aulas, apostilas, exercícios e projetos disponíveis.' : technology === 'HTML' ? 'Assine um plano para liberar este curso.' : 'Disponível no Plano Pro.'}</p></article>`; }).join(''); const summaryBox=document.querySelector('#student-exercise-summary'); if(summaryBox){ try{ const data=await api('/api/exercises/summary'); summaryBox.textContent=data.proAccess&&data.summary?`⭐ ${data.summary.points} pontos · 🔥 ${data.summary.streak} dia(s) seguidos · ${data.summary.completed}/${data.summary.total} exercícios concluídos`:'Exercícios interativos com correção automática são exclusivos do Plano Pro.'; }catch{ summaryBox.textContent='Abra Exercícios para praticar com correção automática.'; } } } catch { location.href = 'login.html'; } }
function showStudentAccessTime(user) {
  const target = document.querySelector('#student-access-time');
  if (!target) return;
  if (user.plan === 'FREE' || user.paymentStatus !== 'CONFIRMED') {
    target.textContent = 'Sem acesso ativo';
    return;
  }
  if (!user.planEndsAt) {
    target.textContent = 'Acesso sem expiração';
    return;
  }
  const endsAt = new Date(user.planEndsAt);
  if (Number.isNaN(endsAt.getTime()) || endsAt.getTime() <= Date.now()) {
    target.textContent = 'Acesso encerrado';
    return;
  }
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const expiryDay = new Date(endsAt);
  expiryDay.setHours(0, 0, 0, 0);
  const days = Math.max(0, Math.round((expiryDay - today) / 86400000));
  target.textContent = days === 0 ? 'Expira hoje' : `${days} ${days === 1 ? 'dia restante' : 'dias restantes'}`;
}

async function loadStudentAccessTime() {
  const target = document.querySelector('#student-access-time');
  if (!target) return;
  try {
    const { user } = await api('/api/student');
    showStudentAccessTime(user);
  } catch {
    target.textContent = '—';
  }
}

loadStudent();
loadStudentAccessTime();
function addCertificationShortcut(){const resources=document.querySelector('.student-resources>div');if(!resources||document.querySelector('#certification-resource'))return;const card=document.createElement('article');card.id='certification-resource';card.innerHTML='★<h3><a href="prova-final.html">Prova e certificado</a></h3><p>Conquiste sua certificação ao concluir a trilha Pro.</p>';resources.append(card);const nav=document.querySelector('.nav-links');if(nav){const link=document.createElement('a');link.href='prova-final.html';link.textContent='Prova final';nav.insertBefore(link,nav.querySelector('#logout-link')||null)}}
addCertificationShortcut();

async function loadApostilas() {
  const list = document.querySelector('#apostilas-list');
  if (!list) return;
  try {
    const { apostilas } = await api('/api/apostilas');
    const tracks = [
      { code: 'HTML', name: 'HTML', plan: 'BETA', description: 'Estrutura, semântica, formulários e acessibilidade.' },
      { code: 'CSS', name: 'CSS', plan: 'PRO', description: 'Estilos, layout, responsividade e interfaces.' },
      { code: 'JAVASCRIPT', name: 'JavaScript', plan: 'PRO', description: 'Lógica, DOM, eventos, dados e projetos.' }
    ];
    list.innerHTML = tracks.map((track) => {
      const lessons = apostilas.filter((apostila) => String(apostila.course || '').trim().toUpperCase() === track.code);
      const unlocked = lessons.some((apostila) => apostila.allowed);
      const lessonCards = lessons.map((apostila, index) => `<article class="student-course ${apostila.allowed ? '' : 'locked'}"><span class="tag">AULA ${String(index + 1).padStart(2, '0')} · ${escapeHtml(apostila.required_plan)}</span><h3>${escapeHtml(apostila.title)}</h3><p>${escapeHtml(apostila.description)}</p><p>Progresso: ${escapeHtml(apostila.progress_percent)}%</p>${apostila.allowed ? `<a class="button button-small" href="visualizar-apostila.html?slug=${encodeURIComponent(apostila.slug)}">${apostila.progress_percent ? 'Continuar estudando' : 'Abrir apostila'}</a>` : '<p>Disponível no Plano Pro.</p>'}</article>`).join('');
      return `<details class="apostila-track ${unlocked ? '' : 'locked'}"><summary><span class="tag">${track.name.toUpperCase()} · ${track.plan}</span><h2>${track.name}</h2><p>${track.description}</p><strong>${lessons.length} apostilas</strong><span class="button button-small">${unlocked ? 'Ver apostilas' : 'Plano Pro'}</span></summary><div class="apostila-track-content">${unlocked ? `<p class="apostila-track-note">Escolha uma das ${lessons.length} apostilas de ${track.name} para estudar.</p><div class="student-courses">${lessonCards}</div>` : '<p class="form-feedback error">Este conteúdo é exclusivo do Plano Pro.</p>'}</div></details>`;
    }).join('');
  } catch {
    location.href = 'login.html';
  }
}
loadApostilas();

const escapeCode = (value) => String(value).replace(/[&<>]/g, (char) => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;' }[char]));

/* ===== Exercícios profissionais: trilha, correção automática e progresso =====
   Decisão de produto: status é apenas visual (concluído / atual / disponível).
   Nenhum exercício é travado por ordem: o aluno pode pular e revisar o tema
   que quiser; a trilha apenas sugere o próximo passo. */
const EXERCISE_TECH_LABEL = { HTML: 'HTML', CSS: 'CSS', JAVASCRIPT: 'JavaScript' };
const EXERCISE_TYPE_LABEL = { code: 'Código com correção automática', quiz: 'Múltipla escolha', fill: 'Completar lacunas', order: 'Ordenar código' };
const EXERCISE_LEVELS = ['Básico', 'Intermediário', 'Avançado', 'Profissional', 'Preparação para prova'];

function exerciseHarnessSource(exerciseId, tests) {
  const payload = JSON.stringify({ exerciseId, tests }).replace(/</g, '\\u003c');
  return `<script>
(function () {
  var payload = ${payload};
  function norm(v) { return String(v == null ? '' : v).replace(/\\s+/g, ' ').trim(); }
  function deepEq(a, b) {
    if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) < 1e-9;
    if (Array.isArray(a) && Array.isArray(b)) return a.length === b.length && a.every(function (v, i) { return deepEq(v, b[i]); });
    if (a && b && typeof a === 'object' && typeof b === 'object') {
      var ka = Object.keys(a), kb = Object.keys(b);
      return ka.length === kb.length && ka.every(function (k) { return deepEq(a[k], b[k]); });
    }
    return a === b;
  }
  async function runCheck(check) {
    var els, el;
    switch (check.kind) {
      case 'exists': return !!document.querySelector(check.selector);
      case 'count':
        els = document.querySelectorAll(check.selector);
        if (check.equals != null) return els.length === check.equals;
        if (check.min != null && els.length < check.min) return false;
        if (check.max != null && els.length > check.max) return false;
        return true;
      case 'text':
        el = document.querySelector(check.selector);
        if (!el) return false;
        return check.equals != null ? norm(el.textContent) === norm(check.equals) : norm(el.textContent).includes(norm(check.includes));
      case 'attr':
        el = document.querySelector(check.selector);
        if (!el) return false;
        if (check.exists) return el.hasAttribute(check.name);
        var v = el.getAttribute(check.name);
        if (v == null) return false;
        return check.equals != null ? v === check.equals : v.includes(check.includes);
      case 'style':
        el = document.querySelector(check.selector);
        if (!el) return false;
        var sv = getComputedStyle(el)[check.property] || '';
        return check.equals != null ? sv === check.equals : sv.includes(check.includes);
      case 'class':
        el = document.querySelector(check.selector);
        return !!el && el.classList.contains(check.name);
      case 'value':
        el = document.querySelector(check.selector);
        return !!el && String(el.value) === String(check.equals);
      case 'code':
        var src = window.__jlStudentCode || '';
        return check.matches ? new RegExp(check.matches, check.flags || '').test(src) : src.includes(check.includes);
      case 'notCode':
        return !(window.__jlStudentCode || '').includes(check.includes);
      case 'fn':
        var fn = window[check.name];
        if (typeof fn !== 'function') return false;
        return deepEq(fn.apply(null, check.args || []), check.expected);
      case 'expr':
        return deepEq(eval(check.expression), check.expected);
      case 'clickText':
        var btn = document.querySelector(check.click);
        if (!btn) return false;
        btn.click();
        await new Promise(function (resolve) { setTimeout(resolve, 300); });
        el = document.querySelector(check.selector);
        return !!el && norm(el.textContent).includes(norm(check.includes));
      case 'storage':
        try {
          var stored = localStorage.getItem(check.key);
          return stored != null && (check.includes == null || stored.includes(check.includes));
        } catch (e) { return false; }
      default: return false;
    }
  }
  async function finish() {
    var results = [];
    for (var i = 0; i < payload.tests.length; i++) {
      try { results.push(!!(await runCheck(payload.tests[i].check))); } catch (e) { results.push(false); }
    }
    parent.postMessage({ source: 'jl-exercise-result', exerciseId: payload.exerciseId, results: results }, '*');
  }
  if (document.readyState === 'complete') setTimeout(finish, 350);
  else window.addEventListener('load', function () { setTimeout(finish, 350); });
})();
<\/script>`;
}

async function loadExercises() {
  const list = document.querySelector('#exercises-list');
  if (!list) return;
  const dashboard = document.querySelector('#exercises-dashboard');
  const workspace = document.querySelector('#exercises-workspace');
  let exercises = [];
  let progress = {};
  let summary = { points: 0, streak: 0, completed: 0, total: 0 };
  let filter = { technology: 'all', level: 'all', type: 'all', status: 'all', search: '' };
  let currentId = null;
  let session = { hintsUsed: 0, failedAttempts: 0 };

  const progressOf = (id) => progress[id] || { attempts: 0, hintsUsed: 0, completed: false, points: 0 };
  const techLabel = (t) => EXERCISE_TECH_LABEL[t] || t;

  function renderDashboard() {
    const byTech = ['HTML', 'CSS', 'JAVASCRIPT'].map((tech) => {
      const items = exercises.filter((e) => e.technology === tech);
      const done = items.filter((e) => progressOf(e.id).completed).length;
      const pct = items.length ? Math.round((done / items.length) * 100) : 0;
      const current = items.find((e) => !progressOf(e.id).completed);
      return `<article class="exercise-stat"><span class="tag">${techLabel(tech)} · PRO</span><h3>${done} de ${items.length} concluídos</h3><div class="exercise-bar"><i style="width:${pct}%"></i></div><p>${current ? `Próximo: ${escapeHtml(current.title)} (${escapeHtml(current.level)})` : 'Trilha concluída. Parabéns!'}</p></article>`;
    }).join('');
    dashboard.innerHTML = `<div class="exercise-dashboard">${byTech}<article class="exercise-stat"><span class="tag">SEU PROGRESSO</span><h3>⭐ ${summary.points} pontos · 🔥 ${summary.streak} ${summary.streak === 1 ? 'dia' : 'dias'} seguidos</h3><p>${summary.completed} de ${summary.total} exercícios concluídos. Pratique um pouco todo dia para manter a sequência.</p></article></div>`;
  }

  function stateOf(exercise) {
    if (progressOf(exercise.id).completed) return 'done';
    const firstOpen = exercises.find((e) => e.technology === exercise.technology && !progressOf(e.id).completed);
    return firstOpen && firstOpen.id === exercise.id ? 'now' : 'todo';
  }

  function renderList() {
    const chips = (group, values) => values.map(([value, label]) => `<button type="button" class="exercise-chip ${filter[group] === value ? 'on' : ''}" data-filter-group="${group}" data-filter-value="${escapeHtml(value)}">${escapeHtml(label)}</button>`).join('');
    const visible = exercises.filter((e) => {
      if (filter.technology !== 'all' && e.technology !== filter.technology) return false;
      if (filter.level !== 'all' && e.level !== filter.level) return false;
      if (filter.type !== 'all' && e.type !== filter.type) return false;
      if (filter.status === 'done' && !progressOf(e.id).completed) return false;
      if (filter.status === 'open' && progressOf(e.id).completed) return false;
      if (filter.search && !`${e.title} ${e.description} ${e.goal}`.toLowerCase().includes(filter.search)) return false;
      return true;
    });
    let html = `<div class="exercise-filters">${chips('technology', [['all', 'Todas'], ['HTML', 'HTML'], ['CSS', 'CSS'], ['JAVASCRIPT', 'JavaScript']])}${chips('level', [['all', 'Todos os níveis'], ...EXERCISE_LEVELS.map((l) => [l, l])])}${chips('type', [['all', 'Todos os formatos'], ...Object.entries(EXERCISE_TYPE_LABEL)])}${chips('status', [['all', 'Todos'], ['open', 'A fazer'], ['done', 'Concluídos']])}<input class="exercise-search" id="exercise-search" type="search" placeholder="Buscar exercício…" value="${escapeHtml(filter.search)}"></div>`;
    if (!visible.length) html += '<p class="exercise-status">Nenhum exercício com esses filtros. Limpe a busca ou escolha outra combinação.</p>';
    for (const tech of ['HTML', 'CSS', 'JAVASCRIPT']) {
      const techItems = visible.filter((e) => e.technology === tech);
      if (!techItems.length) continue;
      html += `<h2 class="exercise-group-title">${techLabel(tech)}</h2><p class="exercise-group-sub">${techItems.filter((e) => progressOf(e.id).completed).length} de ${techItems.length} concluídos nesta visão</p>`;
      for (const level of EXERCISE_LEVELS) {
        const items = techItems.filter((e) => e.level === level);
        if (!items.length) continue;
        html += `<h3>${escapeHtml(level)}</h3>` + items.map((e) => {
          const state = stateOf(e);
          const icon = state === 'done' ? '✓' : state === 'now' ? '▶' : '•';
          return `<button type="button" class="exercise-trail-item ${currentId === e.id ? 'active' : ''}" data-open-exercise="${escapeHtml(e.id)}"><span class="exercise-state ${state}">${icon}</span><span><strong>${escapeHtml(e.title)}</strong><small>${techLabel(e.technology)} · ${escapeHtml(e.level)} · ${escapeHtml(EXERCISE_TYPE_LABEL[e.type] || e.type)}${progressOf(e.id).attempts ? ` · ${progressOf(e.id).attempts} tentativa(s)` : ''}</small></span><span class="exercise-points">${e.points} pts</span></button>`;
        }).join('');
      }
    }
    list.innerHTML = html;
    list.querySelectorAll('[data-filter-group]').forEach((button) => button.addEventListener('click', () => {
      filter[button.dataset.filterGroup] = button.dataset.filterValue;
      renderList();
    }));
    const search = list.querySelector('#exercise-search');
    search.addEventListener('input', () => { filter.search = search.value.trim().toLowerCase(); const pos = search.selectionStart; renderList(); const next = list.querySelector('#exercise-search'); next.focus(); next.setSelectionRange(pos, pos); });
    list.querySelectorAll('[data-open-exercise]').forEach((button) => button.addEventListener('click', () => openExercise(button.dataset.openExercise, true)));
  }

  async function saveProgress(exercise, completed) {
    try {
      const data = await api('/api/exercises/progress', { method: 'POST', body: JSON.stringify({ exerciseId: exercise.id, completed, hintsUsed: session.hintsUsed }) });
      progress[exercise.id] = data.progress;
      summary = data.summary;
      renderDashboard();
      renderList();
      return data;
    } catch { return null; }
  }

  function solutionButtonHtml(exercise) {
    const p = progressOf(exercise.id);
    const unlocked = p.completed || p.attempts >= 3 || session.failedAttempts >= 3;
    return `<button type="button" class="button button-small" id="exercise-solution-btn" ${unlocked ? '' : 'disabled title="Conclua o exercício ou tente 3 vezes para liberar o gabarito"'}>Ver gabarito comentado</button>${unlocked ? '' : '<span class="exercise-status">Gabarito libera ao concluir ou após 3 tentativas.</span>'}`;
  }

  function wireSolution(exercise) {
    const button = workspace.querySelector('#exercise-solution-btn');
    if (!button || button.disabled) return;
    button.addEventListener('click', async () => {
      try {
        const data = await api(`/api/exercises/${encodeURIComponent(exercise.id)}/solution`);
        const box = workspace.querySelector('#exercise-solution');
        box.innerHTML = `<div class="exercise-solution">${data.solution ? `<pre>${escapeCode(data.solution)}</pre>` : ''}<p>${escapeHtml(data.solutionNote || data.explanation || '')}</p></div>`;
        box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      } catch (error) { workspace.querySelector('#exercise-feedback').innerHTML = `<div class="exercise-feedback no">${escapeHtml(error.message)}</div>`; }
    });
  }

  function feedbackHtml(ok, title, text) {
    return `<div class="exercise-feedback ${ok ? 'ok' : 'no'}"><strong>${escapeHtml(title)}</strong> ${escapeHtml(text)}</div>`;
  }

  function openExercise(id, scroll) {
    const exercise = exercises.find((e) => e.id === id);
    if (!exercise) return;
    currentId = id;
    session = { hintsUsed: 0, failedAttempts: 0 };
    const p = progressOf(id);
    const header = `<span class="tag">${techLabel(exercise.technology)} · ${escapeHtml(exercise.level)} · ${exercise.points} PTS</span><h2>${escapeHtml(exercise.title)}</h2><p>${escapeHtml(exercise.description)}</p><div class="exercise-meta"><span>${escapeHtml(EXERCISE_TYPE_LABEL[exercise.type] || exercise.type)}</span>${p.completed ? '<span>✓ Concluído</span>' : ''}${exercise.apostilaSlug ? `<a class="text-link" href="visualizar-apostila.html?slug=${encodeURIComponent(exercise.apostilaSlug)}">Revisar na apostila ${escapeHtml(exercise.apostilaSlug)}</a>` : ''}</div><div class="exercise-goal"><strong>Seu desafio</strong><span>${escapeHtml(exercise.goal)}</span></div>`;
    const hintsArea = `<div class="exercise-actions"><button type="button" class="button button-small" id="exercise-hint-btn">💡 Pedir dica (<span id="exercise-hint-count">0</span>/${exercise.hints.length})</button>${solutionButtonHtml(exercise)}</div><div id="exercise-hints"></div><div id="exercise-feedback"></div><div id="exercise-solution"></div>`;
    let body = '';
    if (exercise.type === 'code') {
      body = `<div class="exercise-split"><div><label class="exercise-editor-label" for="exercise-editor">Seu código</label><textarea class="exercise-editor" id="exercise-editor" spellcheck="false">${escapeCode(exercise.starterCode)}</textarea><div class="exercise-actions"><button type="button" class="button button-small" id="exercise-run">▶ Executar e testar</button><button type="button" class="button button-small" id="exercise-reset">Recomeçar</button><span class="exercise-status" id="exercise-run-status">Edite o código e execute para ver a correção.</span></div></div><div><span class="exercise-editor-label">Resultado</span><iframe title="Prévia do exercício" sandbox="allow-scripts" class="exercise-preview" id="exercise-preview"></iframe><span class="exercise-editor-label">Critérios de correção</span><ul class="exercise-checks" id="exercise-checks"><li>Execute o código para ver a correção automática, critério a critério.</li></ul></div></div>`;
    } else if (exercise.type === 'quiz') {
      body = `<div id="exercise-options">${exercise.options.map((option, index) => `<button type="button" class="exercise-option" data-option="${index}">${escapeHtml(option)}</button>`).join('')}</div>`;
    } else if (exercise.type === 'fill') {
      const parts = exercise.template.split(/\{\{(\d+)\}\}/);
      let rendered = '';
      for (let i = 0; i < parts.length; i += 1) {
        if (i % 2 === 0) rendered += escapeCode(parts[i]);
        else rendered += `<input class="exercise-blank" data-blank="${Number(parts[i]) - 1}" aria-label="Lacuna ${parts[i]}" autocomplete="off" spellcheck="false">`;
      }
      body = `<div class="exercise-fill-code">${rendered}</div><div class="exercise-actions"><button type="button" class="button button-small" id="exercise-check-fill">Conferir respostas</button></div>`;
    } else if (exercise.type === 'order') {
      body = `<div id="exercise-order-lines"></div><div class="exercise-actions"><button type="button" class="button button-small" id="exercise-check-order">Conferir ordem</button></div>`;
    }
    workspace.innerHTML = `<article class="exercise-card" id="exercise-workspace-card">${header}${body}${hintsArea}</article>`;
    renderList();
    if (scroll) workspace.scrollIntoView({ behavior: 'smooth', block: 'start' });

    workspace.querySelector('#exercise-hint-btn').addEventListener('click', () => {
      if (session.hintsUsed >= exercise.hints.length) return;
      const div = document.createElement('div');
      div.className = 'exercise-hint';
      div.textContent = `Dica ${session.hintsUsed + 1}: ${exercise.hints[session.hintsUsed]}`;
      workspace.querySelector('#exercise-hints').append(div);
      session.hintsUsed += 1;
      workspace.querySelector('#exercise-hint-count').textContent = session.hintsUsed;
    });
    wireSolution(exercise);

    const finishAttempt = async (ok, okTitle, okText, failTitle, failText) => {
      if (!ok) session.failedAttempts += 1;
      await saveProgress(exercise, ok);
      workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(ok, ok ? okTitle : failTitle, ok ? okText : failText);
      const actions = workspace.querySelector('#exercise-solution-btn');
      if (actions && (ok || progressOf(exercise.id).attempts >= 3 || session.failedAttempts >= 3)) {
        actions.disabled = false;
        actions.removeAttribute('title');
        wireSolution(exercise);
      }
    };

    if (exercise.type === 'code') {
      const editor = workspace.querySelector('#exercise-editor');
      const preview = workspace.querySelector('#exercise-preview');
      preview.srcdoc = exercise.starterCode;
      editor.addEventListener('keydown', (event) => {
        if (event.key !== 'Tab') return;
        event.preventDefault();
        const start = editor.selectionStart;
        editor.setRangeText('  ', start, editor.selectionEnd, 'end');
      });
      workspace.querySelector('#exercise-reset').addEventListener('click', () => { editor.value = exercise.starterCode; preview.srcdoc = exercise.starterCode; });
      workspace.querySelector('#exercise-run').addEventListener('click', () => {
        const code = editor.value;
        workspace.querySelector('#exercise-run-status').textContent = 'Executando e corrigindo…';
        const onMessage = async (event) => {
          if (event.source !== preview.contentWindow) return;
          if (!event.data || event.data.source !== 'jl-exercise-result' || event.data.exerciseId !== exercise.id) return;
          window.removeEventListener('message', onMessage);
          const results = event.data.results || [];
          const passed = results.filter(Boolean).length;
          workspace.querySelector('#exercise-checks').innerHTML = exercise.tests.map((test, index) => `<li class="${results[index] ? 'pass' : 'fail'}">${results[index] ? '✓' : '✗'} ${escapeHtml(test.label)}</li>`).join('');
          const ok = passed === exercise.tests.length;
          workspace.querySelector('#exercise-run-status').textContent = ok ? 'Todos os critérios passaram.' : `${passed} de ${exercise.tests.length} critérios passaram.`;
          await finishAttempt(ok, '🎉 Exercício concluído!', `Todos os critérios passaram. +${exercise.points} pontos salvos no seu progresso.`, `Quase lá: ${passed} de ${exercise.tests.length} critérios.`, 'Veja os itens com ✗ acima, ajuste o código e tente de novo — ou peça uma dica.');
        };
        window.addEventListener('message', onMessage);
        setTimeout(() => window.removeEventListener('message', onMessage), 8000);
        preview.srcdoc = `<script>window.__jlStudentCode = ${JSON.stringify(code).replace(/</g, '\\u003c')};<\/script>` + code + exerciseHarnessSource(exercise.id, exercise.tests);
      });
    } else if (exercise.type === 'quiz') {
      workspace.querySelectorAll('[data-option]').forEach((button) => button.addEventListener('click', async () => {
        try {
          const data = await api('/api/exercises/check', { method: 'POST', body: JSON.stringify({ exerciseId: exercise.id, answer: Number(button.dataset.option), hintsUsed: session.hintsUsed }) });
          progress[exercise.id] = data.progress; summary = data.summary; renderDashboard(); renderList();
          workspace.querySelectorAll('[data-option]').forEach((b) => b.classList.remove('right', 'wrong'));
          button.classList.add(data.correct ? 'right' : 'wrong');
          if (!data.correct) session.failedAttempts += 1;
          workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(data.correct, data.correct ? '✓ Correto!' : '✗ Não é essa.', data.explanation || (data.correct ? `+${exercise.points} pontos salvos.` : 'Pense de novo e tente outra alternativa, ou peça uma dica.'));
          const sol = workspace.querySelector('#exercise-solution-btn');
          if (sol && (data.correct || data.progress.attempts >= 3)) { sol.disabled = false; wireSolution(exercise); }
        } catch (error) { workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(false, 'Ops.', error.message); }
      }));
    } else if (exercise.type === 'fill') {
      workspace.querySelector('#exercise-check-fill').addEventListener('click', async () => {
        const answers = [...workspace.querySelectorAll('[data-blank]')].sort((a, b) => a.dataset.blank - b.dataset.blank).map((input) => input.value);
        try {
          const data = await api('/api/exercises/check', { method: 'POST', body: JSON.stringify({ exerciseId: exercise.id, answers, hintsUsed: session.hintsUsed }) });
          progress[exercise.id] = data.progress; summary = data.summary; renderDashboard(); renderList();
          if (!data.correct) session.failedAttempts += 1;
          workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(data.correct, data.correct ? '🎉 Exercício concluído!' : `Quase lá: ${data.correctCount} de ${data.total} lacunas.`, data.correct ? (data.explanation || `+${exercise.points} pontos salvos.`) : 'Revise as lacunas que faltam e tente de novo — ou peça uma dica.');
          const sol = workspace.querySelector('#exercise-solution-btn');
          if (sol && (data.correct || data.progress.attempts >= 3)) { sol.disabled = false; wireSolution(exercise); }
        } catch (error) { workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(false, 'Ops.', error.message); }
      });
    } else if (exercise.type === 'order') {
      let lines = [...exercise.lines];
      const renderLines = () => {
        workspace.querySelector('#exercise-order-lines').innerHTML = lines.map((line, index) => `<div class="exercise-line"><span>${escapeHtml(line)}</span><button type="button" data-move="${index},-1" aria-label="Mover para cima">↑</button><button type="button" data-move="${index},1" aria-label="Mover para baixo">↓</button></div>`).join('');
        workspace.querySelectorAll('[data-move]').forEach((button) => button.addEventListener('click', () => {
          const [index, delta] = button.dataset.move.split(',').map(Number);
          const target = index + delta;
          if (target < 0 || target >= lines.length) return;
          [lines[index], lines[target]] = [lines[target], lines[index]];
          renderLines();
        }));
      };
      renderLines();
      workspace.querySelector('#exercise-check-order').addEventListener('click', async () => {
        try {
          const data = await api('/api/exercises/check', { method: 'POST', body: JSON.stringify({ exerciseId: exercise.id, lines, hintsUsed: session.hintsUsed }) });
          progress[exercise.id] = data.progress; summary = data.summary; renderDashboard(); renderList();
          if (!data.correct) session.failedAttempts += 1;
          workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(data.correct, data.correct ? '✓ Ordem perfeita!' : '✗ Ainda não.', data.correct ? (data.explanation || `+${exercise.points} pontos salvos.`) : 'Pense no que precisa existir antes de ser usado e tente de novo.');
          const sol = workspace.querySelector('#exercise-solution-btn');
          if (sol && (data.correct || data.progress.attempts >= 3)) { sol.disabled = false; wireSolution(exercise); }
        } catch (error) { workspace.querySelector('#exercise-feedback').innerHTML = feedbackHtml(false, 'Ops.', error.message); }
      });
    }
  }

  try {
    const data = await api('/api/exercises');
    if (!data.proAccess) {
      dashboard.innerHTML = '';
      list.innerHTML = '<article class="exercise-card locked"><span class="tag">RECURSO PRO</span><h2>Exercícios interativos exclusivos do Plano Pro</h2><p>O Plano Beta inclui as apostilas de HTML para você praticar no seu próprio computador. Assine o Plano Pro para desbloquear a trilha completa de exercícios de HTML, CSS e JavaScript, com correção automática e progresso salvo.</p><a class="button button-small" href="planos.html">Conhecer Plano Pro</a></article>';
      return;
    }
    exercises = data.exercises || [];
    progress = data.progress || {};
    summary = data.summary || summary;
    renderDashboard();
    renderList();
    const firstOpen = exercises.find((e) => !progressOf(e.id).completed) || exercises[0];
    if (firstOpen) openExercise(firstOpen.id, false);
  } catch (error) {
    list.innerHTML = `<p class="form-feedback error">${escapeHtml(error.message)}</p>`;
  }
}
loadExercises();


/* ===== IA Gabriela: página profissional (visual aprovado) =====
   Mesmo fluxo de sempre: /api/auth/me, /api/ai/history e POST /api/ai/chat
   com { message }. As sugestões só preenchem/enviam a pergunta real. */
const chatForm = document.querySelector('#chat-form');
if (chatForm && document.querySelector('#ai-access-status')) {
  const chatBox = document.querySelector('#chat-messages');
  const chatField = document.querySelector('#chat-text');
  const sendButton = document.querySelector('#send-message');
  const accessStatus = document.querySelector('#ai-access-status');
  const planBadge = document.querySelector('#ai-plan-badge');
  const upgradeLink = document.querySelector('#ai-upgrade-link');
  const moodText = document.querySelector('#ai-mood-text');
  const suggestionsBox = document.querySelector('#ai-suggestions');
  const historyBox = document.querySelector('#ai-history');
  const techNote = document.querySelector('#ai-tech-note');
  const headSubtitle = document.querySelector('#ai-head-subtitle');
  const charCount = document.querySelector('#ai-char-count');
  const attachButton = document.querySelector('#ai-attach-code');
  const toast = document.querySelector('#ai-toast');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const TECH = {
    tudo: { label: 'Tudo', access: null },
    html: { label: 'HTML', access: 'HTML' },
    css: { label: 'CSS', access: 'CSS' },
    javascript: { label: 'JavaScript', access: 'JAVASCRIPT' },
  };
  const SUGGESTIONS = {
    tudoPro: [
      { text: 'Explique Flexbox com exemplo', tech: 'css' },
      { text: 'Corrija meu código', fill: true },
      { text: 'Monte um exercício pra mim' },
      { text: 'Resumo da apostila de hoje' },
    ],
    tudoBeta: [
      { text: 'Explique HTML semântico com exemplo', tech: 'html' },
      { text: 'Monte um formulário acessível', tech: 'html' },
      { text: 'Corrija meu código HTML', tech: 'html', fill: true },
      { text: 'Exercício de HTML pra mim', tech: 'html' },
    ],
    html: [
      { text: 'Explique HTML semântico com exemplo' },
      { text: 'Monte um formulário acessível' },
      { text: 'Corrija meu código HTML', fill: true },
      { text: 'Exercício de HTML pra mim' },
    ],
    css: [
      { text: 'Explique Flexbox com exemplo' },
      { text: 'Como centralizar uma div?' },
      { text: 'Monte um card bonito com CSS' },
      { text: 'Exercício de CSS pra mim' },
    ],
    javascript: [
      { text: 'Explique arrays com exemplo' },
      { text: 'Como funciona o addEventListener?' },
      { text: 'Corrija meu código JavaScript', fill: true },
      { text: 'Exercício de JavaScript pra mim' },
    ],
  };
  const MOODS = {
    idle: [
      'Vai, você consegue! Cada dúvida resolvida é um degrau pra virar programador júnior.',
      'Você está indo muito bem. Continua perguntando sem medo!',
      'Respira. Código se aprende um passo de cada vez — e você já deu vários.',
      'Acredita: falta pouco pra você olhar pra trás e ver o quanto evoluiu.',
    ],
    thinking: 'Boa pergunta! Deixa eu montar a explicação passo a passo pra você…',
    answered: 'Pronto! Testa o código, muda os valores e me conta o que aconteceu. Você consegue!',
    error: 'Ops, algo travou aqui do meu lado. Respira e tenta de novo — eu continuo com você.',
    locked: 'Essa tecnologia faz parte do Plano Pro. Quando liberar, eu te ensino ela todinha, passo a passo.',
    cleared: 'Conversa visual limpa, histórico salvo. Bora pra próxima dúvida?',
  };
  const AGENT_PHRASES = {
    orion: ['Foco no layout: um passo de cada vez.', 'Alinha, espaça, respira. Layout é ritmo.', 'Testou no celular? Responsivo é respeito pelo aluno.'],
    aurora: ['Errou? Ótimo: é assim que aprende.', 'Cada erro no console é uma pista, não um castigo.', 'Você já sabe mais do que ontem. Continua!'],
  };

  let allowedTechs = new Set();
  let hasAccess = false;
  let busy = false;
  let selectedTech = 'tudo';
  let userName = 'Você';
  let moodIndex = 0;
  let toastTimer = null;
  const historyEntries = [];

  const setMood = (text) => { if (moodText) moodText.textContent = text; };
  const nextMood = () => { setMood(MOODS.idle[moodIndex % MOODS.idle.length]); moodIndex += 1; };
  const showToast = (text) => {
    if (!toast) return;
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 3200);
  };
  const scrollChat = () => { chatBox.scrollTop = chatBox.scrollHeight; };
  const formatWhen = (value) => {
    const date = value ? new Date(value) : new Date();
    if (Number.isNaN(date.getTime())) return '';
    const time = date.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' });
    const today = new Date();
    const sameDay = date.getFullYear() === today.getFullYear() && date.getMonth() === today.getMonth() && date.getDate() === today.getDate();
    return sameDay ? time : `${date.toLocaleDateString('pt-BR')} · ${time}`;
  };
  const inferTech = (message) => {
    const prefix = String(message || '').match(/^Sobre (HTML|CSS|JavaScript):\s*/i);
    if (prefix) return prefix[1].toLowerCase() === 'javascript' ? 'javascript' : prefix[1].toLowerCase();
    const text = String(message || '').toLowerCase();
    if (/\b(css|flexbox|grid|seletor|responsiv|media query|box model)\b/.test(text)) return 'css';
    if (/\b(javascript|dom|array|função|funcao|variável|variavel|objeto|evento|fetch|addEventListener)\b/.test(text)) return 'javascript';
    return 'html';
  };
  const stripTechPrefix = (message) => String(message || '').replace(/^Sobre (HTML|CSS|JavaScript):\s*/i, '');

  /* ----- Formatação segura da resposta (escape antes de qualquer marcação) ----- */
  function highlightCode(code, lang) {
    const store = [];
    const keep = (html) => { store.push(html); return `\u0001${String(store.length - 1).split('').map((d) => 'abcdefghij'[Number(d)]).join('')}\u0002`; };
    let s = escapeHtml(String(code).replace(/[\u0001\u0002]/g, ''));
    s = s.replace(/(&lt;!--[\s\S]*?--&gt;|\/\/[^\n]*|\/\*[\s\S]*?\*\/)/g, (m) => keep(`<span class="ai-tok-com">${m}</span>`));
    s = s.replace(/(&quot;(?:(?!&quot;)[^\n])*?&quot;|'[^'\n]*'|`[^`\n]*`)/g, (m) => keep(`<span class="ai-tok-str">${m}</span>`));
    if (lang === 'html') {
      s = s.replace(/(&lt;\/?)([a-zA-Z][\w-]*)/g, (_, open, tag) => `${open}${keep(`<span class="ai-tok-tag">${tag}</span>`)}`);
      s = s.replace(/([\w-]+)(=)/g, '<span class="ai-tok-attr">$1</span>$2');
    } else if (lang === 'css') {
      s = s.replace(/^(\s*)([\w-]+)(\s*:)/gm, '$1<span class="ai-tok-prop">$2</span>$3');
      s = s.replace(/\b(\d+(?:\.\d+)?(?:px|rem|em|%|vh|vw|s|ms)?)\b/g, '<span class="ai-tok-num">$1</span>');
    } else if (lang === 'javascript') {
      s = s.replace(/\b(const|let|var|function|return|if|else|for|while|new|await|async|true|false|null|undefined|of|in)\b/g, '<span class="ai-tok-kw">$1</span>');
      s = s.replace(/\b(\d+(?:\.\d+)?)\b/g, '<span class="ai-tok-num">$1</span>');
    }
    return s.replace(/\u0001([a-j]+)\u0002/g, (_, key) => store[Number(key.split('').map((c) => 'abcdefghij'.indexOf(c)).join(''))] || '');
  }
  function normalizeLang(lang, code) {
    const value = String(lang || '').trim().toLowerCase();
    if (['html', 'htm', 'xml'].includes(value)) return 'html';
    if (value === 'css') return 'css';
    if (['js', 'javascript', 'jsx', 'ts', 'typescript'].includes(value)) return 'javascript';
    if (value) return value.replace(/[^a-z0-9+#-]/g, '') || 'código';
    if (/<\/?[a-z][\s\S]*>/i.test(code)) return 'html';
    if (/[.#]?[\w-]+\s*\{[^}]*:[^}]*\}/.test(code)) return 'css';
    if (/\b(const|let|var|function|document\.|console\.)\b/.test(code)) return 'javascript';
    return 'código';
  }
  function codeBlockHtml(lang, code) {
    const normalized = normalizeLang(lang, code);
    const runnable = normalized === 'html' || normalized === 'css';
    return `<div class="ai-codeblock"><div class="ai-cb-head"><span class="ai-cb-lang">${escapeHtml(normalized)}</span>`
      + `<span class="ai-cb-actions"><button type="button" class="ai-cb-btn ai-cb-copy">Copiar</button>`
      + (runnable ? '<button type="button" class="ai-cb-btn ai-cb-run">▶ Testar código</button>' : '')
      + `</span></div><pre><code data-lang="${escapeHtml(normalized)}">${highlightCode(code, normalized)}</code></pre>`
      + (runnable ? '<div class="ai-preview"><div class="ai-pv-label">PRÉVIA AO VIVO · SANDBOX</div><iframe sandbox="" title="Prévia do código"></iframe></div>' : '')
      + '</div>';
  }
  function inlineFormat(raw) {
    const store = [];
    const keep = (html) => { store.push(html); return `\u0001${String(store.length - 1).split('').map((d) => 'abcdefghij'[Number(d)]).join('')}\u0002`; };
    let s = escapeHtml(String(raw).replace(/[\u0001\u0002]/g, ''));
    s = s.replace(/`([^`\n]+)`/g, (_, code) => keep(`<code class="ai-inline">${code}</code>`));
    s = s.replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g, (_, text, url) => keep(`<a href="${url}" target="_blank" rel="noopener noreferrer">${text}</a>`));
    s = s.replace(/(https?:\/\/[^\s<]+)/g, (url) => {
      const clean = url.replace(/[.,;:!?]+$/, '');
      const tail = url.slice(clean.length);
      return keep(`<a href="${clean}" target="_blank" rel="noopener noreferrer">${clean}</a>`) + tail;
    });
    s = s.replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/(^|[^*])\*([^*\n]+)\*/g, '$1<em>$2</em>');
    return s.replace(/\u0001([a-j]+)\u0002/g, (_, key) => store[Number(key.split('').map((c) => 'abcdefghij'.indexOf(c)).join(''))] || '');
  }
  function formatTextBlock(text) {
    const lines = String(text).split('\n');
    const out = [];
    let paragraph = [];
    let list = null;
    const flushParagraph = () => {
      if (paragraph.length) out.push(`<p>${paragraph.map(inlineFormat).join('<br>')}</p>`);
      paragraph = [];
    };
    const flushList = () => {
      if (list) out.push(`<${list.type}>${list.items.map((item) => `<li>${inlineFormat(item)}</li>`).join('')}</${list.type}>`);
      list = null;
    };
    lines.forEach((line) => {
      const trimmed = line.trim();
      const heading = trimmed.match(/^(#{1,4})\s+(.+)$/);
      const unordered = trimmed.match(/^[-*•]\s+(.+)$/);
      const ordered = trimmed.match(/^\d+[.)]\s+(.+)$/);
      const quote = trimmed.match(/^>\s?(.*)$/);
      if (!trimmed) { flushParagraph(); flushList(); return; }
      if (heading) {
        flushParagraph(); flushList();
        const level = Math.min(5, heading[1].length + 2);
        out.push(`<h${level}>${inlineFormat(heading[2])}</h${level}>`);
        return;
      }
      if (/^(-{3,}|\*{3,})$/.test(trimmed)) { flushParagraph(); flushList(); out.push('<hr>'); return; }
      if (unordered || ordered) {
        flushParagraph();
        const type = unordered ? 'ul' : 'ol';
        if (!list || list.type !== type) { flushList(); list = { type, items: [] }; }
        list.items.push((unordered || ordered)[1]);
        return;
      }
      if (quote) { flushParagraph(); flushList(); out.push(`<blockquote>${inlineFormat(quote[1])}</blockquote>`); return; }
      flushList();
      paragraph.push(line);
    });
    flushParagraph(); flushList();
    return out.join('');
  }
  function formatAiMessage(content) {
    const text = String(content ?? '').replace(/\r\n?/g, '\n');
    const parts = [];
    const fence = /```([^\n`]*)\n?([\s\S]*?)(?:```|$)/g;
    let last = 0;
    let match;
    while ((match = fence.exec(text)) !== null) {
      if (match.index > last) parts.push(formatTextBlock(text.slice(last, match.index)));
      parts.push(codeBlockHtml(match[1], match[2].replace(/\n$/, '')));
      last = fence.lastIndex;
      if (!match[0].endsWith('```')) break;
    }
    if (last < text.length) parts.push(formatTextBlock(text.slice(last)));
    return parts.join('') || '<p></p>';
  }

  /* ----- Prévia segura (iframe sandbox, sem scripts) ----- */
  function sanitizePreviewHtml(code) {
    return String(code)
      .replace(/<\s*(script|iframe|object|embed|link|meta|base|title)\b[^>]*>[\s\S]*?<\s*\/\s*\1\s*>/gi, '')
      .replace(/<\s*(script|iframe|object|embed|link|meta|base)\b[^>]*\/?>/gi, '')
      .replace(/\son\w+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '')
      .replace(/\s(srcdoc|formaction)\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '')
      .replace(/(href|src|action)\s*=\s*(["'])\s*javascript:[\s\S]*?\2/gi, '$1="#"')
      .replace(/@import[^;]+;/gi, '');
  }
  function buildPreview(lang, code) {
    if (lang === 'css') {
      const safeCss = String(code).replace(/@import[^;]+;/gi, '').replace(/url\s*\([^)]*\)/gi, 'none').replace(/expression\s*\([^)]*\)/gi, 'none');
      const classes = [...new Set([...safeCss.matchAll(/\.([A-Za-z_-][\w-]*)/g)].map((m) => m[1]))].slice(0, 12);
      const demo = classes.length
        ? classes.map((name) => `<div class="${escapeHtml(name)}">.${escapeHtml(name)}</div>`).join('')
        : '<div class="card"><h3>Exemplo</h3><p>Texto de exemplo para ver o estilo.</p><button>Botão</button></div>';
      return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>body{font-family:Arial,sans-serif;margin:16px;color:#111}${safeCss}</style></head><body>${demo}</body></html>`;
    }
    const safe = sanitizePreviewHtml(code);
    if (/<\s*html[\s>]/i.test(safe)) return safe;
    return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>body{font-family:Arial,sans-serif;margin:16px;color:#111;line-height:1.5}img{max-width:100%}</style></head><body>${safe}</body></html>`;
  }

  /* ----- Mensagens ----- */
  function addChatMessage(content, role, options = {}) {
    const item = document.createElement('article');
    item.className = `ai-msg ${role === 'user' ? 'ai-msg-user' : 'ai-msg-assistant'}${options.error ? ' ai-msg-error' : ''}`;
    const avatar = document.createElement('div');
    avatar.className = 'ai-avatar';
    avatar.setAttribute('aria-hidden', 'true');
    if (role === 'user') avatar.textContent = (userName || 'V').trim().charAt(0).toUpperCase() || 'V';
    const body = document.createElement('div');
    body.className = 'ai-msg-body';
    const meta = document.createElement('div');
    meta.className = 'ai-msg-meta';
    const name = document.createElement('b');
    name.textContent = role === 'user' ? userName : 'Gabriela';
    meta.append(name);
    if (options.tech && TECH[options.tech]) {
      const tag = document.createElement('span');
      tag.className = 'ai-msg-tech';
      tag.textContent = TECH[options.tech].label;
      meta.append(tag);
    }
    const when = document.createElement('span');
    when.textContent = formatWhen(options.date);
    meta.append(when);
    const bubble = document.createElement('div');
    bubble.className = 'ai-bubble';
    if (role === 'user') bubble.textContent = content;
    else bubble.innerHTML = formatAiMessage(content);
    body.append(meta, bubble);
    item.append(avatar, body);
    chatBox.append(item);
    scrollChat();
    return item;
  }
  function addTyping() {
    const item = document.createElement('div');
    item.className = 'ai-typing';
    item.setAttribute('role', 'status');
    item.innerHTML = '<div class="ai-avatar" aria-hidden="true"></div><span>Gabriela está digitando</span><span class="ai-dots" aria-hidden="true"><i></i><i></i><i></i></span>';
    chatBox.append(item);
    scrollChat();
    return item;
  }

  /* ----- Histórico lateral (perguntas reais salvas) ----- */
  function renderHistory() {
    historyBox.innerHTML = '';
    if (!historyEntries.length) {
      historyBox.innerHTML = '<p class="ai-history-empty">Suas perguntas salvas aparecem aqui.</p>';
      return;
    }
    [...historyEntries].reverse().slice(0, 10).forEach((entry) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'ai-hist-item';
      button.dataset.tech = entry.tech;
      const dot = document.createElement('span');
      dot.className = 'ai-hist-dot';
      const copy = document.createElement('span');
      const title = document.createElement('span');
      title.className = 'ai-hist-title';
      title.textContent = entry.question.length > 72 ? `${entry.question.slice(0, 72)}…` : entry.question;
      const date = document.createElement('span');
      date.className = 'ai-hist-date';
      date.textContent = `${TECH[entry.tech]?.label || 'HTML'} · ${formatWhen(entry.date)}`;
      copy.append(title, date);
      button.append(dot, copy);
      button.addEventListener('click', () => {
        if (entry.element && entry.element.isConnected) {
          entry.element.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'center' });
          entry.element.classList.remove('ai-flash');
          void entry.element.offsetWidth;
          entry.element.classList.add('ai-flash');
        } else {
          chatField.value = entry.question;
          updateComposer();
          chatField.focus();
          showToast('Pergunta colocada no campo — é só enviar para perguntar de novo.');
        }
      });
      historyBox.append(button);
    });
  }

  /* ----- Tecnologia e sugestões ----- */
  const techAllowed = (tech) => tech === 'tudo' ? hasAccess : allowedTechs.has(TECH[tech].access);
  function updateTechButtons() {
    document.querySelectorAll('.ai-tech-btn').forEach((button) => {
      const tech = button.dataset.tech;
      const locked = !techAllowed(tech);
      button.classList.toggle('active', tech === selectedTech);
      button.classList.toggle('locked', locked);
      button.setAttribute('aria-pressed', String(tech === selectedTech));
      button.setAttribute('aria-disabled', String(locked));
      const label = tech === 'tudo' ? '✦ Tudo' : TECH[tech].label;
      button.innerHTML = `${escapeHtml(label)}${locked && tech !== 'tudo' ? ' <span class="ai-lock" aria-label="bloqueado no seu plano">🔒</span>' : ''}`;
    });
  }
  function renderSuggestions() {
    suggestionsBox.innerHTML = '';
    let list;
    if (selectedTech === 'tudo') list = allowedTechs.size > 1 ? SUGGESTIONS.tudoPro : SUGGESTIONS.tudoBeta;
    else list = SUGGESTIONS[selectedTech];
    list.forEach((suggestion) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'ai-sug';
      button.textContent = suggestion.text;
      button.disabled = busy || !hasAccess;
      button.addEventListener('click', () => {
        const tech = suggestion.tech || (selectedTech === 'tudo' ? inferTech(suggestion.text) : selectedTech);
        if (suggestion.fill) {
          const lang = tech === 'javascript' ? 'javascript' : tech;
          chatField.value = `${suggestion.text}:\n\n\`\`\`${lang}\n// cole seu código aqui\n\`\`\``;
          updateComposer();
          chatField.focus();
          const start = chatField.value.indexOf('// cole seu código aqui');
          if (start >= 0) chatField.setSelectionRange(start, start + '// cole seu código aqui'.length);
          return;
        }
        submitMessage(suggestion.text, tech);
      });
      suggestionsBox.append(button);
    });
  }
  function selectTech(tech) {
    if (!techAllowed(tech)) {
      setMood(MOODS.locked);
      techNote.innerHTML = `${escapeHtml(TECH[tech].label)} é liberado no Plano Pro. <a href="planos.html">Ver planos →</a>`;
      showToast(`${TECH[tech].label} faz parte do Plano Pro.`);
      return;
    }
    selectedTech = tech;
    updateTechButtons();
    renderSuggestions();
    headSubtitle.textContent = tech === 'tudo'
      ? 'Explique sua dúvida. Vou ensinar passo a passo, com código pra testar.'
      : `Foco em ${TECH[tech].label}: explique sua dúvida que eu ensino passo a passo, com código pra testar.`;
    techNote.textContent = tech === 'tudo'
      ? 'Sugestões das tecnologias liberadas no seu plano.'
      : `Suas próximas perguntas serão focadas em ${TECH[tech].label}.`;
  }
  document.querySelectorAll('.ai-tech-btn').forEach((button) => {
    button.addEventListener('click', () => selectTech(button.dataset.tech));
  });

  /* ----- Composer ----- */
  function updateComposer() {
    charCount.textContent = `${chatField.value.length} / 4000`;
    chatField.style.height = 'auto';
    chatField.style.height = `${Math.min(150, chatField.scrollHeight)}px`;
  }
  function updateControls() {
    sendButton.disabled = busy || !hasAccess;
    chatField.disabled = !hasAccess;
    attachButton.disabled = !hasAccess;
    chatField.placeholder = hasAccess
      ? 'Digite uma pergunta sobre programação…'
      : 'Entre com um plano confirmado para conversar com a Gabriela…';
    renderSuggestions();
    updateTechButtons();
  }
  chatField.addEventListener('input', updateComposer);
  chatField.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      chatForm.requestSubmit();
    }
  });
  attachButton.addEventListener('click', () => {
    const lang = selectedTech === 'tudo' ? '' : selectedTech;
    const snippet = `\n\n\`\`\`${lang}\n// cole seu código aqui\n\`\`\`\n`;
    const start = chatField.selectionStart ?? chatField.value.length;
    const end = chatField.selectionEnd ?? chatField.value.length;
    chatField.value = (chatField.value.slice(0, start) + snippet + chatField.value.slice(end)).slice(0, 4000);
    updateComposer();
    chatField.focus();
    const placeholder = chatField.value.indexOf('// cole seu código aqui', start);
    if (placeholder >= 0) chatField.setSelectionRange(placeholder, placeholder + '// cole seu código aqui'.length);
  });

  /* ----- Copiar / testar código nas respostas ----- */
  chatBox.addEventListener('click', async (event) => {
    const copyButton = event.target.closest('.ai-cb-copy');
    const runButton = event.target.closest('.ai-cb-run');
    const block = event.target.closest('.ai-codeblock');
    if (!block) return;
    const codeEl = block.querySelector('code');
    const code = codeEl ? codeEl.textContent : '';
    if (copyButton) {
      try {
        await navigator.clipboard.writeText(code);
      } catch {
        const helper = document.createElement('textarea');
        helper.value = code;
        document.body.append(helper);
        helper.select();
        document.execCommand('copy');
        helper.remove();
      }
      copyButton.textContent = 'Copiado ✓';
      showToast('Código copiado. Agora testa e mexe nos valores!');
      setTimeout(() => { copyButton.textContent = 'Copiar'; }, 2000);
    }
    if (runButton) {
      const preview = block.querySelector('.ai-preview');
      const frame = preview?.querySelector('iframe');
      if (!preview || !frame) return;
      const opening = !preview.classList.contains('open');
      if (opening) frame.srcdoc = buildPreview(codeEl?.dataset.lang || 'html', code);
      preview.classList.toggle('open', opening);
      runButton.textContent = opening ? 'Fechar prévia' : '▶ Testar código';
      if (opening) setMood('Isso! Testar na hora é o jeito mais rápido de aprender. Muda um valor e testa de novo.');
    }
  });

  /* ----- Envio (mesmo endpoint e payload de sempre) ----- */
  async function submitMessage(rawMessage, techOverride) {
    const message = String(rawMessage || '').trim();
    if (!message || busy || !hasAccess) return;
    const tech = techOverride || (selectedTech === 'tudo' ? inferTech(message) : selectedTech);
    const payloadMessage = selectedTech !== 'tudo' && !/^Sobre (HTML|CSS|JavaScript):/i.test(message)
      ? `Sobre ${TECH[selectedTech].label}: ${message}`
      : message;
    busy = true;
    updateControls();
    const userElement = addChatMessage(stripTechPrefix(message), 'user', { tech });
    chatField.value = '';
    updateComposer();
    const typing = addTyping();
    setMood(MOODS.thinking);
    try {
      const { answer } = await api('/api/ai/chat', { method: 'POST', body: JSON.stringify({ message: payloadMessage }) });
      typing.remove();
      addChatMessage(answer, 'assistant', { tech });
      historyEntries.push({ question: stripTechPrefix(message), tech, date: new Date().toISOString(), element: userElement });
      renderHistory();
      setMood(MOODS.answered);
    } catch (error) {
      typing.remove();
      addChatMessage(error.message, 'assistant', { tech, error: true });
      setMood(MOODS.error);
    } finally {
      busy = false;
      updateControls();
      chatField.focus();
    }
  }
  chatForm.addEventListener('submit', (event) => {
    event.preventDefault();
    submitMessage(chatField.value);
  });

  const clearVisualChat = () => {
    chatBox.innerHTML = '';
    addChatMessage('A conversa visual foi limpa. Seu histórico permanece salvo com segurança.', 'assistant');
    setMood(MOODS.cleared);
    if (hasAccess) chatField.focus();
  };
  document.querySelector('#clear-chat')?.addEventListener('click', clearVisualChat);
  document.querySelector('#ai-new-chat')?.addEventListener('click', clearVisualChat);

  const navToggle = document.querySelector('.ai-nav .nav-toggle');
  navToggle?.addEventListener('click', () => {
    const open = document.querySelector('.ai-nav .nav-links')?.classList.contains('open');
    navToggle.setAttribute('aria-expanded', String(Boolean(open)));
  });

  /* ----- Agentes de apoio ----- */
  if (!reducedMotion) {
    let phraseIndex = 0;
    setInterval(() => {
      phraseIndex += 1;
      const orion = document.querySelector('#ai-orion-phrase');
      const aurora = document.querySelector('#ai-aurora-phrase');
      if (orion) orion.textContent = AGENT_PHRASES.orion[phraseIndex % AGENT_PHRASES.orion.length];
      if (aurora) aurora.textContent = AGENT_PHRASES.aurora[phraseIndex % AGENT_PHRASES.aurora.length];
    }, 9000);
  }

  /* ----- Carregamento: acesso + histórico salvo ----- */
  async function loadChat() {
    updateControls();
    updateComposer();
    let user;
    try {
      ({ user } = await api('/api/auth/me'));
    } catch {
      accessStatus.textContent = 'Entre na sua conta para verificar seu acesso.';
      upgradeLink.href = 'login.html';
      upgradeLink.textContent = 'Entrar na minha conta →';
      upgradeLink.hidden = false;
      setMood('Entra na sua conta que eu já te reconheço e a gente começa a estudar.');
      updateControls();
      return;
    }
    userName = String(user.name || 'Você').trim().split(/\s+/)[0] || 'Você';
    if (user.plan && user.plan !== 'FREE') {
      planBadge.textContent = user.plan === 'BETA' ? 'BETA' : 'PRO';
      planBadge.hidden = false;
    }
    if (user.paymentStatus !== 'CONFIRMED') {
      accessStatus.textContent = 'Acesso bloqueado: confirme um pagamento para usar a IA.';
      upgradeLink.href = 'planos.html';
      upgradeLink.textContent = 'Conhecer os planos →';
      upgradeLink.hidden = false;
      setMood('Assim que seu plano confirmar, eu libero as aulas e a gente estuda junto.');
      updateControls();
      return;
    }
    hasAccess = true;
    allowedTechs = new Set(user.allowedTechnologies || []);
    accessStatus.textContent = `Acesso liberado: ${(user.allowedTechnologies || []).join(', ')}.`;
    if (user.plan === 'BETA') {
      upgradeLink.href = 'planos.html';
      upgradeLink.textContent = 'Liberar CSS e JavaScript no Plano Pro →';
      upgradeLink.hidden = false;
      techNote.textContent = 'No Plano Beta, a Gabriela te ensina HTML. CSS e JavaScript são do Plano Pro.';
    }
    updateControls();
    try {
      const { messages } = await api('/api/ai/history');
      chatBox.innerHTML = '';
      historyEntries.length = 0;
      (messages || []).forEach((item) => {
        const tech = inferTech(item.message);
        const question = stripTechPrefix(item.message);
        const userElement = addChatMessage(question, 'user', { tech, date: item.created_at });
        addChatMessage(item.response, 'assistant', { tech, date: item.created_at });
        historyEntries.push({ question, tech, date: item.created_at, element: userElement });
      });
      if (!messages?.length) {
        addChatMessage('Olá! Sou a Gabriela. Em que posso ajudar hoje?\n\nPode perguntar uma dúvida, colar um código para eu corrigir ou pedir um exercício sob medida. Clica numa sugestão aqui embaixo ou escreve do seu jeito — eu ensino passo a passo.', 'assistant');
      }
      renderHistory();
      nextMood();
      scrollChat();
    } catch (error) {
      chatBox.innerHTML = '';
      addChatMessage(`Não consegui carregar seu histórico agora (${error.message}). Você já pode perguntar normalmente.`, 'assistant', { error: true });
      renderHistory();
    }
    updateControls();
  }
  loadChat();
}
