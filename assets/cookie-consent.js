(function(){
  try{ if(localStorage.getItem('cc_ok')==='1'||localStorage.getItem('cc_dismissed')==='1') return; }catch(e){}
  var CSS='.ccbar{position:fixed;left:0;right:0;bottom:0;z-index:2147483001;display:flex;flex-wrap:nowrap!important;gap:6px;align-items:center;background:#0a234c!important;color:#fff!important;opacity:1!important;font:13.5px/1.5 system-ui,"Segoe UI",Tahoma,sans-serif;padding:8px 12px calc(8px + env(safe-area-inset-bottom));box-shadow:0 -4px 14px rgba(10,35,76,.25);direction:rtl}'
   +'.ccbar .cct{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
   +'.ccbar a{color:#e8c66a;text-decoration:underline}'
   +'.ccbar .ccb{flex:0 0 auto;background:#d8b04a;color:#0a234c;border:0;border-radius:8px;padding:6px 16px;font:inherit;font-weight:700;cursor:pointer}'
   +'.ccbar .ccx{flex:0 0 auto;background:transparent;border:0;color:#fff;font-size:20px;line-height:1;padding:2px 6px;cursor:pointer}'
   +'.ccbar button{min-height:34px!important;width:auto!important;margin:0!important}'
   +'.ccbar button:focus-visible{outline:2px solid #fff;outline-offset:2px}'
   +'@media(max-width:420px){.ccbar{font-size:12.5px;padding:4px 8px calc(4px + env(safe-area-inset-bottom));gap:5px}.ccbar .cct{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ccbar .ccb{padding:4px 12px}.ccbar .ccx{font-size:18px;padding:0 4px}}';
  function build(){
    if(document.querySelector('.ccbar')) return;
    /* الجملة بتتبنى ككتلة واحدة بلغة الصفحة: الترجمة بعد الحقن بتقطّع الجملة */
    var EN = document.documentElement.lang === 'en';
    var T = EN
      ? {aria:'Cookie consent', text:'We use cookies to improve the experience and for ads. ', link:'Details', ok:'Accept', close:'Close'}
      : {aria:'موافقة الكوكيز', text:'نستخدم الكوكيز للتحسين والإعلانات. ', link:'التفاصيل', ok:'موافق', close:'إغلاق'};
    var st=document.createElement('style'); st.textContent=CSS; document.head.appendChild(st);
    var d=document.createElement('div');
    d.className='ccbar'; d.setAttribute('role','dialog'); d.setAttribute('aria-label',T.aria);
    d.style.direction = EN ? 'ltr' : 'rtl';
    d.innerHTML='<span class="cct">'+T.text+'<a href="'+(EN?'/en/cookies/':'/cookies/')+'">'+T.link+'</a></span>'
      +'<button type="button" class="ccb">'+T.ok+'</button><button type="button" class="ccx" aria-label="'+T.close+'">×</button>';
    /* ac-ccbar-h: sole owner of --ccbar-h. No padding-bottom here: CSS sums. */
    function pad(){
      var h=Math.round(d.getBoundingClientRect().height);
      document.documentElement.style.setProperty('--ccbar-h',(h>0?h:0)+'px');
    }
    function close(ok){
      try{ localStorage.setItem(ok?'cc_ok':'cc_dismissed','1'); }catch(e){}
      d.remove(); document.documentElement.style.setProperty('--ccbar-h','0px');
    }
    d.querySelector('.ccb').addEventListener('click',function(){close(true);});
    d.querySelector('.ccx').addEventListener('click',function(){close(false);});
    document.body.appendChild(d);
    var ro=null,_c=close;
    close=function(ok){if(ro){try{ro.disconnect();}catch(e){}ro=null;}_c(ok);};
    requestAnimationFrame(pad);
    if(window.ResizeObserver){try{ro=new ResizeObserver(pad);ro.observe(d);}catch(e){ro=null;window.addEventListener('resize',pad);}}
    else{window.addEventListener('resize',pad);}

    var sb=document.querySelector('.dlsticky');
    if(sb){ var bh=sb.getBoundingClientRect().height; if(bh>0){ d.style.bottom=Math.round(bh)+'px'; } }
    pad(); window.addEventListener('resize',pad);

    var wf=document.querySelector('a.wafloat');
    if(wf){ try{ var rr=d.getBoundingClientRect(); if(rr.height>0){ wf.style.setProperty('bottom', Math.round(window.innerHeight-rr.top+12)+'px','important'); } }catch(e){} }
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',build); else build();
})();

/* زرار واتساب العائم: ٤٨×٤٨ على الموبايل فوق شريط الموافقة، وكما هو على الديسكتوب */
(function(){
  var PX=['width','height','min-width','min-height','max-width','max-height'];
  function apply(){
    var mob = window.innerWidth<=620;
    var els = document.querySelectorAll('a.wafloat');
    for(var i=0;i<els.length;i++){
      var e=els[i];
      if(mob){
        for(var j=0;j<PX.length;j++){ e.style.setProperty(PX[j],'48px','important'); }
      }else{
        for(var k=0;k<PX.length;k++){ e.style.removeProperty(PX[k]); }
      }
    }
  }
  if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',apply);}else{apply();}
  window.addEventListener('resize',apply);
  window.addEventListener('orientationchange',apply);
})();
