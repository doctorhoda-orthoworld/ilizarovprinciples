/* Slide viewer for .bslides galleries: arrows / click / swipe to move, Esc to close */
(function(){
  function init(){
    var groups=document.querySelectorAll('.bslides'); if(!groups.length) return;
    var ov=document.createElement('div'); ov.id='slb';
    ov.innerHTML='<button class="slb-x" aria-label="Close">&times;</button><button class="slb-p" aria-label="Previous">&#8249;</button><figure><img alt=""><figcaption></figcaption></figure><button class="slb-n" aria-label="Next">&#8250;</button>';
    var st=document.createElement('style');
    st.textContent='#slb{position:fixed;inset:0;background:rgba(8,14,26,.94);display:none;align-items:center;justify-content:center;z-index:9999}#slb.on{display:flex}#slb figure{margin:0;max-width:92vw;text-align:center}#slb img{max-width:92vw;max-height:84vh;object-fit:contain;border-radius:6px;background:#fff}#slb figcaption{color:#cfd8e3;font:14px/1.4 system-ui,sans-serif;margin-top:8px}#slb button{position:absolute;background:rgba(255,255,255,.12);color:#fff;border:0;border-radius:50%;width:52px;height:52px;font-size:34px;line-height:52px;cursor:pointer}#slb button:hover{background:rgba(255,255,255,.28)}#slb .slb-x{top:16px;right:16px;font-size:30px}#slb .slb-p{left:16px;top:50%;transform:translateY(-50%)}#slb .slb-n{right:16px;top:50%;transform:translateY(-50%)}';
    document.head.appendChild(st); document.body.appendChild(ov);
    var img=ov.querySelector('img'), cap=ov.querySelector('figcaption'), list=[], idx=0;
    function show(i){ idx=(i+list.length)%list.length; var a=list[idx]; img.src=a.href; img.alt=(a.querySelector('img')||{}).alt||''; var fc=a.closest('figure').querySelector('figcaption'); cap.textContent=(idx+1)+' / '+list.length+(fc?' · '+fc.textContent.replace(/\s*·\s*tap to enlarge/,''):''); }
    function open(g,a){ list=[].slice.call(g.querySelectorAll('a')); show(list.indexOf(a)); ov.classList.add('on'); document.body.style.overflow='hidden'; }
    function close(){ ov.classList.remove('on'); document.body.style.overflow=''; }
    window.addEventListener('click',function(e){ if(e.button||e.metaKey||e.ctrlKey||e.shiftKey) return; var a=e.target.closest&&e.target.closest('.bslides a'); if(!a) return; e.preventDefault(); e.stopPropagation(); open(a.closest('.bslides'),a); },true);
    ov.querySelector('.slb-x').onclick=close; ov.querySelector('.slb-p').onclick=function(e){e.stopPropagation();show(idx-1)}; ov.querySelector('.slb-n').onclick=function(e){e.stopPropagation();show(idx+1)};
    img.onclick=function(e){ e.stopPropagation(); var r=img.getBoundingClientRect(); show(idx+(e.clientX<r.left+r.width/2?-1:1)); };
    ov.addEventListener('click',function(e){ if(e.target===ov) close(); });
    document.addEventListener('keydown',function(e){ if(!ov.classList.contains('on')) return; if(e.key==='Escape') close(); else if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){e.preventDefault();show(idx+1)} else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();show(idx-1)} });
    var x0=null; ov.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true}); ov.addEventListener('touchend',function(e){ if(x0===null) return; var d=e.changedTouches[0].clientX-x0; if(Math.abs(d)>40) show(idx+(d<0?1:-1)); x0=null; });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
