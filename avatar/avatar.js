/* Ilizarov Principles — animated author avatar (all-in-one, v2.4)
   - different outfit at each placement (avatar/v/hoda_<mood>_<0-7>.png)
   - idle bob; every avatar does flip-book actions (wave / walk / jump) from avatar/act/
   - quirky click sounds (Web Audio), double-click to mute; respects reduced motion
   Include once per page: <script defer src="<root>/avatar/avatar.js"></script> */
(function(){
  var me=document.currentScript, base=me?me.src.replace(/avatar\/avatar\.js.*$/,''):'/';
  var RM=false; /* v2.4: the author wants the avatar to move for every reader; reduced-motion only softens the bob (CSS) */
  var css="img.av{cursor:pointer;transform-origin:50% 100%;animation:avbob 2.6s ease-in-out infinite;animation-delay:var(--d,0s)}"+
  "@keyframes avbob{0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(-12px) rotate(-6deg)}50%{transform:translateY(0) rotate(0)}75%{transform:translateY(-10px) rotate(6deg)}}"+
  "img.av:hover{animation:avhello .8s ease-in-out 2}@keyframes avhello{0%,100%{transform:rotate(0)}25%{transform:rotate(-9deg) scale(1.05)}75%{transform:rotate(9deg) scale(1.05)}}"+
  "img.av.av-acting{animation:none!important;transition:transform .2s ease-out}"+
  "img.av.av-boop{animation:avboop .45s ease-out 1}@keyframes avboop{0%{transform:scale(1)}35%{transform:scale(1.18,.86) translateY(2px)}70%{transform:scale(.94,1.08) translateY(-8px)}100%{transform:scale(1)}}"+
  "img.av:focus-visible{outline:2px solid #2a9d8f;outline-offset:3px;border-radius:6px}aside.box{overflow:visible;display:flow-root}"+
  "@media (prefers-reduced-motion:reduce){img.av{animation-duration:4s}}@media print{img.av{animation:none!important}}";
  var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
  function h(s){var x=0;for(var i=0;i<s.length;i++)x=(x*31+s.charCodeAt(i))|0;return Math.abs(x);}
  var ph=h(location.pathname), ACTS=['wave','walk','jump'];
  var F={wave:['w2','waveB','w2','waveB','w2','waveB'],walk:['walkA','walkB','walkA','walkB','walkA','walkB'],jump:['jumpA','jumpB','jumpB','jumpA']};
  function fr(m,n){return base+'avatar/act/'+m+'_'+n+'.png';}
  var pre=[], seen={};
  var ims=[].slice.call(document.querySelectorAll('img.av')), coolN=0;
  ims.forEach(function(img,i){
    var src=img.getAttribute('src')||'', m=src.match(/hoda_([a-z]+)(?:_\d)?\.png/); if(!m) return;
    var mood=m[1], dir=src.slice(0,src.indexOf('avatar/'));
    img.style.setProperty('--d',(-((ph+i*13)%36)/10)+'s');
    img.setAttribute('tabindex','0'); img.setAttribute('role','button');
    img.dataset.mood=mood; img.dataset.act=ACTS[(ph+coolN++)%3]; img.dataset.home=dir+'avatar/v/hoda_'+mood+'_0.png';
    if(!seen[mood]){ seen[mood]=1; ['w2','waveB','walkA','walkB','jumpA','jumpB'].forEach(function(n){var p=new Image(); p.src=fr(mood,n); pre.push(p);}); }
    img.src=img.dataset.home;
    if(!img.title) img.title='Click me! (double-click to mute)';
  });
  function play(img,act,done){
    if(img.dataset.busy) return; img.dataset.busy='1'; img.classList.add('av-acting');
    var seq=F[act], k=0, home=img.dataset.home;
    (function step(){
      if(k>=seq.length){ img.src=home; img.style.transform=''; img.classList.remove('av-acting'); delete img.dataset.busy; done&&done(); return; }
      var n=seq[k]; img.src=fr(img.dataset.mood,n);
      if(act==='walk') img.style.transform='translateX('+(-6*(k<3?k+1:6-k))+'px)';
      if(act==='jump') img.style.transform=(n==='jumpB')?'translateY(-16px)':'translateY(2px)';
      if(act==='wave') img.style.transform='rotate('+(k%2?3:-3)+'deg)';
      k++; setTimeout(step, act==='jump'&&n==='jumpB'?260:190);
    })();
  }
  /* occasional actions for cool avatars in view */
  if(!RM && 'IntersectionObserver' in window){
    var vis=new Set(), io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){vis.add(e.target);if(!e.target.dataset.seen){e.target.dataset.seen='1';setTimeout(function(){play(e.target,e.target.dataset.act);},400);}}else vis.delete(e.target);});},{threshold:0.4});
    ims.forEach(function(img){ if(img.dataset.act) io.observe(img); });
    setInterval(function(){ vis.forEach(function(img){ if(Math.random()<0.5) play(img,img.dataset.act); }); },2500);
  }
  /* sounds */
  var ctx=null, muted=false; try{muted=localStorage.getItem('avSfxMuted24')==='1';}catch(e){}
  function ac(){ if(!ctx){var C=window.AudioContext||window.webkitAudioContext; if(!C) return null; ctx=new C();} if(ctx.state==='suspended') ctx.resume(); return ctx; }
  function tone(t,f0,f1,t0,d,v){var c=ac(); if(!c) return; var o=c.createOscillator(),g=c.createGain(),T=c.currentTime+t0; o.type=t; o.frequency.setValueAtTime(f0,T); o.frequency.exponentialRampToValueAtTime(Math.max(f1,1),T+d); g.gain.setValueAtTime(.0001,T); g.gain.exponentialRampToValueAtTime(v,T+.015); g.gain.exponentialRampToValueAtTime(.0001,T+d); o.connect(g); g.connect(c.destination); o.start(T); o.stop(T+d+.02);}
  var S={jump:function(){tone('sine',180,720,0,.22,.18);tone('triangle',720,300,.22,.18,.1);},
    wave:function(){tone('sine',880,1320,0,.09,.12);tone('sine',1320,990,.1,.12,.12);tone('sine',990,1480,.24,.1,.1);},
    walk:function(){for(var i=0;i<4;i++)tone('square',i%2?140:170,90,i*.14,.06,.07);},
    idle:function(){tone('sine',520,780,0,.12,.12);tone('sine',780,620,.12,.14,.1);},
    pitfall:function(){tone('sawtooth',420,180,0,.32,.07);},
    pearl:function(){tone('sine',1320,1320,0,.18,.1);tone('sine',1760,1760,.08,.22,.08);}};
  function kind(img){ if(img.dataset.act) return img.dataset.act; var s=img.dataset.home||''; return /pitfall/.test(s)?'pitfall':/pearl/.test(s)?'pearl':'idle'; }
  function tap(img){ var k=kind(img); if(!muted){try{S[k]();}catch(e){}}
    if(img.dataset.act) play(img,img.dataset.act); else { img.classList.remove('av-boop'); void img.offsetWidth; img.classList.add('av-boop'); } }
  document.addEventListener('click',function(e){var t=e.target; if(t&&t.matches&&t.matches('img.av')) tap(t);});
  document.addEventListener('keydown',function(e){var t=e.target; if(t&&t.matches&&t.matches('img.av')&&(e.key==='Enter'||e.key===' ')){e.preventDefault();tap(t);}});
  document.addEventListener('dblclick',function(e){var t=e.target; if(t&&t.matches&&t.matches('img.av')){muted=!muted; try{localStorage.setItem('avSfxMuted24',muted?'1':'0');}catch(x){} t.title=muted?'Sounds off (double-click to turn on)':'Click me! (double-click to mute)';}});
})();
