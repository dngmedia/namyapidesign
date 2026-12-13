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
})();