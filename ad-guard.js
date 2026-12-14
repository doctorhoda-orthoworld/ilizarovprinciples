/* Keeps Google auto ads out of thumbnail grids and galleries: an ad dropped inside a grid or
   flex row is moved to just after it, full width; tall vertical units are not allowed in-page. */
(function(){
  function lay(el){var d=getComputedStyle(el).display;return /grid|flex/.test(d);}
  function fix(ad){
    if(ad.__ag) return; ad.__ag=1;
    var top=null, p=ad.parentElement;
    while(p && p!==document.body){ if(lay(p)) top=p; p=p.parentElement; }
    var g=ad.closest('.bslides,.bslides-wrap,.cgrid,.qgrid,figure,table');
    if(g && (!top || g.contains(top))) top=g;
    if(top && top.parentNode){ top.parentNode.insertBefore(ad, top.nextSibling); }
    ad.style.width='100%'; ad.style.maxWidth='100%'; ad.style.clear='both'; ad.style.display='block';
    ad.querySelectorAll('ins.adsbygoogle').forEach(function(i){ i.setAttribute('data-ad-format','horizontal'); i.style.width='100%'; });
  }
  function scan(root){
    (root.querySelectorAll?root:document).querySelectorAll('.google-auto-placed,ins.adsbygoogle:not([data-ad-slot])').forEach(function(n){
      fix(n.closest('.google-auto-placed')||n);
    });
  }
  new MutationObserver(function(m){ m.forEach(function(r){ r.addedNodes.forEach(function(n){ if(n.nodeType===1){ if(n.matches('.google-auto-placed,ins.adsbygoogle:not([data-ad-slot])')) fix(n.closest('.google-auto-placed')||n); else scan(n); } }); }); })
    .observe(document.documentElement,{childList:true,subtree:true});
  document.addEventListener('DOMContentLoaded',function(){scan(document);});
})();
