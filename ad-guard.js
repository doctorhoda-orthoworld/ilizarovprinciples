/* Keeps Google auto ads tidy: an auto ad dropped inside a grid/flex row of thumbnails is moved
   to just after that row, full width; any auto-placed unit that turns out vertical (narrow or
   clearly taller than wide, e.g. 160x600 / 300x600 skyscrapers; square and wide ads stay) is removed. Fixed home slots untouched. */
(function(){
  var AUTO='.google-auto-placed';
  function lay(el){return /grid|flex/.test(getComputedStyle(el).display);}
  function box(ad){ return ad.classList&&ad.classList.contains('google-auto-placed')?ad:(ad.closest('.google-auto-placed')||ad); }
  function vertical(ad){
    var f=ad.querySelector('iframe'); if(!f) return false;
    var w=f.offsetWidth||parseInt(f.getAttribute('width')||0,10), h=f.offsetHeight||parseInt(f.getAttribute('height')||0,10);
    return w>0 && h>0 && h>w*1.2;
  }
  function watch(ad){
    var n=0, t=setInterval(function(){
      if(!ad.isConnected||++n>40){clearInterval(t);return;}
      if(vertical(ad)){ ad.remove(); clearInterval(t); }
    },500);
  }
  function fix(ad){
    ad=box(ad); if(ad.__ag) return; ad.__ag=1;
    if(ad.hasAttribute('data-anchor-status')||ad.closest('[data-anchor-status]')) return; /* anchor bar: leave */
    var top=null, p=ad.parentElement;
    while(p && p!==document.body){ if(lay(p)) top=p; p=p.parentElement; }
    var g=ad.parentElement && ad.parentElement.closest('.block[id],.bslides,.bslides-wrap,.cgrid,.qgrid,figure,table');
    if(g && g.querySelector('img,video') && (!top || g.contains(top))) top=g;
    if(top && top.parentNode) top.parentNode.insertBefore(ad, top.nextSibling);
    ad.style.cssText+=';width:100%;max-width:100%;clear:both;display:block';
    watch(ad);
  }
  function scan(root){ (root.querySelectorAll?root:document).querySelectorAll(AUTO).forEach(fix); }
  new MutationObserver(function(m){ m.forEach(function(r){ r.addedNodes.forEach(function(n){ if(n.nodeType===1){ if(n.matches(AUTO)) fix(n); else scan(n); } }); }); })
    .observe(document.documentElement,{childList:true,subtree:true});
  document.addEventListener('DOMContentLoaded',function(){scan(document);});
})();
