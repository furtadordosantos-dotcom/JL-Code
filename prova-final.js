/* Prova Final — camada visual cyberpunk (protótipo v8 aprovado).
   Não altera regras, endpoints nem respostas: apenas observa os estados
   reais que script.js já produz e reage com falas, HUD e celebração. */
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

  /* Partículas leves, pausam com a aba oculta */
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

  /* Parallax suave no palco da Gabriela */
  var stage = document.querySelector('#gabriela-stage');
  if (stage && !reduced && window.matchMedia('(pointer:fine)').matches) {
    document.addEventListener('pointermove', function (event) {
      var dx = (event.clientX / window.innerWidth - 0.5) * 10;
      var dy = (event.clientY / window.innerHeight - 0.5) * 8;
      stage.style.translate = dx.toFixed(1) + 'px ' + dy.toFixed(1) + 'px';
    });
  }

  /* Confete leve na aprovação */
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

  /* HUD de progresso a partir do texto real de #exam-progress */
  var progress = document.querySelector('#exam-progress');
  var hudFill = document.querySelector('#exam-hud-fill');
  function syncHud() {
    if (!progress || !hudFill) return;
    var match = progress.textContent.match(/Questão\s+(\d+)\s+de\s+(\d+)/);
    if (match) hudFill.style.width = Math.round((Number(match[1]) / Number(match[2])) * 100) + '%';
  }
  if (progress) new MutationObserver(syncHud).observe(progress, { childList: true, characterData: true, subtree: true });

  /* Reações aos estados reais da prova (texto produzido por script.js) */
  var status = document.querySelector('#exam-status');
  var eligibility = document.querySelector('#exam-eligibility');
  function react() {
    if (!status) return;
    var text = status.textContent || '';
    status.classList.remove('status-passed', 'status-failed', 'status-locked');
    var locked = text.match(/(\d+)\/85 dias[^0-9]*(\d+)\/6 períodos/);
    if (locked && eligibility) {
      eligibility.hidden = false;
      var days = Math.min(85, Number(locked[1]));
      var periods = Math.min(6, Number(locked[2]));
      document.querySelector('#hud-days').style.width = Math.round((days / 85) * 100) + '%';
      document.querySelector('#hud-periods').style.width = Math.round((periods / 6) * 100) + '%';
      document.querySelector('#hud-days-label').textContent = days + ' de 85 dias';
      document.querySelector('#hud-periods-label').textContent = periods + ' de 6 períodos';
      status.classList.add('status-locked');
      say('Sua jornada está em andamento. Cada dia te aproxima da prova. Acredita!', 9000);
    } else if (/Certificado emitido/.test(text)) {
      status.classList.add('status-passed');
      say('Você conseguiu! Certificado emitido. Programador júnior de front-end!', 12000);
      confetti();
    } else if (/atingiu a nota necessária|100%/.test(text)) {
      status.classList.add('status-passed');
      say('VOCÊ PASSOU! Eu sabia! Agora emite seu certificado!', 12000);
      confetti();
    } else if (/São necessários 80%|não atingiu 80%/.test(text)) {
      status.classList.add('status-failed');
      say('Não desiste. Revisa com calma e tenta de novo. Você consegue!', 12000);
    } else if (/cumpriu os requisitos/.test(text)) {
      say('Chegou a hora! Respira e vai questão por questão. Você vai passar!', 9000);
    }
  }
  if (status) {
    new MutationObserver(react).observe(status, { childList: true, characterData: true, subtree: true });
    react();
  }
  var certificateFlow = document.querySelector('#certificate-flow');
  if (certificateFlow) {
    new MutationObserver(function () {
      if (!certificateFlow.hidden) { say('VOCÊ PASSOU! Eu sabia! Agora emite seu certificado!', 12000); confetti(); }
    }).observe(certificateFlow, { attributes: true, attributeFilter: ['hidden'] });
  }
})();
