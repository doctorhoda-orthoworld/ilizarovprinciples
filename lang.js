/* Language menu: opens the current page through Google Translate. The English text remains the authoritative version. */
(function(){
  if (location.pathname.indexOf('/review/')===0) return;
  var L=[['','English (original)'],['hi','हिन्दी Hindi'],['bn','বাংলা Bengali'],['ur','اردو Urdu'],['ne','नेपाली Nepali'],['si','සිංහල Sinhala'],['ta','தமிழ் Tamil'],['te','తెలుగు Telugu'],['mr','मराठी Marathi'],['gu','ગુજરાતી Gujarati'],
  ['ar','العربية Arabic'],['fa','فارسی Persian'],['tr','Türkçe Turkish'],['ru','Русский Russian'],['uk','Українська Ukrainian'],['kk','Қазақша Kazakh'],['uz',"O'zbek Uzbek"],
  ['zh-CN','中文 Chinese'],['ja','日本語 Japanese'],['ko','한국어 Korean'],['vi','Tiếng Việt Vietnamese'],['th','ไทย Thai'],['id','Bahasa Indonesia'],['ms','Bahasa Melayu'],
  ['es','Español Spanish'],['pt','Português Portuguese'],['fr','Français French'],['de','Deutsch German'],['it','Italiano Italian'],['nl','Nederlands Dutch'],['pl','Polski Polish'],['ro','Română Romanian'],['el','Ελληνικά Greek'],['sr','Српски Serbian'],['sw','Kiswahili Swahili']];
  function go(code){
    var h=location.hostname, p=location.pathname+location.search+location.hash;
    if(!code){ if(/translate\.goog$/.test(h)) location.href='https://ilizarovprinciples.com'+location.pathname; return; }
    var host=/translate\.goog$/.test(h)?h:'ilizarovprinciples-com.translate.goog';
    var q=location.search?location.search.replace(/[?&]_x_tr_[^&]*/g,''):'';
    q=(q&&q!=='?'?q+'&':'?')+'_x_tr_sl=en&_x_tr_tl='+encodeURIComponent(code)+'&_x_tr_hl='+encodeURIComponent(code)+'&_x_tr_pto=wapp';
    location.href='https://'+host+location.pathname+q.replace('?&','?')+location.hash;
  }
  function build(){
    if(document.getElementById('ip-lang')) return;
    var w=document.createElement('div'); w.id='ip-lang'; w.setAttribute('translate','no'); w.className='notranslate';
    w.style.cssText='position:fixed;top:10px;right:12px;z-index:9999;font:13px/1.2 Arial,Helvetica,sans-serif';
    var s=document.createElement('select'); s.setAttribute('aria-label','Read this book in another language');
    s.style.cssText='background:#0e7c7b;color:#fff;border:0;border-radius:16px;padding:6px 10px;cursor:pointer;max-width:170px;box-shadow:0 1px 4px rgba(0,0,0,.25)';
    var o=document.createElement('option'); o.textContent='🌐 Language'; o.value='__'; s.appendChild(o);
    L.forEach(function(x){var e=document.createElement('option');e.value=x[0];e.textContent=x[1];e.style.color='#1d2b36';e.style.background='#fff';s.appendChild(e);});
    s.onchange=function(){ if(s.value!=='__') go(s.value); };
    var n=document.createElement('div'); n.textContent='Machine translation – the English text is the original.';
    n.style.cssText='display:none;margin-top:4px;background:#fff;color:#5a6b7c;font-size:11px;padding:4px 8px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.2);max-width:200px';
    w.onmouseenter=function(){n.style.display='block'}; w.onmouseleave=function(){n.style.display='none'};
    w.appendChild(s); w.appendChild(n); document.body.appendChild(w);
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',build); else build();
})();
