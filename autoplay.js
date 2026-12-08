/* autoplay.js: every book video plays by itself, muted and looping, while it is on screen; paused when off screen. */
(function(){var vs=[].slice.call(document.querySelectorAll('video'));if(!vs.length)return;
vs.forEach(function(v){if(v.dataset.noauto!==undefined)return;v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('playsinline','');
if(v.preload==='none')v.preload='metadata';});
function go(v){if(v.dataset.noauto!==undefined)return;var p=v.play();if(p&&p.catch)p.catch(function(){});}
if(!('IntersectionObserver' in window)){vs.forEach(go);return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting)go(v);else if(!v.paused&&v.muted)v.pause();});},{rootMargin:'200px 0px',threshold:0.15});
vs.forEach(function(v){io.observe(v);});})();
