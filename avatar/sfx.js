/* Quirky avatar sounds: play only when a reader clicks/taps an avatar. Synthesised with Web Audio (no files). */
(function(){
  var ctx=null, muted=false;
  try{muted=localStorage.getItem('avSfxMuted')==='1';}catch(e){}
  function ac(){ if(!ctx){ var C=window.AudioContext||window.webkitAudioContext; if(!C) return null; ctx=new C(); } if(ctx.state==='suspended') ctx.resume(); return ctx; }
  function tone(type,f0,f1,t0,dur,vol){ var c=ac(); if(!c) return; var o=c.createOscillator(), g=c.createGain(), t=c.currentTime+t0;
    o.type=type; o.frequency.setValueAtTime(f0,t); o.frequency.exponentialRampToValueAtTime(Math.max(f1,1),t+dur);
    g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(vol,t+0.015); g.gain.exponentialRampToValueAtTime(0.0001,t+dur);
    o.connect(g); g.connect(c.destination); o.start(t); o.stop(t+dur+0.02); }
  var S={
    jump:function(){ tone('sine',180,720,0,0.22,0.18); tone('triangle',720,300,0.22,0.18,0.10); },          /* boing */
    wave:function(){ tone('sine',880,1320,0,0.09,0.12); tone('sine',1320,990,0.1,0.12,0.12); tone('sine',990,1480,0.24,0.1,0.10); }, /* chirpy hello */
    walk:function(){ for(var i=0;i<4;i++) tone('square',i%2?140:170,90,i*0.14,0.06,0.07); },             /* tip-tap steps */
    idle:function(){ tone('sine',520,780,0,0.12,0.12); tone('sine',780,620,0.12,0.14,0.10); },             /* hmm-hm */
    pitfall:function(){ tone('sawtooth',420,180,0,0.32,0.07); },                                           /* uh-oh slide */
    pearl:function(){ tone('sine',1320,1320,0,0.18,0.10); tone('sine',1760,1760,0.08,0.22,0.08); }       /* ding */
  };
  function pick(img){ var c=img.className, s=img.getAttribute('src')||'';
    if(/act-jump/.test(c)) return 'jump'; if(/act-wave/.test(c)) return 'wave'; if(/act-walk/.test(c)) return 'walk';
    if(/pitfall/.test(s)) return 'pitfall'; if(/pearl/.test(s)) return 'pearl'; return 'idle'; }
  function play(img){ if(muted) return; try{ S[pick(img)](); }catch(e){} img.classList.remove('av-boop'); void img.offsetWidth; img.classList.add('av-boop'); }
  document.addEventListener('click',function(e){ var t=e.target; if(t && t.matches && t.matches('img.av')){ play(t); } });
  document.addEventListener('keydown',function(e){ var t=e.target; if(t && t.matches && t.matches('img.av') && (e.key==='Enter'||e.key===' ')){ e.preventDefault(); play(t); } });
  /* double-click any avatar to mute/unmute for this browser */
  document.addEventListener('dblclick',function(e){ var t=e.target; if(t && t.matches && t.matches('img.av')){ muted=!muted; try{localStorage.setItem('avSfxMuted',muted?'1':'0');}catch(x){} t.title=muted?'Sounds off (double-click to turn on)':'Click me! (double-click to mute)'; } });
  function init(){ var ims=document.querySelectorAll('img.av'); for(var i=0;i<ims.length;i++){ ims[i].setAttribute('tabindex','0'); ims[i].setAttribute('role','button'); if(!ims[i].title) ims[i].title=muted?'Sounds off (double-click to turn on)':'Click me! (double-click to mute)'; } }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
