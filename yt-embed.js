/* yt-embed.js: YouTube cards play inside the page, with a choice of subtitle language (YouTube's own machine translation). */
(function(){
var L=[['','Subtitles: off'],['en','English'],['hi','Hindi'],['bn','Bengali'],['ur','Urdu'],['ru','Russian'],['ar','Arabic'],['es','Spanish'],['pt','Portuguese'],['fr','French'],['de','German'],['zh-Hans','Chinese'],['ko','Korean'],['tr','Turkish']];
var api;function load(cb){if(window.YT&&YT.Player)return cb();(api=api||[]).push(cb);if(api.length>1)return;window.onYouTubeIframeAPIReady=function(){api.forEach(function(f){f();});};var s=document.createElement('script');s.src='https://www.youtube.com/iframe_api';document.head.appendChild(s);}
function id(h){var m=/[?&]v=([\w-]{11})/.exec(h);return m&&m[1];}
function css(){if(document.getElementById('yte'))return;var s=document.createElement('style');s.id='yte';s.textContent='.ytc{position:relative}.ytc>img{cursor:pointer}.ytc:before{content:"\\25B6";position:absolute;left:50%;top:0;margin:18% 0 0 -26px;width:52px;height:38px;border-radius:9px;background:rgba(200,16,16,.92);color:#fff;font:18px/38px Arial;text-align:center;z-index:1;pointer-events:none}.yte{flex:1 1 100%;max-width:760px;border:1px solid var(--line,#d6dde3);border-radius:8px;overflow:hidden;background:var(--panel,#fff)}.yte .f{position:relative;padding-top:56.25%;background:#000}.yte iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.yte .b{padding:8px 12px 10px;font:14px/1.5 Inter,Arial,sans-serif}.yte select{font:inherit;padding:3px 6px;margin:0 8px 0 0;max-width:180px}.yte small{display:block;color:var(--muted,#5a6b7c);margin-top:4px}';document.head.appendChild(s);}
function play(a,v){
 var lang=a.getAttribute('data-lang')||'',box=document.createElement('div');box.className='yte';
 var f=document.createElement('div');f.className='f';var t=document.createElement('div');f.appendChild(t);box.appendChild(f);
 var b=document.createElement('div');b.className='b';var ti=a.querySelector('b');if(ti){var h=document.createElement('b');h.textContent=ti.textContent;b.appendChild(h);b.appendChild(document.createElement('br'));}
 var lb=document.createElement('label');lb.textContent='Subtitles ';var s=document.createElement('select');s.setAttribute('aria-label','Subtitle language');L.forEach(function(x){var o=document.createElement('option');o.value=x[0];o.textContent=x[1];s.appendChild(o);});s.value=(lang&&lang!=='en')?'en':'';lb.appendChild(s);b.appendChild(lb);
 var y=document.createElement('a');y.href=a.href;y.target='_blank';y.rel='noopener';y.textContent='Open on YouTube';b.appendChild(y);
 var n=document.createElement('small');n.textContent=(lang&&lang!=='en'?'Spoken mainly in '+(a.getAttribute('data-langname')||'another language')+'. ':'')+'Subtitles are made by YouTube\u2019s speech recognition and translation, so names and surgical terms may be wrong.';b.appendChild(n);box.appendChild(b);
 a.parentNode.replaceChild(box,a);
 load(function(){var P,ready=false;
  function set(){if(!P||!P.getOption)return;var w=s.value;try{if(!w){P.setOption('captions','track',{});P.unloadModule&&P.unloadModule('captions');return;}
   P.loadModule&&P.loadModule('captions');var l=P.getOption('captions','tracklist')||[];var k=null;l.forEach(function(x){if(x.languageCode===w)k=x;});
   if(k)P.setOption('captions','track',{languageCode:k.languageCode});else{var src=(l[0]&&l[0].languageCode)||lang||'en';var nm='';L.forEach(function(x){if(x[0]===w)nm=x[1];});P.setOption('captions','track',{languageCode:src,translationLanguage:{languageCode:w,languageName:nm}});}
   P.setOption('captions','reload',true);}catch(e){}}
  P=new YT.Player(t,{videoId:v,host:'https://www.youtube-nocookie.com',width:'100%',height:'100%',playerVars:{autoplay:1,rel:0,playsinline:1,hl:'en',cc_lang_pref:'en',cc_load_policy:s.value?1:0},events:{onApiChange:function(){if(!ready){ready=true;set();}},onStateChange:function(e){if(e.data===1&&s.value&&!box.k){box.k=1;setTimeout(set,900);}}}});
  s.addEventListener('change',function(){P.loadModule&&P.loadModule('captions');setTimeout(set,500);});box.P=P;
 });}
function init(){var n=0;[].forEach.call(document.querySelectorAll('a[href*="youtube.com/watch"]'),function(a){var v=id(a.href);if(!v||!a.querySelector('img'))return;n++;a.classList.add('ytc');a.setAttribute('role','button');a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();play(a,v);});});if(n)css();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();})();
