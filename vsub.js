/* vsub.js: language button for videos that carry their own subtitle files. */
(function(){function init(){[].forEach.call(document.querySelectorAll('.vsub'),function(b){var v=b.querySelector('video');if(!v||b.querySelector('.vsl'))return;
var d=document.createElement('div');d.className='vsl notranslate';d.setAttribute('translate','no');d.style.cssText='display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0;font:600 14px Arial,Helvetica,sans-serif;color:#0e7c7b';
d.appendChild(document.createTextNode('\uD83C\uDF10 Subtitles'));var s=document.createElement('select');s.setAttribute('aria-label','Subtitle language');s.style.cssText='font:14px Arial,Helvetica,sans-serif;padding:5px 8px;border:1px solid #0e7c7b;border-radius:6px;background:#fff;color:#16222e';
function opt(a,t){var o=document.createElement('option');o.value=a;o.textContent=t;s.appendChild(o);}
[].forEach.call(v.querySelectorAll('track'),function(t){opt(t.srclang,t.label);});opt('','Off');
function set(){for(var i=0;i<v.textTracks.length;i++)v.textTracks[i].mode=(v.textTracks[i].language===s.value&&s.value)?'showing':'disabled';}
s.value=b.getAttribute('data-sub')||'en';s.addEventListener('change',set);v.addEventListener('loadedmetadata',set);v.addEventListener('play',set,{once:true});d.appendChild(s);v.parentNode.insertBefore(d,v.nextSibling);set();});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();
