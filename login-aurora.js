/* Login Aurora — camada visual aprovada. Não chama endpoints nem guarda senha; o fluxo real fica em script.js. */

(function(){
  if (!document.body.classList.contains("aurora-auth")) return;
  "use strict";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canvas = document.getElementById("aurora-fx");
  var ctx = canvas.getContext("2d");
  var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 1.6);
  var intensity = 1, intensityTarget = 1;      // foco/flood mexem aqui
  var pulses = [], sparks = [], snow = [], stars = [];
  var running = true, t0 = performance.now();

  function resize(){
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr,0,0,dpr,0,0);
    stars = [];
    var n = Math.min(190, Math.floor(W * H / 9000));
    for(var i=0;i<n;i++) stars.push({x:Math.random()*W, y:Math.random()*H*0.55, r:Math.random()*1.4+0.3, p:Math.random()*6.28, s:0.6+Math.random()*1.8});
    snow = [];
    var m = reduced ? 0 : Math.min(110, Math.floor(W/12));
    for(var j=0;j<m;j++) snow.push({x:Math.random()*W, y:Math.random()*H, r:Math.random()*2.1+0.6, vy:0.25+Math.random()*0.7, vx:-0.18+Math.random()*0.36, p:Math.random()*6.28});
  }
  window.addEventListener("resize", resize);
  resize();

  /* cortina de aurora: faixa ondulante com raios verticais, luz aditiva */
  function curtain(t, baseY, amp, hueShift, alpha, speed){
    var step = Math.max(7, W/170);
    for(var x=-30; x<W+30; x+=step){
      var u = x / W;
      var wave = Math.sin(u*5.2 + t*speed + hueShift)*amp
               + Math.sin(u*11.7 - t*speed*0.63 + hueShift*2)*amp*0.42
               + Math.sin(u*2.3 + t*speed*0.4)*amp*0.7;
      var topY = baseY + wave;
      var len = H*(0.20 + 0.13*Math.sin(u*7.4 + t*speed*0.8 + hueShift)) * (0.75 + intensity*0.35);
      var flick = 0.62 + 0.38*Math.sin(x*0.11 + t*2.6 + hueShift*3);
      var g = ctx.createLinearGradient(0, topY, 0, topY+len);
      g.addColorStop(0,   "rgba(178,107,255,"+(0.16*alpha*flick*intensity)+")");
      g.addColorStop(0.32,"rgba(57,230,255,"+(0.20*alpha*flick*intensity)+")");
      g.addColorStop(0.62,"rgba(61,255,158,"+(0.34*alpha*flick*intensity)+")");
      g.addColorStop(1,   "rgba(61,255,158,0)");
      ctx.fillStyle = g;
      ctx.fillRect(x, topY, step+1.5, len);
    }
  }

  function lakeShimmer(t){
    var y0 = H*0.66;
    for(var i=0;i<46;i++){
      var yy = y0 + (i/46)*(H-y0);
      var wob = Math.sin(t*1.7 + i*1.35)*14*(1+ (intensity-1)*0.8);
      var width = W*(0.16 + 0.5*Math.abs(Math.sin(i*2.7)));
      var x = W/2 - width/2 + wob + Math.sin(i*5.1)*W*0.14;
      var a = (0.028 + 0.05*Math.abs(Math.sin(t*2.2 + i))) * intensity;
      var grad = ctx.createLinearGradient(x,0,x+width,0);
      grad.addColorStop(0,"rgba(61,255,158,0)");
      grad.addColorStop(0.5,"rgba(90,255,190,"+a+")");
      grad.addColorStop(1,"rgba(178,107,255,0)");
      ctx.fillStyle = grad;
      ctx.fillRect(x, yy, width, 1.6);
    }
  }

  function frame(now){
    if(!running) return;
    var t = (now - t0)/1000;
    intensity += (intensityTarget - intensity)*0.045;
    ctx.clearRect(0,0,W,H);
    ctx.globalCompositeOperation = "lighter";

    /* estrelas cintilando sobre a foto */
    for(var i=0;i<stars.length;i++){
      var s = stars[i];
      var a = 0.25 + 0.65*Math.abs(Math.sin(t*s.s + s.p));
      ctx.fillStyle = "rgba(220,245,255,"+(a*0.8)+")";
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
    }

    /* cortinas vivas sincronizadas com a aurora da foto */
    curtain(t, H*0.015, H*0.045, 0.0, 0.85, 0.16);
    curtain(t, H*0.085, H*0.055, 2.1, 0.65, 0.12);
    curtain(t, H*0.16,  H*0.04,  4.0, 0.42, 0.2);

    lakeShimmer(t);

    /* pulsos de tecla subindo pelo céu */
    pulses = pulses.filter(function(p){ return p.y > -60; });
    pulses.forEach(function(p){
      p.y -= p.vy; p.x += Math.sin(t*6 + p.p)*0.7;
      var g = ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,26);
      g.addColorStop(0,"rgba(200,255,225,.95)");
      g.addColorStop(0.35,"rgba(61,255,158,.55)");
      g.addColorStop(1,"rgba(61,255,158,0)");
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(p.x,p.y,26,0,6.283); ctx.fill();
      ctx.fillStyle = "rgba(61,255,158,.28)";
      ctx.fillRect(p.x-1.2, p.y, 2.4, 54);
    });

    /* faíscas do flood */
    sparks = sparks.filter(function(p){ return p.life > 0; });
    sparks.forEach(function(p){
      p.life -= 0.012; p.x += p.vx; p.y += p.vy; p.vy += 0.012;
      ctx.fillStyle = "rgba(160,255,210,"+Math.max(0,p.life)+")";
      ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,6.283); ctx.fill();
    });

    /* neve leve */
    ctx.globalCompositeOperation = "source-over";
    snow.forEach(function(f){
      f.y += f.vy; f.x += f.vx + Math.sin(t + f.p)*0.22;
      if(f.y > H+6){ f.y = -6; f.x = Math.random()*W; }
      if(f.x > W+6) f.x = -6; if(f.x < -6) f.x = W+6;
      ctx.fillStyle = "rgba(235,248,255,.75)";
      ctx.beginPath(); ctx.arc(f.x,f.y,f.r,0,6.283); ctx.fill();
    });

    requestAnimationFrame(frame);
  }
  if(!reduced) requestAnimationFrame(frame);
  document.addEventListener("visibilitychange", function(){
    if(document.hidden){ running = false; }
    else if(!reduced && !running){ running = true; requestAnimationFrame(frame); }
  });

  /* parallax de profundidade */
  var photo = document.getElementById("aurora-photo");
  var card = document.getElementById("aurora-card");
  if(!reduced && window.matchMedia("(pointer:fine)").matches){
    window.addEventListener("pointermove", function(e){
      var dx = e.clientX/window.innerWidth - 0.5;
      var dy = e.clientY/window.innerHeight - 0.5;
      photo.style.transform = "scale(1.045) translate("+(-dx*16)+"px,"+(-dy*10)+"px)";
      canvas.style.transform = "translate("+(-dx*30)+"px,"+(-dy*18)+"px)";
      card.style.transform = "translate("+(dx*7)+"px,"+(dy*5)+"px)";
    });
  }


  /* ---------- camada visual dos formulários reais ----------
     Só apresentação: quem chama os endpoints é o script.js, que avisa
     esta camada por window.JLAuthAurora (storm/flood/busy/idle/say). */
  var phraseEl = document.getElementById("gabrielaPhrase");
  var phrases = (document.body.dataset.auroraPhrases || "Sentiu minha falta? Bora codar!").split("|");
  var phraseIdx = 0, phraseTimer = null;
  function say(text, hold){
    if(!phraseEl) return;
    phraseEl.style.opacity = 0;
    setTimeout(function(){ phraseEl.textContent = text; phraseEl.style.opacity = 1; }, 180);
    if(phraseTimer) clearInterval(phraseTimer);
    if(!hold && phrases.length > 1){
      phraseTimer = setInterval(function(){
        phraseIdx = (phraseIdx + 1) % phrases.length;
        phraseEl.style.opacity = 0;
        setTimeout(function(){ phraseEl.textContent = phrases[phraseIdx]; phraseEl.style.opacity = 1; }, 220);
      }, 5200);
    }
  }
  if(phraseEl) say(phrases[0]);

  var ICON_ALERT = '<svg class="icon icon-hint" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>';
  function esc(t){ return String(t).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }

  function pulseFrom(input){
    if(reduced) return;
    var r = input.getBoundingClientRect();
    pulses.push({ x: r.left + 30 + Math.random() * Math.max(10, r.width - 60), y: r.top, vy: 3.4 + Math.random() * 2.6, p: Math.random() * 6.28 });
    if(pulses.length > 42) pulses.shift();
  }

  function fieldOk(input){
    var v = input.value.trim();
    if(input.type === "email") return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
    if(input.name === "password" || input.name === "confirmPassword") return input.value.length >= (input.minLength > 0 ? input.minLength : 1);
    return v.length >= 2;
  }
  function badMessage(input){
    if(input.type === "email") return "Digite um e-mail válido, tipo voce@email.com.";
    if(input.minLength > 0) return "Use pelo menos " + input.minLength + " caracteres.";
    if(input.name === "password" || input.name === "confirmPassword") return "Digite sua senha para continuar.";
    return "Preencha este campo para continuar.";
  }

  document.querySelectorAll(".field input").forEach(function(input){
    var field = input.closest(".field");
    var hint = field && field.parentElement.querySelector(".hint[data-hint-for='" + input.name + "']");
    var touched = false;
    function paint(showBad){
      var ok = fieldOk(input);
      if(field){ field.classList.toggle("ok", ok); field.classList.toggle("bad", !ok && showBad); }
      if(hint && !hint.classList.contains("warn")){
        hint.innerHTML = (!ok && showBad) ? ICON_ALERT + "<span>" + esc(badMessage(input)) + "</span>" : "";
      }
    }
    input.addEventListener("input", function(){ paint(touched); pulseFrom(input); });
    input.addEventListener("blur", function(){ touched = true; paint(true); intensityTarget = 1; });
    input.addEventListener("focus", function(){ intensityTarget = 1.55; });
    input.addEventListener("keydown", function(e){ if(e.key && e.key.length === 1) pulseFrom(input); });
    input.addEventListener("invalid", function(){ touched = true; paint(true); storm(); });
    if(input.type === "password"){
      input.addEventListener("keyup", function(e){
        if(!hint) return;
        if(e.getModifierState && e.getModifierState("CapsLock")){
          hint.innerHTML = ICON_ALERT + "<span>Caps Lock ativado — confere a senha.</span>";
          hint.classList.add("warn");
        } else if(hint.classList.contains("warn")){
          hint.innerHTML = ""; hint.classList.remove("warn"); paint(touched);
        }
      });
    }
  });

  document.querySelectorAll("[data-toggle-password]").forEach(function(btn){
    btn.addEventListener("click", function(){
      var input = document.getElementById(btn.getAttribute("data-toggle-password"));
      if(!input) return;
      var show = input.type === "password";
      input.type = show ? "text" : "password";
      btn.setAttribute("aria-label", show ? "Ocultar senha" : "Mostrar senha");
      btn.setAttribute("aria-pressed", String(show));
      input.focus();
    });
  });

  var stormTimer = null;
  function storm(){
    document.body.classList.remove("storm");
    void document.body.offsetWidth;
    document.body.classList.add("storm");
    if(card){ card.classList.remove("shake"); void card.offsetWidth; card.classList.add("shake"); }
    say("Opa! Confere os dados pra mim?", true);
    clearTimeout(stormTimer);
    stormTimer = setTimeout(function(){ document.body.classList.remove("storm"); say(phrases[phraseIdx]); }, 1600);
  }

  function flood(){
    document.body.classList.add("flood");
    intensityTarget = 3.1;
    if(!reduced){
      for(var i = 0; i < 130; i++){
        sparks.push({ x: W/2 + (Math.random() - 0.5) * W * 0.7, y: H * 0.55 + Math.random() * H * 0.3,
          vx: (Math.random() - 0.5) * 2.4, vy: -(1.2 + Math.random() * 3.2), r: 1 + Math.random() * 2.4,
          life: 0.7 + Math.random() * 0.7 });
      }
    }
  }

  function submitButton(form){ return form ? form.querySelector("button[type='submit']") : null; }
  function busy(form, label){
    var btn = submitButton(form);
    if(!btn) return;
    if(!btn.dataset.originalHtml) btn.dataset.originalHtml = btn.innerHTML;
    btn.disabled = true;
    btn.innerHTML = '<span class="spin" aria-hidden="true"></span>' + esc(label || "Conectando...");
  }
  function idle(form){
    var btn = submitButton(form);
    if(!btn) return;
    btn.disabled = false;
    if(btn.dataset.originalHtml) btn.innerHTML = btn.dataset.originalHtml;
  }

  window.JLAuthAurora = {
    storm: storm,
    flood: flood,
    say: say,
    busy: busy,
    idle: idle,
    reduced: reduced,
    successDelay: reduced ? 60 : 950
  };
})();
