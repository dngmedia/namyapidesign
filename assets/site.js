(function(){
"use strict";
var C = window.NAM || {};
var $ = function(s,r){return (r||document).querySelector(s)};
var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var store = {
  get:function(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},
  set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
};
var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- Mesaj gönderme: WhatsApp varsa WhatsApp, yoksa e-posta ---- */
function send(text, subject){
  if (C.wa) window.open('https://wa.me/' + C.wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
  else if (C.email) location.href = 'mailto:' + C.email + '?subject=' + encodeURIComponent(subject || 'Web sitesinden mesaj') + '&body=' + encodeURIComponent(text);
}
window.namSend = send;
var toastEl;
function toast(msg){
  if(!toastEl){toastEl=document.createElement('div');toastEl.className='toast';toastEl.setAttribute('role','status');document.body.appendChild(toastEl)}
  toastEl.textContent=msg;toastEl.classList.add('on');
  clearTimeout(toast.t);toast.t=setTimeout(function(){toastEl.classList.remove('on')},2200);
}
var sendLabel = C.wa ? 'WhatsApp ile gönder' : 'E-posta ile gönder';
$$('[data-send-label]').forEach(function(b){b.textContent=sendLabel});

/* ---- Header & menü ---- */
var hdr=$('.hdr'), body=document.body;
function onScroll(){ if(hdr) hdr.classList.toggle('solid', scrollY>40 || body.classList.contains('menu-open')); }
addEventListener('scroll',onScroll,{passive:true}); onScroll();
var burger=$('.burger');
if(burger) burger.addEventListener('click',function(){
  var o=body.classList.toggle('menu-open'); burger.setAttribute('aria-expanded',o); onScroll();
});
$$('.dd>button').forEach(function(b){
  b.addEventListener('click',function(){var d=b.parentNode;var o=d.classList.toggle('open');b.setAttribute('aria-expanded',o)});
});
$$('.nav a').forEach(function(a){a.addEventListener('click',function(){body.classList.remove('menu-open');if(burger)burger.setAttribute('aria-expanded',false)})});
addEventListener('keydown',function(e){ if(e.key==='Escape'){ $$('.dd.open').forEach(function(d){d.classList.remove('open')}); } });

/* WhatsApp butonu */
var wa=$('.wa');
if(wa){ if(C.wa) wa.href='https://wa.me/'+C.wa+'?text='+encodeURIComponent('Merhaba, proje hakkında bilgi almak istiyorum.'); else wa.remove(); }
var yr=$('#yr'); if(yr) yr.textContent=new Date().getFullYear();

/* ---- Hero slayt ---- */
var dr=$('#drawing'); if(dr) dr.classList.add('fade');
var slides=$$('.hero-vis img'), dots=$('.hero-dots');
if(slides.length>1 && dots){
  var hi=0, ht;
  slides.forEach(function(_,i){
    var b=document.createElement('button'); b.setAttribute('aria-label',(i+1)+'. görsel'); if(!i) b.classList.add('on');
    b.onclick=function(){go(i);reset()}; dots.appendChild(b);
  });
  var go=function(i){ slides[hi].classList.remove('on'); dots.children[hi].classList.remove('on'); hi=(i+slides.length)%slides.length; slides[hi].classList.add('on'); dots.children[hi].classList.add('on'); };
  var reset=function(){ clearInterval(ht); ht=setInterval(function(){go(hi+1)},6500); };
  if(!reduce) setTimeout(reset,3500);
}

/* ---- Lightbox ---- */
var lb=$('#lb'), lbImg=$('#lbImg'), lbCap=$('#lbCap'), lbList=[], lbI=0, lbLast=null;
function lbShow(){ var it=lbList[lbI]; lbImg.src=it.src; lbImg.alt=it.cap; lbCap.textContent=it.cap+'  ('+(lbI+1)+' / '+lbList.length+')'; }
function lbOpen(list,i,from){ if(!lb) return; lbList=list; lbI=i; lbLast=from; lbShow(); lb.classList.add('open'); body.style.overflow='hidden'; $('#lbX').focus(); }
function lbClose(){ lb.classList.remove('open'); body.style.overflow=''; if(lbLast) lbLast.focus(); }
if(lb){
  $('#lbX').onclick=lbClose;
  $('#lbP').onclick=function(){lbI=(lbI-1+lbList.length)%lbList.length;lbShow()};
  $('#lbN').onclick=function(){lbI=(lbI+1)%lbList.length;lbShow()};
  lb.addEventListener('click',function(e){if(e.target===lb)lbClose()});
  addEventListener('keydown',function(e){
    if(!lb.classList.contains('open')) return;
    if(e.key==='Escape') lbClose();
    if(e.key==='ArrowLeft') $('#lbP').click();
    if(e.key==='ArrowRight') $('#lbN').click();
  });
}
$$('[data-lb]').forEach(function(el){
  el.addEventListener('click',function(){
    var g=el.getAttribute('data-lb');
    var group=$$('[data-lb="'+g+'"]').filter(function(x){return !x.closest('.hide')});
    lbOpen(group.map(function(x){return {src:x.getAttribute('data-src'),cap:x.getAttribute('data-cap')}}), group.indexOf(el), el);
  });
});

/* ---- İlham galerisi: filtre + pano ---- */
var grid=$('#masonry');
if(grid){
  var tiles=$$('.tile',grid), board=store.get('nam-pano',[]), cur='all', boardMode=false;
  var cnt=$('#boardCount'), emptyEl=$('#boardEmpty'), page=$('#galleryPage');
  function sync(){
    tiles.forEach(function(t){
      var on=board.indexOf(t.dataset.id)>-1, f=$('.fav',t);
      f.setAttribute('aria-pressed',on); f.setAttribute('aria-label',on?'Panodan çıkar':'Panoma ekle');
    });
    cnt.textContent=board.length; apply();
  }
  function apply(){
    var shown=0;
    tiles.forEach(function(t){
      var ok = boardMode ? board.indexOf(t.dataset.id)>-1 : (cur==='all'||t.dataset.c===cur);
      t.classList.toggle('hide',!ok); if(ok) shown++;
    });
    emptyEl.hidden = !(boardMode && !shown);
    page.classList.toggle('board-mode',boardMode);
  }
  var h=location.hash.replace('#','');
  if(h==='pano') boardMode=true;
  else if($('.filters button[data-f="'+h+'"]')) cur=h;
  $$('.filters button').forEach(function(b){
    b.classList.toggle('on',!boardMode&&b.dataset.f===cur);
    b.addEventListener('click',function(){
      boardMode=false; cur=b.dataset.f;
      $$('.filters button').forEach(function(x){x.classList.toggle('on',x===b)});
      history.replaceState(null,'',cur==='all'?location.pathname:'#'+cur); apply();
    });
  });
  $('#boardBtn').addEventListener('click',function(){
    boardMode=!boardMode; $$('.filters button').forEach(function(x){x.classList.toggle('on',!boardMode&&x.dataset.f===cur)});
    history.replaceState(null,'',boardMode?'#pano':location.pathname); apply();
    if(boardMode) scrollTo({top:grid.getBoundingClientRect().top+scrollY-170,behavior:reduce?'auto':'smooth'});
  });
  tiles.forEach(function(t){
    $('.fav',t).addEventListener('click',function(){
      var id=t.dataset.id, i=board.indexOf(id);
      if(i>-1){board.splice(i,1);toast('Panodan çıkarıldı')} else {board.push(id);toast('Panoya eklendi')}
      store.set('nam-pano',board); sync();
    });
  });
  $('#boardSend').addEventListener('click',function(){
    if(!board.length) return;
    var lines=board.map(function(id,i){var t=$('.tile[data-id="'+id+'"]',grid);return (i+1)+'. '+t.dataset.cap+' — '+t.dataset.src.split('?')[0]});
    send('Merhaba, sitenizdeki ilham galerisinden beğendiğim görseller:\n\n'+lines.join('\n')+'\n\nBu tarzda bir proje için görüşmek istiyorum.','İlham panom');
  });
  $('#boardClear').addEventListener('click',function(){ board=[]; store.set('nam-pano',board); sync(); toast('Pano temizlendi'); });
  sync();
}

/* ---- İletişim formu ---- */
var cf=$('#contactForm');
if(cf) cf.addEventListener('submit',function(e){
  e.preventDefault();
  var ad=cf.ad.value.trim(), tel=cf.tel.value.trim(), note=$('#formNote');
  if(!ad||!tel){note.textContent='Adınızı ve telefonunuzu yazın, size dönüş yapabilelim.';(ad?cf.tel:cf.ad).focus();return}
  send('Merhaba, web sitenizden yazıyorum.\n\nAd: '+ad+'\nTelefon: '+tel+'\nProje türü: '+cf.tur.value+(cf.konum.value.trim()?'\nKonum: '+cf.konum.value.trim():'')+'\n\n'+cf.msj.value.trim(),'Proje talebi');
  note.textContent=C.wa?'WhatsApp açıldı. Mesajı göndermeniz yeterli.':'E-posta uygulamanız açıldı. Mesajı göndermeniz yeterli.';
});

/* ---- Yazı: okuma çubuğu + içindekiler ---- */
var prog=$('.progress'), art=$('.prose');
if(prog&&art){
  addEventListener('scroll',function(){
    var r=art.getBoundingClientRect(), t=r.height-innerHeight;
    prog.style.width=Math.max(0,Math.min(1,-r.top/(t>0?t:1)))*100+'%';
  },{passive:true});
  var tocLinks=$$('.toc a');
  if(tocLinks.length){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting) tocLinks.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)});
    })},{rootMargin:'-20% 0px -70% 0px'});
    $$('.prose h2[id]').forEach(function(h){io.observe(h)});
  }
}

/* ---- Kontrol listesi (kaydedilir) ---- */
var ck=$$('.check input[data-k]');
if(ck.length){
  var saved=store.get('nam-kontrol',{}), bar=$('#ckBar'), txt=$('#ckTxt');
  function upd(){ var d=ck.filter(function(i){return i.checked}).length; bar.style.width=(d/ck.length*100)+'%'; txt.textContent=d+' / '+ck.length+' tamamlandı'; }
  ck.forEach(function(i){
    i.checked=!!saved[i.dataset.k];
    i.addEventListener('change',function(){saved[i.dataset.k]=i.checked;store.set('nam-kontrol',saved);upd()});
  });
  var rs=$('#ckReset'); if(rs) rs.onclick=function(){saved={};store.set('nam-kontrol',saved);ck.forEach(function(i){i.checked=false});upd()};
  var sd=$('#ckSend'); if(sd) sd.onclick=function(){
    var open=ck.filter(function(i){return !i.checked}).map(function(i){return '• '+i.nextElementSibling.textContent});
    send('Merhaba, tadilat kontrol listemde henüz netleşmeyen konular:\n\n'+(open.join('\n')||'Hepsi tamam!')+'\n\nBu konularda destek almak istiyorum.','Tadilat kontrol listem');
  };
  upd();
}

/* ---- Stil testi ---- */
var qz=$('#quiz'), Q=window.QUIZ;
if(qz&&Q){
  var step=0, score={}, qBody=$('#qBody'), qNum=$('#qNum'), qBar=$('#qBar'), qBack=$('#qBack');
  function render(){
    qBar.style.width=(step/Q.q.length*100)+'%';
    if(step>=Q.q.length) return result();
    var q=Q.q[step];
    qNum.textContent='Soru '+(step+1)+' / '+Q.q.length; qBack.hidden=step===0;
    qBody.innerHTML='<h2>'+q.t+'</h2><div class="opts">'+q.o.map(function(o,i){
      var sw=o.sw?'<span class="sw" aria-hidden="true">'+o.sw.map(function(c){return '<i style="background:'+c+'"></i>'}).join('')+'</span>':'';
      return '<button class="opt" data-i="'+i+'">'+sw+'<span>'+o.l+'</span></button>';
    }).join('')+'</div>';
    $$('.opt',qBody).forEach(function(b){b.onclick=function(){var s=q.o[+b.dataset.i].s;score[s]=(score[s]||0)+1;hist.push(s);step++;render();qz.scrollIntoView({block:'start',behavior:reduce?'auto':'smooth'})}});
    var f=$('.opt',qBody); if(f&&step>0) f.focus({preventScroll:true});
  }
  var hist=[];
  qBack.onclick=function(){ if(!step) return; step--; var s=hist.pop(); score[s]--; render(); };
  function result(){
    var best=Object.keys(score).sort(function(a,b){return score[b]-score[a]})[0], r=Q.r[best];
    qNum.textContent='Sonucunuz'; qBack.hidden=true; qBar.style.width='100%'; store.set('nam-stil',best);
    qBody.innerHTML='<div class="res"><div class="res-im">'+r.img.map(function(m){return '<img src="'+m.s+'" alt="'+m.a+'" loading="lazy">'}).join('')+'</div>'+
      '<div><p class="kicker">Sizin tarzınız</p><h2>'+r.n+'</h2><p>'+r.d+'</p><ul>'+r.k.map(function(k){return '<li>'+k+'</li>'}).join('')+'</ul>'+
      '<div class="acts"><button class="btn fill" id="qSend">'+(C.wa?'Bu tarzla teklif alın':'Bu tarzla e-posta gönderin')+'</button><a class="btn ghost" href="'+(C.base||'/')+r.g+'">Benzer görselleri görün</a><button class="btn ghost" id="qAgain">Testi tekrarla</button></div></div></div>';
    $('#qSend').onclick=function(){send('Merhaba, sitenizdeki stil testinde sonucum "'+r.n+'" çıktı. Bu tarzda bir iç mimari projesi için görüşmek istiyorum.','Stil testi sonucum')};
    $('#qAgain').onclick=function(){step=0;score={};hist=[];render()};
  }
  render();
}

/* ---- Yapı maliyeti hesaplayıcı ---- */
var calc=$('#calc'), BM=window.BM;
if(calc&&BM){
  var tp=$('#cType'), ar=$('#cArea'), arR=$('#cAreaR'), kdv=$('#cKdv'), kr=$('#cKdvR');
  var fmt=function(n){return new Intl.NumberFormat('tr-TR',{maximumFractionDigits:0}).format(Math.round(n))+' TL'};
  function pick(){
    var t=BM.types[tp.value], a=+ar.value||0;
    if(t.byArea){ for(var i=0;i<t.byArea.length;i++){ if(a<t.byArea[i].max) return t.byArea[i].c; } }
    return t.c;
  }
  function run(){
    var a=Math.max(0,+ar.value||0), c=pick(), u=BM.cls[c], base=a*u, rate=Math.max(0,+kr.value||0)/100;
    $('#oCls').textContent=c+' sınıfı';
    $('#oUnit').textContent=fmt(u)+' / m²';
    $('#oArea').textContent=new Intl.NumberFormat('tr-TR').format(a)+' m²';
    $('#oBase').textContent=fmt(base);
    $('#oKdvRow').hidden=!kdv.checked; $('#oKdv').textContent=fmt(base*rate);
    $('#oTotal').textContent=fmt(kdv.checked?base*(1+rate):base);
    $('#oTotalLbl').textContent=kdv.checked?'KDV dahil yaklaşık maliyet':'KDV hariç yaklaşık maliyet';
    $('#oNote').textContent=BM.types[tp.value].n||'';
    store.set('nam-calc',{t:tp.value,a:a,k:kdv.checked,r:kr.value});
  }
  var sv=store.get('nam-calc',null);
  if(sv){ if(BM.types[sv.t]) tp.value=sv.t; ar.value=arR.value=sv.a||150; kdv.checked=!!sv.k; kr.value=sv.r||20; }
  kr.disabled=!kdv.checked;
  tp.onchange=run;
  ar.oninput=function(){arR.value=Math.min(+ar.value||0,+arR.max);run()};
  arR.oninput=function(){ar.value=arR.value;run()};
  kdv.onchange=function(){kr.disabled=!kdv.checked;run()};
  kr.oninput=run;
  $('#cSend').onclick=function(){
    send('Merhaba, sitenizdeki yapı maliyeti hesaplayıcısını kullandım.\n\nYapı türü: '+tp.options[tp.selectedIndex].text+'\nAlan: '+ar.value+' m²\nResmi birim maliyete göre: '+$('#oTotal').textContent+' ('+$('#oTotalLbl').textContent+')\n\nProjem için gerçek bir teklif almak istiyorum.','Yapı maliyeti hesabım');
  };
  run();
}

/* ---- Tadilat planlayıcı ---- */
var pl=$('#planner');
if(pl){
  var saved2=store.get('nam-plan',{}), rooms=$$('.room',pl), sum=$('#planSum'), emp=$('#planEmpty');
  function collect(){
    var out=[];
    rooms.forEach(function(r){
      var on=$('input[data-room]',r).checked; r.classList.toggle('on',on); if(!on) return;
      var w=$$('input[data-w]:checked',r).map(function(i){return i.value});
      var m=$('input[data-m]',r).value;
      out.push({n:r.dataset.name,w:w,m:m});
    });
    return out;
  }
  function draw(){
    var d=collect(), st={};
    rooms.forEach(function(r){ st[r.dataset.name]={on:$('input[data-room]',r).checked,w:$$('input[data-w]:checked',r).map(function(i){return i.value}),m:$('input[data-m]',r).value}; });
    st._t=$('#pTime').value; st._b=$('#pBudget').value; store.set('nam-plan',st);
    emp.hidden=d.length>0; sum.innerHTML=d.map(function(x){return '<li><b>'+x.n+(x.m?' · '+x.m+' m²':'')+'</b><span>'+(x.w.length?x.w.join(', '):'İşler henüz seçilmedi')+'</span></li>'}).join('');
    $('#planSend').disabled=!d.length;
  }
  rooms.forEach(function(r){
    var s=saved2[r.dataset.name];
    if(s){ $('input[data-room]',r).checked=s.on; $$('input[data-w]',r).forEach(function(i){i.checked=s.w.indexOf(i.value)>-1}); $('input[data-m]',r).value=s.m||''; }
  });
  if(saved2._t) $('#pTime').value=saved2._t; if(saved2._b) $('#pBudget').value=saved2._b;
  pl.addEventListener('change',draw); pl.addEventListener('input',draw);
  $('#planSend').onclick=function(){
    var d=collect(); if(!d.length) return;
    send('Merhaba, sitenizdeki tadilat planlayıcısıyla hazırladığım liste:\n\n'+d.map(function(x){return '• '+x.n+(x.m?' ('+x.m+' m²)':'')+': '+(x.w.join(', ')||'genel yenileme')}).join('\n')+'\n\nBaşlangıç: '+$('#pTime').value+'\nBütçe aralığı: '+$('#pBudget').value+'\n\nKeşif ve teklif için görüşmek istiyorum.','Tadilat planım');
  };
  $('#planReset').onclick=function(){ $$('input[type=checkbox]',pl).forEach(function(i){i.checked=false}); $$('input[data-m]',pl).forEach(function(i){i.value=''}); draw(); };
  draw();
}

/* ---- Ana sayfa proje sekmeleri ---- */
var pts=$$('.ptabs button');
if(pts.length){
  var pg=$$('.ptab-grid .svc');
  function showG(g){ pts.forEach(function(b){b.setAttribute('aria-selected',b.dataset.pt===g)}); pg.forEach(function(c){c.classList.toggle('hide',c.dataset.g!==g)}); }
  pts.forEach(function(b){b.onclick=function(){showG(b.dataset.pt)}});
  showG('Konut');
}

/* ---- Teklif sihirbazı ---- */
var wz=$('#wizard');
if(wz){
  var steps=$$('.wz-step',wz), total=6, cur=1, KEY='nam-teklif';
  var bar=$('#wzBar'), num=$('#wzNum'), back=$('#wzBack'), next=$('#wzNext'), err=$('#wzErr'), live=$('#wzLive');
  var LABELS={tur:'Proje',kapsam:'Destek',alan:'Alan',ilce:'Konum',durum:'Mekân',zaman:'Başlangıç',butce:'Bütçe',mesaj:'Not',ekler:'Ekler',ad:'Ad',tel:'Telefon',eposta:'E-posta',saat:'Uygun saat',tercih:'Dönüş tercihi'};
  var STEP_OF={tur:1,kapsam:2,alan:3,ilce:3,durum:3,zaman:4,butce:4,mesaj:5,ekler:5,ad:6,tel:6,eposta:6,saat:6,tercih:6};
  function data(){
    var d={};
    Object.keys(LABELS).forEach(function(n){
      var els=$$('[name="'+n+'"]',wz); if(!els.length) return;
      var t=els[0].type;
      if(t==='radio'){var c=els.filter(function(e){return e.checked})[0]; if(c) d[n]=c.value;}
      else if(t==='checkbox'){var v=els.filter(function(e){return e.checked}).map(function(e){return e.value}); if(v.length) d[n]=v.join(', ');}
      else if(els[0].value.trim()) d[n]=els[0].value.trim();
    });
    if(d.alan) d.alan=d.alan+' m²';
    var bt=$('#wzBudget'); if(d.butce==='Belirli bir bütçem var'&&bt.value.trim()) d.butce+=': '+bt.value.trim();
    return d;
  }
  function save(){ var raw={}; $$('input,select,textarea',wz).forEach(function(e){ if(!e.name) return; if(e.type==='radio'||e.type==='checkbox'){ if(e.checked)(raw[e.name]=raw[e.name]||[]).push(e.value);} else raw[e.name]=e.value; }); raw._s=cur; store.set(KEY,raw); }
  function load(){
    var raw=store.get(KEY,null); if(!raw) return false;
    $$('input,select,textarea',wz).forEach(function(e){ if(!(e.name in raw)) return; if(e.type==='radio'||e.type==='checkbox') e.checked=raw[e.name].indexOf(e.value)>-1; else e.value=raw[e.name]; });
    return raw._s||1;
  }
  function renderLive(){
    var d=data(), keys=['tur','kapsam','alan','ilce','zaman'];
    var items=keys.filter(function(k){return d[k]}).map(function(k){return '<li><span>'+LABELS[k]+'</span>'+esc(d[k])+'</li>'});
    live.innerHTML=items.join('')||'<li class="small">Seçimleriniz burada görünecek.</li>';
  }
  function esc(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
  function valid(n){
    var st=steps[n-1], req=st&&st.dataset.req; err.textContent='';
    if(req && !$('[name="'+req+'"]:checked',wz)){ err.textContent='Devam etmek için bir seçenek işaretleyin.'; return false; }
    if(n===6){
      var ad=$('#wzAd'), tel=$('#wzTel'), digits=tel.value.replace(/\D/g,'');
      if(!ad.value.trim()){ err.textContent='Adınızı yazın.'; ad.focus(); return false; }
      if(digits.length<10){ err.textContent='Size ulaşabilmemiz için telefon numaranızı eksiksiz yazın.'; tel.focus(); return false; }
      if(!$('#wzOnay').checked){ err.textContent='Devam etmek için onay kutusunu işaretleyin.'; return false; }
    }
    return true;
  }
  function go(n,focus){
    cur=n; steps.forEach(function(s){ s.hidden=+s.dataset.step!==n; });
    bar.style.width=(Math.min(n-1,total)/total*100)+'%';
    num.textContent = n<=total ? 'Adım '+n+' / '+total : (n===7?'Son kontrol':'Gönderildi');
    back.hidden = n===1 || n===8;
    next.hidden = n===8;
    next.textContent = n===7 ? (C.wa?'WhatsApp ile gönder':'E-posta ile gönder') : (n===6?'Özeti gör':'Devam');
    if(n===7) summary();
    err.textContent=''; save(); renderLive();
    if(focus!==false){ wz.scrollIntoView({block:'start',behavior:reduce?'auto':'smooth'}); var f=$('.wz-step:not([hidden]) input:not([type=hidden]),.wz-step:not([hidden]) h2',wz); if(f&&f.focus) f.focus({preventScroll:true}); }
  }
  function summary(){
    var d=data();
    $('#wzSum').innerHTML=Object.keys(LABELS).filter(function(k){return d[k]}).map(function(k){
      return '<dt>'+LABELS[k]+'</dt><dd>'+esc(d[k])+'</dd><dd class="e"><button type="button" class="link" data-go="'+STEP_OF[k]+'">Düzenle</button></dd>';
    }).join('');
    $$('#wzSum [data-go]').forEach(function(b){b.onclick=function(){go(+b.dataset.go)}});
  }
  function message(d){
    var order=['tur','kapsam','alan','ilce','durum','zaman','butce','ekler','saat','tercih'];
    var lines=order.filter(function(k){return d[k]}).map(function(k){return LABELS[k]+': '+d[k]});
    return 'Merhaba, web sitenizden teklif talebi gönderiyorum.\n\nAd: '+d.ad+'\nTelefon: '+d.tel+(d.eposta?'\nE-posta: '+d.eposta:'')+'\n\n'+lines.join('\n')+(d.mesaj?'\n\nNot: '+d.mesaj:'');
  }
  function submit(){
    var d=data(); d.tarih=new Date().toISOString(); d.sayfa=location.href;
    if(C.hook){ try{ fetch(C.hook,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain'},body:JSON.stringify(d)}); }catch(e){} }
    send(message(d),'Teklif talebi: '+(d.tur||''));
    $('#wzDoneTxt').textContent = (C.wa?'WhatsApp penceresi açıldı; mesajı göndermeniz yeterli.':'E-posta uygulamanız açıldı; mesajı göndermeniz yeterli.')+' Açılmadıysa aşağıdaki "Tekrar gönder" düğmesini kullanın.';
    go(8);
  }
  next.onclick=function(){ if(cur===7) return submit(); if(!valid(cur)) return; go(cur+1); };
  back.onclick=function(){ go(Math.max(1,cur-1)); };
  $('#wzResend').onclick=function(){ send(message(data()),'Teklif talebi'); };
  $('#wzReset').onclick=function(){ store.set(KEY,null); $$('input,textarea',wz).forEach(function(e){ if(e.type==='radio'||e.type==='checkbox') e.checked=false; else if(e.type!=='range') e.value=''; }); $('#wzIlce').value=''; $('#wzBudget').hidden=true; go(1); };
  $$('.wz-step[data-auto] input',wz).forEach(function(i){ i.addEventListener('change',function(){ var n=+i.closest('.wz-step').dataset.step; save(); renderLive(); setTimeout(function(){ if(cur===n) go(n+1); },220); }); });
  var ar=$('#wzArea'), arR=$('#wzAreaR');
  arR.oninput=function(){ ar.value=arR.value; };
  ar.oninput=function(){ if(ar.value) arR.value=Math.min(+ar.value,+arR.max); };
  $$('[name="butce"]',wz).forEach(function(r){ r.addEventListener('change',function(){ $('#wzBudget').hidden=r.value!=='Belirli bir bütçem var'||!r.checked; }); });
  wz.addEventListener('input',function(){save();renderLive()}); wz.addEventListener('change',function(){save();renderLive()});
  wz.addEventListener('keydown',function(e){ if(e.key==='Enter'&&e.target.tagName!=='TEXTAREA'&&e.target.tagName!=='BUTTON'){ e.preventDefault(); next.click(); } });
  var start=load()||1;
  var q=(location.search.match(/[?&]tur=([^&]+)/)||[])[1];
  if(q){ var r=$('[name="tur"][data-slug="'+decodeURIComponent(q)+'"]',wz); if(r){ r.checked=true; start=Math.max(start,2); } }
  var qi=(location.search.match(/[?&]ilce=([^&]+)/)||[])[1];
  if(qi){ var sel=$('#wzIlce'); qi=decodeURIComponent(qi); if([].some.call(sel.options,function(o){return o.value===qi})) sel.value=qi; }
  if($('[name="butce"]:checked',wz)) $('#wzBudget').hidden=$('[name="butce"]:checked',wz).value!=='Belirli bir bütçem var';
  if(start>7) start=7;
  go(start,false);
}

/* ---- Rehber: kategori + arama ---- */
var rg=$('#rbGrid');
if(rg){
  var rcards=$$('.post',rg), rcat='all', rs=$('#rbSearch'), re=$('#rbEmpty');
  var fold=function(t){return (t||'').toLocaleLowerCase('tr').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i')};
  function rf(){ var q=fold(rs.value.trim()), n=0;
    rcards.forEach(function(c){ var ok=(rcat==='all'||c.dataset.cat===rcat)&&(!q||fold(c.dataset.q).indexOf(q)>-1); c.classList.toggle('hide',!ok); if(ok)n++; });
    re.hidden=n>0; }
  var slugc=function(t){return fold(t).replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')};
  $$('[data-rc]').forEach(function(b){ b.onclick=function(){ rcat=b.dataset.rc; $$('[data-rc]').forEach(function(x){x.classList.toggle('on',x===b)}); history.replaceState(null,'',rcat==='all'?location.pathname:'#'+slugc(rcat)); rf(); }; });
  var h=location.hash.slice(1); if(h){ $$('[data-rc]').forEach(function(b){ if(b.dataset.rc!=='all'&&slugc(b.dataset.rc)===h) b.click(); }); }
  rs.addEventListener('input',rf);
}
/* ---- Sözlük arama ---- */
var gl=$('#glList');
if(gl){
  var gs=$('#glSearch'), ge=$('#glEmpty');
  var fold2=function(t){return (t||'').toLocaleLowerCase('tr').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i')};
  gs.addEventListener('input',function(){ var q=fold2(gs.value.trim()), n=0;
    $$('.gl-grp',gl).forEach(function(g){ var m=0; $$('.gt',g).forEach(function(t){ var ok=!q||fold2(t.dataset.q).indexOf(q)>-1; t.classList.toggle('hide',!ok); if(ok)m++; }); g.classList.toggle('hide',!m); n+=m; });
    ge.hidden=n>0; });
}
})();