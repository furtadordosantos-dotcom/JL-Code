/* Prova Final JL Code — visual cyberpunk aprovado + nova prova:
   40 questões sorteadas (banco de 150) + 3 desafios práticos, 90 minutos,
   rascunho salvo no servidor, mapa de questões e correção no servidor.
   Gabaritos nunca chegam ao navegador antes do envio. */
(function () {
  'use strict';
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var phrases = [
    'Vai, você consegue! Eu tô aqui com você até o certificado.',
    'Você vai passar nessa prova!',
    'Você vai ser um programador júnior de front-end. Acredita!',
    'Respira. Você estudou pra isso.',
    'Acredita! Falta pouco pra você se formar.'
  ];
  var orionPhrases = ['Respira. Você estudou pra isso.', 'Uma questão de cada vez. Você consegue!', 'Foco. Seu certificado está logo ali.'];
  var auroraPhrases = ['Acredita! Falta pouco pra você se formar.', 'Você já chegou até aqui. Vai!', 'Vai, você consegue! A gente acredita em você.'];
  var speech = document.querySelector('#gabriela-speech');
  var orionSpeech = document.querySelector('[data-agent-speech="orion"]');
  var auroraSpeech = document.querySelector('[data-agent-speech="aurora"]');
  var speechLockedUntil = 0;
  function say(text, lockMs) {
    if (speech) speech.textContent = text;
    speechLockedUntil = Date.now() + (lockMs || 0);
  }
  var phraseIndex = 0;
  if (!reduced) {
    setInterval(function () {
      if (document.hidden || Date.now() < speechLockedUntil) return;
      phraseIndex = (phraseIndex + 1) % phrases.length;
      if (speech) speech.textContent = phrases[phraseIndex];
      if (orionSpeech) orionSpeech.textContent = orionPhrases[phraseIndex % orionPhrases.length];
      if (auroraSpeech) auroraSpeech.textContent = auroraPhrases[phraseIndex % auroraPhrases.length];
    }, 5200);
  }

  var canvas = document.querySelector('#exam-particles');
  if (canvas && !reduced) {
    var ctx = canvas.getContext('2d');
    var stars = [];
    function resize() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      var count = Math.min(90, Math.floor(canvas.width / 16));
      stars = Array.from({ length: count }, function () {
        return { x: Math.random() * canvas.width, y: Math.random() * canvas.height, r: Math.random() * 1.8 + 0.4, s: Math.random() * 0.35 + 0.08, hue: [199, 262, 330][Math.floor(Math.random() * 3)] };
      });
    }
    resize();
    window.addEventListener('resize', resize);
    (function draw() {
      requestAnimationFrame(draw);
      if (document.hidden) return;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      stars.forEach(function (star) {
        star.y -= star.s;
        if (star.y < -4) { star.y = canvas.height + 4; star.x = Math.random() * canvas.width; }
        ctx.beginPath();
        ctx.arc(star.x, star.y, star.r, 0, Math.PI * 2);
        ctx.fillStyle = 'hsla(' + star.hue + ',95%,72%,.8)';
        ctx.fill();
      });
    })();
  }

  var stage = document.querySelector('#gabriela-stage');
  if (stage && !reduced && window.matchMedia('(pointer:fine)').matches) {
    document.addEventListener('pointermove', function (event) {
      var dx = (event.clientX / window.innerWidth - 0.5) * 10;
      var dy = (event.clientY / window.innerHeight - 0.5) * 8;
      stage.style.translate = dx.toFixed(1) + 'px ' + dy.toFixed(1) + 'px';
    });
  }

  var celebrated = false;
  function confetti() {
    if (celebrated || reduced) return;
    celebrated = true;
    document.body.classList.add('agents-celebrate');
    var c = document.querySelector('#exam-confetti');
    if (!c) return;
    var g = c.getContext('2d');
    c.width = window.innerWidth;
    c.height = window.innerHeight;
    var colors = ['#22d3ee', '#a78bfa', '#f472b6', '#f5c451', '#34d399'];
    var pieces = Array.from({ length: 160 }, function () {
      return { x: Math.random() * c.width, y: -20 - Math.random() * c.height * 0.4, w: 6 + Math.random() * 6, h: 8 + Math.random() * 8, vy: 2.4 + Math.random() * 3.2, vx: -1.4 + Math.random() * 2.8, rot: Math.random() * Math.PI, vr: -0.12 + Math.random() * 0.24, color: colors[Math.floor(Math.random() * colors.length)] };
    });
    var start = performance.now();
    (function frame(now) {
      g.clearRect(0, 0, c.width, c.height);
      pieces.forEach(function (p) {
        p.x += p.vx; p.y += p.vy; p.rot += p.vr;
        g.save(); g.translate(p.x, p.y); g.rotate(p.rot);
        g.fillStyle = p.color; g.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        g.restore();
      });
      if (now - start < 4200) requestAnimationFrame(frame);
      else g.clearRect(0, 0, c.width, c.height);
    })(start);
  }

  /* ================= Nova prova final ================= */
  var status = document.querySelector('#exam-status');
  if (!status) return;
  var panel = document.querySelector('#exam-panel');
  var form = document.querySelector('#exam-form');
  var title = document.querySelector('#exam-title');
  var progress = document.querySelector('#exam-progress');
  var hudFill = document.querySelector('#exam-hud-fill');
  var previousBtn = document.querySelector('#exam-previous');
  var nextBtn = document.querySelector('#exam-next');
  var mapEl = document.querySelector('#exam-map');
  var timerEl = document.querySelector('#exam-timer');
  var startWrap = document.querySelector('#exam-start');
  var reviewEl = document.querySelector('#exam-review');
  var eligibility = document.querySelector('#exam-eligibility');
  var TECH_LABEL = { html: 'HTML', css: 'CSS', javascript: 'JavaScript' };

  var session = null;
  var answers = {};   // index -> alternativa exibida
  var code = {};      // challengeId -> código
  var current = 0;    // 0..39 questões, 40..42 desafios
  var timerId = null;
  var draftTimer = null;
  var submitting = false;
  var milestones = {};

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function totalItems() { return session.questions.length + session.challenges.length; }
  function answeredCount() {
    var count = Object.keys(answers).length;
    session.challenges.forEach(function (c) {
      if ((code[c.id] || '').trim() && (code[c.id] || '').trim() !== (c.starter || '').trim()) count += 1;
    });
    return count;
  }
  function isAnswered(index) {
    if (index < session.questions.length) return answers[index] !== undefined;
    var c = session.challenges[index - session.questions.length];
    return !!((code[c.id] || '').trim() && (code[c.id] || '').trim() !== (c.starter || '').trim());
  }

  function saveDraft() {
    if (!session || submitting) return;
    clearTimeout(draftTimer);
    draftTimer = setTimeout(function () {
      api('/api/final-exam/draft', { method: 'POST', body: JSON.stringify({ sessionId: session.id, answers: answers, code: code }) })
        .catch(function () { /* rascunho tenta de novo na próxima alteração */ });
    }, 700);
  }

  function renderMap() {
    mapEl.replaceChildren();
    for (var i = 0; i < totalItems(); i++) {
      (function (index) {
        var isChallenge = index >= session.questions.length;
        var button = el('button', 'exam-map-item' + (isChallenge ? ' is-challenge' : '') + (isAnswered(index) ? ' is-done' : '') + (index === current ? ' is-current' : ''),
          isChallenge ? TECH_LABEL[session.challenges[index - session.questions.length].tech].slice(0, 2).toUpperCase() : String(index + 1));
        button.type = 'button';
        button.title = isChallenge ? 'Desafio prático de ' + TECH_LABEL[session.challenges[index - session.questions.length].tech] : 'Questão ' + (index + 1);
        button.setAttribute('aria-label', button.title + (isAnswered(index) ? ' (respondida)' : ' (faltando)'));
        button.addEventListener('click', function () { current = index; renderItem(); });
        mapEl.append(button);
      })(i);
    }
  }

  function syncProgress() {
    var done = answeredCount();
    progress.textContent = 'Item ' + (current + 1) + ' de ' + totalItems() + ' · ' + done + '/' + totalItems() + ' respondidos · rascunho salvo automaticamente';
    if (hudFill) hudFill.style.width = Math.round((done / totalItems()) * 100) + '%';
    var pct = Math.round((done / totalItems()) * 100);
    [25, 50, 75, 100].forEach(function (mark) {
      if (pct >= mark && !milestones[mark]) {
        milestones[mark] = true;
        say(mark === 100 ? 'Tudo respondido! Revisa com calma e envia. Você vai passar!' :
            mark === 75 ? 'Falta pouco! Você está quase lá. Acredita!' :
            mark === 50 ? 'Metade da prova! Continua assim, você consegue!' :
            'Bom ritmo! Uma questão de cada vez.', 8000);
      }
    });
  }

  function renderQuestion(question) {
    var fieldset = el('fieldset', 'exam-question');
    var legend = el('legend', '', (current + 1) + '. [' + TECH_LABEL[question.tech] + ' · ' + question.topic + '] ' + question.prompt);
    fieldset.append(legend);
    if (question.code) {
      var pre = el('pre', 'exam-code');
      pre.append(el('code', '', question.code));
      fieldset.append(pre);
    }
    question.options.forEach(function (option, index) {
      var label = el('label', answers[current] === index ? 'is-selected' : '');
      var input = document.createElement('input');
      input.type = 'radio';
      input.name = 'q' + current;
      input.value = String(index);
      input.checked = answers[current] === index;
      input.addEventListener('change', function () {
        answers[current] = index;
        saveDraft();
        renderMap();
        syncProgress();
        fieldset.querySelectorAll('label').forEach(function (item, i) {
          item.classList.toggle('is-selected', i === index);
        });
      });
      label.append(input, document.createTextNode(' ' + option));
      fieldset.append(label);
    });
    form.replaceChildren(fieldset);
  }

  function previewDocument(challenge, value) {
    if (challenge.tech === 'html') return '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;padding:16px;color:#0f172a}img{max-width:100%}</style></head><body>' + value + '</body></html>';
    if (challenge.tech === 'css') {
      var sample = '<main><section class="card grade botao"><h2>Curso de front-end</h2><p>HTML, CSS e JavaScript em 3 meses.</p><button class="botao" type="button">Começar agora</button></section><section class="grade"><article class="card"><h3>HTML</h3><p>Semântica e acessibilidade.</p></article><article class="card"><h3>CSS</h3><p>Layout responsivo.</p></article><article class="card"><h3>JavaScript</h3><p>Interatividade.</p></article></section></main>';
      return '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;padding:16px;color:#0f172a;background:#f1f5f9}' + value.replace(/<\/style/gi, '<\\/style') + '</style></head><body>' + sample + '</body></html>';
    }
    return null;
  }

  function renderChallenge(challenge) {
    var wrap = el('div', 'exam-challenge');
    wrap.append(el('span', 'tag', 'DESAFIO PRÁTICO · ' + TECH_LABEL[challenge.tech].toUpperCase()));
    wrap.append(el('h3', '', challenge.title));
    wrap.append(el('p', '', challenge.prompt));
    var criteria = el('ul', 'exam-criteria');
    challenge.criteria.forEach(function (label) { criteria.append(el('li', '', label)); });
    wrap.append(el('p', 'exam-criteria-title', 'Critérios de correção (automática, no servidor):'), criteria);
    var editor = document.createElement('textarea');
    editor.className = 'exam-editor';
    editor.value = code[challenge.id] !== undefined ? code[challenge.id] : challenge.starter;
    editor.spellcheck = false;
    editor.setAttribute('aria-label', 'Editor de código do desafio de ' + TECH_LABEL[challenge.tech]);
    editor.addEventListener('keydown', function (event) {
      if (event.key === 'Tab') {
        event.preventDefault();
        var startPos = editor.selectionStart;
        editor.setRangeText('  ', startPos, editor.selectionEnd, 'end');
        editor.dispatchEvent(new Event('input'));
      }
    });
    var preview = null;
    if (challenge.tech !== 'javascript') {
      preview = document.createElement('iframe');
      preview.className = 'exam-preview';
      preview.title = 'Prévia do desafio de ' + TECH_LABEL[challenge.tech];
      preview.setAttribute('sandbox', '');
      preview.srcdoc = previewDocument(challenge, editor.value);
    }
    editor.addEventListener('input', function () {
      code[challenge.id] = editor.value;
      saveDraft();
      renderMap();
      syncProgress();
      if (preview) preview.srcdoc = previewDocument(challenge, editor.value);
    });
    wrap.append(editor);
    if (preview) wrap.append(el('p', 'exam-criteria-title', 'Prévia ao vivo:'), preview);
    form.replaceChildren(wrap);
  }

  function renderItem() {
    if (current < session.questions.length) renderQuestion(session.questions[current]);
    else renderChallenge(session.challenges[current - session.questions.length]);
    previousBtn.hidden = current === 0;
    nextBtn.textContent = current === totalItems() - 1 ? 'Revisar e enviar' : 'Próximo item';
    renderMap();
    syncProgress();
  }

  function startTimer() {
    function tick() {
      var remaining = Math.max(0, new Date(session.expiresAt).getTime() - Date.now());
      var minutes = Math.floor(remaining / 60000);
      var seconds = Math.floor((remaining % 60000) / 1000);
      timerEl.textContent = '⏱ ' + String(minutes).padStart(2, '0') + ':' + String(seconds).padStart(2, '0');
      timerEl.classList.toggle('is-low', remaining <= 10 * 60000);
      if (remaining <= 10 * 60000 && remaining > 9 * 60000 + 59000) say('Faltam 10 minutos. Respira, revisa e envia. Você consegue!', 9000);
      if (remaining === 0) {
        clearInterval(timerId);
        status.textContent = 'O tempo acabou. Enviando sua prova automaticamente…';
        submitExam(true);
      }
    }
    tick();
    timerId = setInterval(tick, 1000);
  }

  function showReview() {
    var missing = [];
    for (var i = 0; i < totalItems(); i++) if (!isAnswered(i)) missing.push(i);
    reviewEl.replaceChildren();
    reviewEl.hidden = false;
    reviewEl.append(el('h2', '', 'Revisão antes de enviar'));
    reviewEl.append(el('p', '', 'Nota final: teoria vale 70% e prática vale 30%. Aprovação e certificado com 80% ou mais no total. Depois de enviar, a tentativa não pode ser alterada.'));
    if (missing.length) {
      reviewEl.append(el('p', 'exam-missing', 'Faltam ' + missing.length + ' item(ns): ' + missing.map(function (i) {
        return i < session.questions.length ? 'questão ' + (i + 1) : 'desafio de ' + TECH_LABEL[session.challenges[i - session.questions.length].tech];
      }).join(', ') + '. Itens em branco contam como erro.'));
    } else {
      reviewEl.append(el('p', '', 'Tudo respondido. Boa prova!'));
    }
    var actions = el('div', 'exam-navigation');
    var back = el('button', 'button button-ghost', 'Voltar e revisar');
    back.type = 'button';
    back.addEventListener('click', function () { reviewEl.hidden = true; panel.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    var send = el('button', 'button', 'Enviar prova agora');
    send.type = 'button';
    send.addEventListener('click', function () { submitExam(false); });
    actions.append(back, send);
    reviewEl.append(actions);
    reviewEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function renderResult(result) {
    clearInterval(timerId);
    panel.hidden = true;
    reviewEl.replaceChildren();
    reviewEl.hidden = false;
    var passed = result.status === 'PASSED';
    reviewEl.append(el('h2', '', passed ? 'Você passou! 🎓' : 'Resultado da prova'));
    reviewEl.append(el('p', 'exam-final-score', 'Nota final: ' + String(result.percentage).replace('.', ',') + '%'));
    reviewEl.append(el('p', '', 'Teoria (70% da nota): ' + result.theory.correct + ' de ' + result.theory.total + ' questões — ' + String(result.theory.percent).replace('.', ',') + '%.'));
    reviewEl.append(el('p', '', 'Prática (30% da nota): ' + result.practice.passedCriteria + ' de ' + result.practice.totalCriteria + ' critérios — ' + String(result.practice.percent).replace('.', ',') + '%.'));
    var techNames = { html: 'HTML', css: 'CSS', javascript: 'JavaScript' };
    Object.keys(result.theory.byTech || {}).forEach(function (tech) {
      var item = result.theory.byTech[tech];
      reviewEl.append(el('p', '', techNames[tech] + ': ' + item.correct + '/' + item.total + ' (' + item.percent + '%)'));
    });
    (result.practice.details || []).forEach(function (detail) {
      var box = el('article', 'exam-review-item');
      box.append(el('span', 'tag', 'PRÁTICA · ' + techNames[detail.tech].toUpperCase()));
      box.append(el('h3', '', detail.title));
      var list = el('ul', 'exam-criteria');
      detail.criteria.forEach(function (criterion) {
        list.append(el('li', criterion.passed ? 'is-passed' : 'is-failed', (criterion.passed ? '✓ ' : '✗ ') + criterion.label));
      });
      box.append(list);
      reviewEl.append(box);
    });
    if (passed) {
      status.textContent = 'Resultado final: ' + String(result.percentage).replace('.', ',') + '%. Você atingiu a nota necessária para o certificado.';
      say('VOCÊ PASSOU! Eu sabia! Agora emite seu certificado!', 14000);
      confetti();
      var flow = document.querySelector('#certificate-flow');
      flow.hidden = false;
      flow.scrollIntoView({ behavior: 'smooth', block: 'center' });
    } else {
      status.textContent = 'Resultado final: ' + String(result.percentage).replace('.', ',') + '%. São necessários 80%. Nova tentativa liberada em 24 horas.';
      say('Não desiste. Revisa os temas abaixo e tenta de novo. Você consegue!', 14000);
      reviewEl.append(el('h3', '', 'Temas para revisar antes da nova tentativa'));
      reviewEl.append(el('p', '', 'Por segurança, as respostas certas não são exibidas. Revise estes temas nas apostilas e nos exercícios:'));
      Object.keys(result.reviewTopics || {}).forEach(function (tech) {
        var topics = result.reviewTopics[tech];
        if (!topics.length) return;
        var box = el('article', 'exam-review-item');
        box.append(el('span', 'tag', techNames[tech].toUpperCase()));
        var list = el('ul', 'exam-criteria');
        topics.forEach(function (topic) { list.append(el('li', '', topic)); });
        box.append(list);
        reviewEl.append(box);
      });
      if (result.retryAt) reviewEl.append(el('p', '', 'Nova prova liberada em ' + new Date(result.retryAt).toLocaleString('pt-BR') + '.'));
    }
    reviewEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  async function submitExam(auto) {
    if (submitting || !session) return;
    submitting = true;
    clearTimeout(draftTimer);
    nextBtn.disabled = true;
    nextBtn.textContent = 'Corrigindo prova…';
    try {
      var result = await api('/api/final-exam/submit', {
        method: 'POST',
        body: JSON.stringify({ sessionId: session.id, answers: answers, code: code, auto: !!auto })
      });
      renderResult(result);
    } catch (error) {
      submitting = false;
      nextBtn.disabled = false;
      nextBtn.textContent = 'Revisar e enviar';
      status.textContent = error.message;
    }
  }

  previousBtn.addEventListener('click', function () { if (current > 0) { current -= 1; renderItem(); } });
  nextBtn.addEventListener('click', function () {
    if (current < totalItems() - 1) { current += 1; renderItem(); return; }
    showReview();
  });

  async function beginExam() {
    var data = await api('/api/final-exam/start', { method: 'POST', body: '{}' });
    session = data.session;
    answers = {};
    Object.keys(session.draft.answers || {}).forEach(function (key) { answers[key] = session.draft.answers[key]; });
    code = session.draft.code || {};
    current = 0;
    startWrap.hidden = true;
    panel.hidden = false;
    title.textContent = 'Prova Final — Programação Web Júnior';
    status.textContent = data.resumed
      ? 'Prova retomada do rascunho salvo. O relógio continua de onde parou.'
      : 'Prova iniciada: 40 questões sorteadas + 3 desafios práticos. Você tem 90 minutos.';
    say('Chegou a hora! Respira e vai questão por questão. Você vai passar!', 9000);
    renderItem();
    startTimer();
    panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  async function init() {
    try {
      var state = await api('/api/final-exam/status');
      if (state.certificate) {
        status.innerHTML = 'Certificado emitido: <a href="certificado.html">' + escapeHtml(state.certificate.certificate_code) + '</a> · <a href="validar-certificado.html?code=' + encodeURIComponent(state.certificate.certificate_code) + '">validar</a>';
        say('Você conseguiu! Certificado emitido. Programador júnior de front-end!', 12000);
        confetti();
        return;
      }
      if (!state.eligible) {
        status.textContent = 'Bloqueada. ' + state.daysActive + '/85 dias de acesso e ' + state.paidPeriods + '/6 períodos pagos (3 meses).';
        if (eligibility) {
          eligibility.hidden = false;
          var days = Math.min(85, state.daysActive);
          var periods = Math.min(6, state.paidPeriods);
          document.querySelector('#hud-days').style.width = Math.round((days / 85) * 100) + '%';
          document.querySelector('#hud-periods').style.width = Math.round((periods / 6) * 100) + '%';
          document.querySelector('#hud-days-label').textContent = days + ' de 85 dias';
          document.querySelector('#hud-periods-label').textContent = periods + ' de 6 períodos';
        }
        say('Sua jornada está em andamento. Cada dia te aproxima da prova. Acredita!', 9000);
        return;
      }
      if (!state.canAttempt && !state.activeSession) {
        var updateRetry = function () {
          var remaining = Math.max(0, new Date(state.retryAt).getTime() - Date.now());
          var hours = Math.floor(remaining / 3600000);
          var minutes = Math.floor((remaining % 3600000) / 60000);
          var seconds = Math.floor((remaining % 60000) / 1000);
          status.textContent = 'Você não atingiu 80% na última tentativa. Nova prova liberada em ' + hours + 'h ' + minutes + 'm ' + seconds + 's.';
        };
        updateRetry();
        setInterval(updateRetry, 1000);
        say('Não desiste. Revisa com calma e tenta de novo. Você consegue!', 12000);
        return;
      }
      status.textContent = 'Você cumpriu os requisitos. A prova tem 40 questões sorteadas de um banco de 150 (teoria, 70% da nota) + 3 desafios práticos de HTML, CSS e JavaScript (30% da nota), com 90 minutos e rascunho salvo automaticamente.';
      startWrap.hidden = false;
      var startButton = document.querySelector('#exam-start-button');
      startButton.textContent = state.activeSession ? 'Continuar minha prova' : 'Começar a prova final';
      startButton.addEventListener('click', async function () {
        startButton.disabled = true;
        startButton.textContent = 'Preparando suas questões…';
        try { await beginExam(); }
        catch (error) {
          status.textContent = error.message;
          startButton.disabled = false;
          startButton.textContent = 'Começar a prova final';
        }
      });
      if (state.user && state.user.isAdmin) {
        var testButton = el('button', 'button button-ghost', 'Finalizar prova de teste (100%)');
        testButton.type = 'button';
        testButton.addEventListener('click', async function () {
          try {
            testButton.disabled = true;
            testButton.textContent = 'Preparando certificado…';
            var result = await api('/api/final-exam/admin-pass', { method: 'POST', body: '{}' });
            renderResult(result);
          } catch (error) {
            status.textContent = error.message;
            testButton.disabled = false;
            testButton.textContent = 'Finalizar prova de teste (100%)';
          }
        });
        startWrap.append(testButton);
      }
    } catch (error) {
      status.textContent = error.message;
    }
  }

  var certificateForm = document.querySelector('#certificate-form');
  if (certificateForm) {
    certificateForm.addEventListener('submit', async function (event) {
      event.preventDefault();
      var fullName = document.querySelector('#certificate-full-name').value.trim();
      var button = certificateForm.querySelector('button');
      button.disabled = true;
      button.textContent = 'Emitindo certificado…';
      try {
        await api('/api/final-exam/certificate', { method: 'POST', body: JSON.stringify({ fullName: fullName }) });
        location.href = 'certificado.html';
      } catch (error) {
        status.textContent = error.message;
        button.disabled = false;
        button.textContent = 'Prosseguir e emitir certificado';
      }
    });
  }

  init();
})();
