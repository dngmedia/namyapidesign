#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nam Yapı Design — site üretici.
Bilgileri aşağıdaki SITE bloğundan değiştirip şu komutla siteyi yeniden üret:
    python3 build.py
Çıktı: bu dosyanın yanındaki klasör (index.html, hizmetler/, rehber/ ...)
"""
import os, json, html, shutil

# ======================= AYARLAR (sadece burayı değiştir) =======================
SITE = {
    "name": "Nam Yapı Design",
    "brand": "Nam Arch.",
    "domain": "https://namyapidesign.com",
    "city": "Bursa",                 # yerel SEO için şehir
    "phone": "+90 531 408 10 77",    # örn: "+90 532 000 00 00"  (boşsa sitede gizlenir)
    "whatsapp": "905314081077",      # örn: "905320000000"  (boşsa form e-postaya gider)
    "email": "info@namyapidesign.com",
    "address": "",                   # örn: "Fethiye Mah. ... No:1, Nilüfer/Bursa"
    "district": "",                  # örn: "Nilüfer"
    "instagram": "namyapidesign",
    "map_query": "",                 # örn: "Nam Yapı Design Nilüfer Bursa" (boşsa harita gizlenir)
    "updated": "2026-12-13",
    "lead_webhook": "",              # isteğe bağlı: Google Apps Script web app adresi (talepler tabloya da kaydedilir)
    "districts": ["Nilüfer","Osmangazi","Yıldırım","Mudanya","Gemlik","Gürsu","Kestel","İnegöl","Mustafakemalpaşa","Karacabey","Orhangazi","İznik","Bursa dışı"],
}
# ================================================================================

OUT = os.path.dirname(os.path.abspath(__file__))
D = SITE["domain"]; CITY = SITE["city"]; BR = SITE["brand"]; NM = SITE["name"]
esc = lambda s: html.escape(s, quote=True)

# ---------------- Görseller (Unsplash lisansı: ticari kullanım serbest) ----------------
P = {
 # dış cephe
 "e1":("1580587771525-78b9dba3b914","Beyaz ve ahşap cepheli modern müstakil ev","cephe"),
 "e2":("1613490493576-7fde63acd811","Havuzlu, beyaz beton cepheli modern villa","cephe"),
 "e3":("1628012209120-d9db7abf7eab","Beyaz beton cepheli modern konut","cephe"),
 "e4":("1706808849780-7a04fbac83ef","Havuz ve şezlonglu modern ev","cephe"),
 "e5":("1670589953882-b94c9cb380f5","Havuz önünde sade kütleli yapı","cephe"),
 "e6":("1758448756207-54505680d130","Geniş camlı, bahçeli modern ev","cephe"),
 "e7":("1783125127082-3fb6c1bccd72","Taş cepheli, büyük pencereli çağdaş konut","cephe"),
 "e8":("1515263487990-61b07816b324","Beton yapının alttan perspektifi","cephe"),
 "e9":("1721815693498-cc28507c0ba2","Balkonlu, bol pencereli iki katlı konut","cephe"),
 "e10":("1766603636700-e9d80473f40f","Büyük pencereli, çim bahçeli modern ev","cephe"),
 # salon
 "s1":("1618221195710-dd6b41faaea6","Beyaz ve ahşap tonlarında oturma odası","salon"),
 "s2":("1774199496664-a9690967be5a","Şömineli, geniş pencereli modern salon","salon"),
 "s3":("1583847268964-b28dc8f51f92","Büyük pencereli aydınlık salon","salon"),
 "s4":("1600210491892-03d54c0aaf87","Şömine yanında beyaz koltuk","salon"),
 "s5":("1598928506311-c55ded91a20c","Mermer şömineli, koyu ahşap raflı salon","salon"),
 "s6":("1616047006789-b7af5afb8c20","Taba deri köşe koltuklu salon","salon"),
 "s7":("1758565811176-ccd94357a844","Manzaralı, geniş camlı oturma alanı","salon"),
 "s8":("1618219908412-a29a1bb7b86e","Hasır konsol ve bitkilerle oturma alanı","salon"),
 "s9":("1564078516393-cf04bd966897","Pencere önünde gri şezlong","salon"),
 # mutfak
 "m1":("1600489000022-c2086d79f9d4","Beyaz ve ahşap mutfak dolapları","mutfak"),
 "m2":("1722605090433-41d1183a792d","Mermer tezgahlı beyaz mutfak","mutfak"),
 "m3":("1649083048597-d7b4f1e8a386","Orta adalı geniş mutfak","mutfak"),
 "m4":("1663811397261-916af74a9363","Siyah dolaplı modern mutfak","mutfak"),
 "m5":("1671197244266-73129c97c096","Mermer tezgahlı, bar tabureli mutfak","mutfak"),
 "m6":("1635321350281-e2a91ecffd00","Yemek masalı yemek alanı","mutfak"),
 "m7":("1668026694348-b73c5eb5e299","Bar ve adalı mutfak","mutfak"),
 "m8":("1628745277862-bc0b2d68c50c","Beyaz ve ahşap mutfak tezgahı","mutfak"),
 # banyo
 "b1":("1733426107854-ee00a25d72a7","Küvetli, geniş pencereli banyo","banyo"),
 "b2":("1600488999585-e4364713b90a","Beyaz lavabo ve armatür detayı","banyo"),
 "b3":("1642755622932-d1e0cb783dc5","Pencere kenarında siyah küvet","banyo"),
 "b4":("1742134131017-44d377a611b1","Özel aydınlatmalı modern banyo","banyo"),
 "b5":("1564540579594-0930edb6de43","Çift lavabolu, büyük aynalı banyo","banyo"),
 "b6":("1771681278369-e2a5480b8c29","Mermer detaylı, bitkili modern banyo","banyo"),
 "b7":("1754574741164-a41418029cfb","Modern armatürlü şık banyo","banyo"),
 # şantiye
 "c1":("1541888946425-d81bb19240f5","Şantiyede inşaat ekibi","santiye"),
 "c2":("1762146828422-50a8bd416d3c","Masaya serilmiş mimari çizimler","santiye"),
 "c3":("1587582423116-ec07293f0395","Yapı iskeletinde baretli usta","santiye"),
 "c4":("1508450859948-4e04fabaa4ea","İnşaat halindeki beton yapı","santiye"),
 "c5":("1504307651254-35680f356dfd","Şantiyede çalışan iki usta","santiye"),
 "c6":("1531834685032-c34bf0d84c77","Yapı üzerinde çalışan ekip","santiye"),
 "c7":("1536895058696-a69b1c7ba34f","Devam eden yapı iskeleti","santiye"),
}
from sectors import NEW_IMAGES, build_sectors, new_articles
from bolgeler import build_regions
from rehber_a import articles_a
from rehber_b import articles_b
from sozluk import GLOSSARY
P.update(NEW_IMAGES)
def U(k, w=1600, h=None):
    u = f"https://images.unsplash.com/photo-{P[k][0]}?auto=format&fit=crop&w={w}&q=72"
    return u + (f"&h={h}" if h else "")
def ALT(k): return P[k][1]
def IMG(k, sizes="100vw", eager=False, alt=None, cls=""):
    a = esc(alt or ALT(k))
    srcset = ", ".join(f"{U(k,w)} {w}w" for w in (600, 1000, 1600, 2200))
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{U(k,1600)}" srcset="{srcset}" sizes="{sizes}" alt="{a}" {lazy}{c}>'
OG = lambda k: U(k, 1200, 630)

# ---------------- Ortak parçalar ----------------
ICON_WA = '<svg width="28" height="28" viewBox="0 0 32 32" fill="#fff" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.3 3.4 14.8 14.8 0 0 0 5.7 5c2.1.9 2.9 1 4 .8.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5l-.6-.3z"/></svg>'
CHEV = '<svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 3.5l3 3 3-3"/></svg>'
ARW = lambda d: f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="{d}"/></svg>'

SERVICES_NAV = [
 ("/hizmetler/mimari-tasarim/","Mimari Tasarım","Villa, konut ve ticari yapı projeleri"),
 ("/hizmetler/ic-mimari/","İç Mimari","Mutfak, banyo, salon ve özel mobilya"),
 ("/hizmetler/insaat-anahtar-teslim/","İnşaat ve Anahtar Teslim","Kaba inşaattan teslime tek ekip"),
 ("/hizmetler/tadilat-renovasyon/","Tadilat ve Renovasyon","Daire, ofis ve mağaza yenileme"),
]
PROJ_NAV = [
 ("/projeler/anahtar-teslim-villa/","Anahtar Teslim Villa","Konut"),
 ("/projeler/daire-tadilati/","Daire Tadilatı","Konut"),
 ("/projeler/mutfak-tasarimi/","Mutfak Tasarımı","Konut"),
 ("/projeler/banyo-tasarimi/","Banyo Tasarımı","Konut"),
 ("/projeler/kafe-restoran/","Kafe ve Restoran","Ticari"),
 ("/projeler/magaza-showroom/","Mağaza ve Showroom","Ticari"),
 ("/projeler/ofis-tasarimi/","Ofis Tasarımı","Ticari"),
 ("/projeler/otel-butik-otel/","Otel ve Butik Otel","Ticari"),
 ("/projeler/klinik-salon/","Klinik ve Güzellik Salonu","Ticari"),
]
TOOLS_NAV = [
 ("/yapi-maliyeti-hesaplama/","Yapı Maliyeti Hesaplama","2026 resmi birim maliyetleriyle"),
 ("/stil-testi/","İç Mimari Stil Testi","5 soruda evinizin tarzı"),
 ("/tadilat-planlayici/","Tadilat Planlayıcı","Oda oda iş listenizi çıkarın"),
 ("/ilham-galerisi/","İlham Galerisi","Beğendiklerinizi panonuza ekleyin"),
]

LOGO_MARK = '<svg class="mk" viewBox="-2 -2 104 104" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M0 46.5V0H40.5M50.5 0H100V100H0V57"/><path d="M21.6 0V21"/><path d="M21.6 19.4L32.6 35.2H10.6Z" fill="currentColor" stroke="none"/><path stroke-linejoin="round" d="M14.2 92.6V67.3L28.3 92.6V67.3M37.2 92.6L47.4 67.3L57.6 92.6M41.2 82.8H53.6M64.8 92.6V67.3L76.1 83.4L87.3 67.3V92.6"/></svg>'
LOGO_HTML = LOGO_MARK + '<span class="lt"><b>NAM ARCH.</b><small lang="en">DESIGN • ARCHITECTURE</small></span>'

def header(path):
    def on(p): return ' class="on" aria-current="page"' if path.startswith(p) else ""
    svc_on = " on" if path.startswith("/hizmetler/") else ""
    tool_on = " on" if any(path.startswith(t[0]) for t in TOOLS_NAV[:3]) else ""
    dd = lambda items: "".join(f'<a href="{u}">{n}<small>{s}</small></a>' for u,n,s in items)
    proj_on = " on" if path.startswith("/projeler/") else ""
    pk = "".join(f'<a href="{u}">{n}</a>' for u,n,g in PROJ_NAV if g=="Konut")
    pt = "".join(f'<a href="{u}">{n}</a>' for u,n,g in PROJ_NAV if g=="Ticari")
    return f'''<a class="skip" href="#main">İçeriğe geç</a>
<header class="hdr">
  <div class="wrap">
    <a href="/" class="logo" aria-label="{BR} ana sayfa">{LOGO_HTML}</a>
    <nav class="nav" id="nav" aria-label="Ana menü">
      <div class="dd{svc_on}"><button aria-expanded="false" aria-controls="dd1">Hizmetler {CHEV}</button><div class="dd-m" id="dd1"><a href="/hizmetler/">Tüm hizmetler<small>Fikirden teslime ne yapıyoruz</small></a>{dd(SERVICES_NAV)}</div></div>
      <div class="dd dd-wide{proj_on}"><button aria-expanded="false" aria-controls="dd3">Projeler {CHEV}</button><div class="dd-m" id="dd3"><div><b class="dd-h">Konut</b>{pk}</div><div><b class="dd-h">Ticari mekânlar</b>{pt}</div><a class="dd-all" href="/projeler/">Tüm proje türleri</a></div></div>
      <a href="/ilham-galerisi/"{on("/ilham-galerisi/")}>İlham</a>
      <div class="dd{tool_on}"><button aria-expanded="false" aria-controls="dd2">Araçlar {CHEV}</button><div class="dd-m" id="dd2">{dd(TOOLS_NAV[:3])}</div></div>
      <a href="/rehber/"{on("/rehber/")}>Rehber</a>
      <a href="/teklif-al/" class="cta">Teklif alın</a>
    </nav>
    <button class="burger" aria-label="Menüyü aç" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>'''

def footer():
    ph = f'<a class="l" href="tel:{SITE["phone"].replace(" ","")}">{SITE["phone"]}</a>' if SITE["phone"] else ""
    ad = f'<p>{esc(SITE["address"])}</p>' if SITE["address"] else f'<p>{CITY}</p>'
    lk = lambda items: "".join(f'<a href="{u}">{n}</a>' for u,n,_ in items)
    return f'''<footer>
  <div class="wrap">
    <div class="fgrid">
      <div>
        <a href="/" class="logo" aria-label="{BR} ana sayfa">{LOGO_HTML}</a>
        <p class="about">{NM}; {CITY} merkezli mimarlık ve uygulama ofisi. Evlerden kafelere, mağazalardan otellere; fikirden anahtar teslime tek ekip.</p>
      </div>
      <div><h3>Hizmetler</h3><nav aria-label="Hizmetler">{lk(SERVICES_NAV)}<a href="/hakkimizda/">Hakkımızda</a></nav></div>
      <div><h3>Projeler</h3><nav aria-label="Proje türleri">{lk(PROJ_NAV)}</nav></div>
      <div><h3>Keşfedin</h3><nav aria-label="Araçlar ve rehber">{lk(TOOLS_NAV)}<a href="/rehber/">Rehber</a><a href="/rehber/sozluk/">Mimarlık sözlüğü</a><a href="/sss/">Sık sorulan sorular</a></nav></div>
      <div><h3>İletişim</h3>{ph}<a class="l" href="mailto:{SITE["email"]}">{SITE["email"]}</a>{ad}<a class="l" href="https://www.instagram.com/{SITE["instagram"]}/" target="_blank" rel="noopener">Instagram @{SITE["instagram"]}</a></div>
    </div>
    <div class="fareas"><b>Hizmet bölgeleri</b>{"".join(f'<a href="/bolgeler/{r["slug"]}/">{r["name"]}</a>' for r in REGIONS)}<a href="/bolgeler/">Tüm bölgeler</a></div>
    <div class="fbot"><p>© <span id="yr">2026</span> {NM}. Tüm hakları saklıdır.</p><p><a href="/hakkimizda/">Hakkımızda</a> &nbsp; <a href="/iletisim/">İletişim</a></p></div>
    <p class="fcred"><a href="https://dijitalduran.com" target="_blank" rel="noopener" title="Dijital Duran · Bursa web tasarım ve dijital ajans">Bu site <b><i aria-hidden="true"></i>Dijital Duran</b> tarafından tasarlanıp geliştirildi.</a></p>
  </div>
</footer>
<a class="wa" href="/iletisim/" target="_blank" rel="noopener" aria-label="WhatsApp ile yazın">{ICON_WA}</a>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Görsel önizleme">
  <img id="lbImg" alt="">
  <p class="lb-cap" id="lbCap"></p>
  <button class="x" id="lbX" aria-label="Kapat">{ARW("M5 5l14 14M19 5L5 19")}</button>
  <button class="pv" id="lbP" aria-label="Önceki">{ARW("M15 5l-7 7 7 7")}</button>
  <button class="nx" id="lbN" aria-label="Sonraki">{ARW("M9 5l7 7-7 7")}</button>
</div>'''

def org():
    o = {"@type":"GeneralContractor","@id":D+"/#org","name":NM,"alternateName":BR,"url":D+"/",
         "description":f"{CITY} merkezli mimari tasarım, iç mimari, inşaat ve tadilat ofisi.",
         "image":OG("e2"),"email":SITE["email"],"sameAs":[f"https://www.instagram.com/{SITE['instagram']}/"],"logo":D+"/assets/logo-512.png",
         "areaServed":{"@type":"City","name":CITY},
         "address":{"@type":"PostalAddress","addressLocality":SITE["district"] or CITY,"addressRegion":CITY,"addressCountry":"TR"},
         "knowsAbout":["Mimari tasarım","İç mimari","Anahtar teslim inşaat","Tadilat","Renovasyon"]}
    if SITE["address"]: o["address"]["streetAddress"]=SITE["address"]
    if SITE["phone"]: o["telephone"]=SITE["phone"]
    return o
def crumbs_ld(cr):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":D+u} for i,(n,u) in enumerate(cr)]}
def crumbs_html(cr):
    parts=[]
    for i,(n,u) in enumerate(cr):
        if i==len(cr)-1: parts.append(f'<span aria-current="page">{n}</span>')
        else: parts.append(f'<a href="{u}">{n}</a><span aria-hidden="true">/</span>')
    return f'<nav class="crumbs" aria-label="Sayfa yolu">{"".join(parts)}</nav>'
def faq_ld(items):
    return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(a.replace("<p>","").replace("</p>"," ")).strip()}} for q,a in items]}
def faq_html(items):
    return '<div class="faq">'+"".join(f'<details><summary>{q}</summary><div>{a if a.startswith("<p>") else "<p>"+a+"</p>"}</div></details>' for q,a in items)+'</div>'

PAGES = []
def page(path, title, desc, main, crumbs=None, ld=None, og="e2", home=False, head_extra="", foot_extra="", ptype="WebPage"):
    url = D + path
    graph = [{"@type":"WebSite","@id":D+"/#site","url":D+"/","name":NM,"alternateName":BR,"inLanguage":"tr-TR","publisher":{"@id":D+"/#org"}},
             org(),
             {"@type":ptype,"@id":url+"#page","url":url,"name":title,"description":desc,"isPartOf":{"@id":D+"/#site"},"inLanguage":"tr-TR",
              "primaryImageOfPage":{"@type":"ImageObject","url":OG(og)},"dateModified":SITE["updated"]}]
    if crumbs: graph.append(crumbs_ld(crumbs))
    if ld: graph += ld
    cfg = json.dumps({"wa":SITE["whatsapp"],"email":SITE["email"],"hook":SITE["lead_webhook"]})
    doc = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#191A18">
<meta name="author" content="{NM}">
<meta property="og:type" content="{'article' if ptype=='Article' else 'website'}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{NM}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{esc(OG(og))}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(ALT(og))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(OG(og))}">
<meta name="geo.region" content="TR-16"><meta name="geo.placename" content="{CITY}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=9">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script>
<script>window.NAM={cfg};</script>
{head_extra}
</head>
<body class="{'home' if home else 'sub'}">
{header(path)}
<main id="main">
{main}
</main>
{footer()}
{foot_extra}
<script src="/assets/site.js?v=7" defer></script>
</body>
</html>'''
    PAGES.append(path)
    # Göreli bağlantılar: site hem alt klasörde (github.io/repo/) hem domainde çalışsın
    depth = len([x for x in path.strip("/").split("/") if x])
    pre = "../"*depth if depth else "./"
    doc = doc.replace('href="/', 'href="'+pre).replace('src="/', 'src="'+pre)
    doc = doc.replace('window.NAM={', 'window.NAM={"base":"'+pre+'",',1)
    fp = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT,"index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp,"w",encoding="utf-8") as f: f.write(doc)

def ph(h1, lead, cr, img=None):
    im = IMG(img, eager=True) if img else ""
    return f'<section class="ph{" img" if img else ""}">{im}<div class="wrap">{crumbs_html(cr)}<h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

def cta_band(h="Projenizi birlikte planlayalım", sub_btn=("/yapi-maliyeti-hesaplama/","Maliyetinizi hesaplayın")):
    return f'''<section class="cta-band"><div class="wrap"><h2>{h}</h2><div class="acts"><a class="btn fill" href="/teklif-al/">Teklif alın</a><a class="btn ghost" href="{sub_btn[0]}">{sub_btn[1]}</a></div></div></section>'''

# ================================================================
# HİZMETLER
# ================================================================
SERVICES = [
 dict(slug="mimari-tasarim", name="Mimari Tasarım", img=["e2","e7","c2","e6"],
  title=f"Mimari Proje ve Tasarım {CITY} | Villa, Konut, Ticari Yapı | {BR}",
  desc=f"{CITY} mimari proje hizmeti: villa, müstakil ev, apartman ve ticari yapılar için konsept, avan ve uygulama projesi, 3D görselleştirme ve ruhsat süreci.",
  h1="Arsanızdan en iyi yapıyı çıkaran mimari projeler",
  lead="Villa, müstakil ev, apartman ve ticari yapılar için konseptten uygulama projesine kadar tüm mimari tasarım sürecini yürütüyoruz.",
  intro=["İyi bir yapı, arsanın ne izin verdiğini ve sizin neye ihtiyaç duyduğunuzu aynı anda okuyabilmekle başlar. İmar koşullarını, güneş ve manzara yönünü, eğimi ve komşu yapıları birlikte değerlendirerek her metrekaresi işe yarayan bir plan kuruyoruz.",
         "Tasarım sürecinde sizi yalnızca çizimlerle baş başa bırakmıyoruz. Her aşamayı 3D görsellerle gösteriyor, kararları yapı henüz kâğıt üzerindeyken birlikte veriyoruz. Böylece şantiyede değişiklik yapmak zorunda kalmıyor, zamandan ve bütçeden tasarruf ediyorsunuz.",
         "Projeyi çizen ekip, uygulamada da sahada olduğu için tasarımda verilen her söz yapıya aynı şekilde yansır."],
  feats=[("Konsept tasarım","Arsa analizi, ihtiyaç programı ve ilk kütle çalışmalarıyla yapının karakterini belirliyoruz."),
         ("Avan proje","Plan, kesit ve görünüşleri netleştirip yapının ana kararlarını sizinle birlikte sabitliyoruz."),
         ("Uygulama projesi","Ruhsata ve şantiyeye esas, ölçülü ve detaylı mimari çizimleri hazırlıyoruz."),
         ("3D görselleştirme","İç ve dış mekânları gerçeğe yakın görsellerle yapılmadan önce görmenizi sağlıyoruz."),
         ("Disiplinler arası koordinasyon","Statik, mekanik ve elektrik projelerinin mimari projeyle uyumunu takip ediyoruz."),
         ("Ruhsat sürecinde destek","Proje dosyasının hazırlanması ve onay sürecinin takibinde yanınızda oluyoruz.")],
  steps=[("Arsa ve ihtiyaç analizi","İmar durumunu, arsanın özelliklerini ve yaşam beklentilerinizi birlikte değerlendiriyoruz."),
         ("Konsept ve avan proje","Alternatif çözümleri 3D olarak sunuyor, seçilen yönü avan projeye dönüştürüyoruz."),
         ("Uygulama projesi","Ölçülü çizimleri ve detayları hazırlayıp diğer disiplinlerle koordine ediyoruz."),
         ("Şantiyede takip","Uygulama sırasında projenin doğru okunduğunu yerinde kontrol ediyoruz.")],
  faq=[("Mimari proje ne kadar sürede hazırlanır?","Süre; yapının büyüklüğüne, karar süreçlerinin hızına ve belediye onaylarına göre değişir. İlk görüşmeden sonra size aşamaları ve tarihleri gösteren yazılı bir takvim veriyoruz."),
       ("Mimari proje bedeli nasıl belirlenir?","Mimarlık hizmet bedellerinin hesabında Çevre, Şehircilik ve İklim Değişikliği Bakanlığının her yıl yayımladığı yapı yaklaşık birim maliyetleri esas alınır. Yapınızın yaklaşık maliyetini <a href=\"/yapi-maliyeti-hesaplama/\">hesaplayıcımızla</a> görebilir, net teklif için bize ulaşabilirsiniz."),
       ("Arsam henüz yok, yine de görüşebilir miyiz?","Evet. Arsa seçmeden önce imar durumunu ve yapılaşma koşullarını birlikte değerlendirmek, yanlış bir yatırımın önüne geçmenin en iyi yoludur."),
       ("Projede sonradan değişiklik yapabilir miyim?","Avan proje aşamasına kadar değişiklikler sürecin doğal parçasıdır. Uygulama projesi onaylandıktan sonraki değişiklikler süre ve maliyeti etkileyebileceği için kararları erken netleştirmeyi öneriyoruz.")],
  related=["mimari-proje-asamalari","ev-yaptirmadan-once-sorulacak-sorular"]),
 dict(slug="ic-mimari", name="İç Mimari", img=["s2","m2","b4","s5"],
  title=f"İç Mimari {CITY} | Mutfak, Banyo, Salon Tasarımı | {BR}",
  desc=f"{CITY} iç mimarlık hizmeti: mekân planlama, mutfak ve banyo tasarımı, özel mobilya, aydınlatma ve malzeme seçimi. 3D görselleştirme ile uygulamadan önce görün.",
  h1="Size benzeyen, her gün kullanılacak iç mekânlar",
  lead="Salon, mutfak, banyo ve yatak odalarını işlevi ve estetiği birlikte düşünerek tasarlıyor, uygulamasını da biz yapıyoruz.",
  intro=["İç mimari, bir evin nasıl göründüğünden çok nasıl yaşandığıyla ilgilidir. Sabah rutininizden misafir ağırlama alışkanlığınıza kadar gününüzü dinliyor, mekânı bu düzene göre kuruyoruz.",
         "Malzeme, renk ve aydınlatma kararlarını tek tek değil bir bütün olarak veriyoruz. Mutfak tezgahının taşı ile salondaki ahşabın, banyonun armatürü ile koridorun aydınlatmasının birbirini tamamlaması bu yüzden tesadüf değildir.",
         "Tüm kararları 3D görsellerle önceden gösteriyor, ardından ölçüye özel mobilya ve uygulama detaylarını kendi ekiplerimizle hayata geçiriyoruz."],
  feats=[("Mekân planlaması","Duvar, kapı ve mobilya yerleşimini kullanım alışkanlıklarınıza göre yeniden kurguluyoruz."),
         ("Mutfak tasarımı","Çalışma üçgeni, depolama ve tezgah düzenini günlük kullanıma göre planlıyoruz."),
         ("Banyo tasarımı","Küçük metrekarelerde bile ferah, kolay temizlenen ve dayanıklı banyolar tasarlıyoruz."),
         ("Özel mobilya","Gardırop, TV ünitesi, vestiyer ve kitaplıkları ölçüye özel tasarlayıp ürettiriyoruz."),
         ("Aydınlatma tasarımı","Genel, görev ve vurgu aydınlatmasını katmanlı bir kurguyla planlıyoruz."),
         ("Malzeme ve renk seçimi","Zemin, duvar, tezgah ve kumaş seçimlerinde numunelerle birlikte karar veriyoruz.")],
  steps=[("Keşif ve ölçü","Mekânı yerinde inceliyor, rölevesini alıyor ve beklentilerinizi dinliyoruz."),
         ("Konsept ve moodboard","Renk, doku ve stil yönünü örnek görseller ve malzemelerle belirliyoruz."),
         ("3D ve teknik çizim","Onaylanan konsepti 3D görsellere ve uygulama çizimlerine dönüştürüyoruz."),
         ("Uygulama ve yerleşim","Ustalık işlerinden mobilya montajına kadar uygulamayı yönetip teslim ediyoruz.")],
  faq=[("Sadece tasarım hizmeti alabilir miyim?","Evet. Yalnızca proje ve 3D görselleştirme hizmeti alıp uygulamayı kendiniz yaptırabilirsiniz. Yine de uygulamayı da üstlendiğimizde tasarım ile sonuç arasındaki farkın en aza indiğini görüyoruz."),
       ("Hangi tarzın bana uygun olduğunu bilmiyorum.","Bu çok normal. Başlangıç için <a href=\"/stil-testi/\">stil testimizi</a> çözebilir, <a href=\"/ilham-galerisi/\">ilham galerisinden</a> beğendiğiniz görselleri panonuza ekleyip bize gönderebilirsiniz."),
       ("Mevcut mobilyalarımı kullanabilir miyiz?","Elbette. Sevdiğiniz ve iyi durumdaki parçaları tasarıma dahil ediyor, yeni alınacakları onlarla uyumlu seçiyoruz."),
       ("Kiracıyım, iç mimari hizmetinden yararlanabilir miyim?","Kalıcı müdahale gerektirmeyen mobilya, aydınlatma, tekstil ve renk düzenlemeleriyle kiralık evlerde de büyük fark yaratmak mümkün.")],
  related=["ic-mimari-stilleri-rehberi","tadilat-oncesi-kontrol-listesi"]),
 dict(slug="insaat-anahtar-teslim", name="İnşaat ve Anahtar Teslim", img=["c4","c3","c7","c1"],
  title=f"Anahtar Teslim İnşaat {CITY} | Villa ve Konut Yapımı | {BR}",
  desc=f"{CITY} anahtar teslim inşaat: kaba ve ince inşaat, mekanik ve elektrik tesisatı, cephe ve yalıtım. Yazılı iş programı ve tek muhatapla yapı yönetimi.",
  h1="Söz verilen tarihte, söz verilen kalitede teslim",
  lead="Kaba inşaattan ince işçiliğe kadar tüm süreci planlı bir iş programıyla yönetiyor, yapıyı kullanıma hazır teslim ediyoruz.",
  intro=["Anahtar teslim yapı, onlarca farklı ekibin doğru sırayla ve doğru zamanda sahada olması demektir. Bu koordinasyonu üstleniyor, size tek bir muhatap ve tek bir takvim bırakıyoruz.",
         "Her işe başlamadan önce yazılı bir iş programı ve kalem kalem ayrılmış bir teklif hazırlıyoruz. Süreç boyunca şantiyeden düzenli fotoğraf ve ilerleme bilgisi paylaşıyoruz; yapınızın hangi aşamada olduğunu her zaman biliyorsunuz.",
         "Projeyi çizen ekibin sahada olması, çizimlerde düşünülen detayların uygulamada kaybolmamasını sağlar."],
  feats=[("Kaba inşaat","Temel, betonarme taşıyıcı sistem, duvar ve çatı imalatlarını projeye uygun yürütüyoruz."),
         ("İnce işler","Sıva, şap, seramik, parke, boya ve doğrama işlerini planlı sırayla tamamlıyoruz."),
         ("Mekanik tesisat","Sıhhi tesisat, ısıtma, soğutma ve havalandırma sistemlerini koordine ediyoruz."),
         ("Elektrik tesisatı","Güç, aydınlatma ve zayıf akım altyapısını projeye uygun kuruyoruz."),
         ("Cephe ve yalıtım","Isı, su ve ses yalıtımını, cephe kaplamalarıyla birlikte uyguluyoruz."),
         ("Şantiye yönetimi","İş programı, malzeme tedariki ve ekip koordinasyonunu tek elden yönetiyoruz.")],
  steps=[("Keşif ve metraj","Projeyi ve sahayı inceliyor, imalat kalemlerini çıkarıyoruz."),
         ("Teklif ve sözleşme","Kalem kalem teklif, iş programı ve ödeme planını yazılı hale getiriyoruz."),
         ("Yapım","Ekipleri sırasıyla sahaya alıyor, ilerlemeyi düzenli olarak raporluyoruz."),
         ("Teslim","Eksik listesi kontrolüyle yapıyı temizlenmiş ve kullanıma hazır teslim ediyoruz.")],
  faq=[("Anahtar teslim fiyata neler dahildir?","Kapsam projeye göre sözleşmede kalem kalem yazılır. Genellikle kaba ve ince inşaat, tesisatlar ve yüzey kaplamaları dahildir; arsa bedeli, peyzaj ve bina dışı altyapı ayrıca değerlendirilir."),
       ("Yaklaşık maliyeti önceden görebilir miyim?","Evet. <a href=\"/yapi-maliyeti-hesaplama/\">Yapı maliyeti hesaplayıcımız</a> 2026 yılı resmi birim maliyetleriyle bir başlangıç fikri verir. Net rakam, projeniz ve malzeme seçimleriniz üzerinden hazırlanan teklifle ortaya çıkar."),
       ("Süreci nasıl takip edeceğim?","Şantiyeden düzenli fotoğraf ve ilerleme özeti paylaşıyor, önemli aşamalarda sizi sahaya davet ediyoruz."),
       ("Ödemeler nasıl yapılır?","Ödemeler, sözleşmede tanımlanan iş aşamalarına bağlı olarak planlanır. Böylece ödediğiniz tutar ile sahada tamamlanan iş arasında denge korunur.")],
  related=["ev-yaptirmadan-once-sorulacak-sorular","mimari-proje-asamalari"]),
 dict(slug="tadilat-renovasyon", name="Tadilat ve Renovasyon", img=["m5","b6","s3","c5"],
  title=f"Tadilat ve Renovasyon {CITY} | Komple Daire, Mutfak, Banyo | {BR}",
  desc=f"{CITY} tadilat ve renovasyon: komple daire tadilatı, mutfak ve banyo yenileme, tesisat, zemin ve duvar işleri, ofis ve mağaza dönüşümü. Planlı, temiz teslim.",
  h1="Taşınmadan, yepyeni bir ev",
  lead="Evinizi ya da iş yerinizi baştan ele alıyor; tesisattan yüzey kaplamalarına kadar tüm tadilatı tek elden yürütüyoruz.",
  intro=["Tadilatın en zor tarafı belirsizliktir: ne kadar sürecek, ne kadar tutacak, kaç usta gelip gidecek? Biz bu soruları işe başlamadan cevaplıyoruz. Keşif sonrası yazılı bir kapsam, takvim ve teklif sunuyoruz.",
         "Duvarın arkasında kalan tesisatı, zemin altındaki yalıtımı da işin parçası olarak görüyoruz. Göze görünen yüzeyleri yenilerken yıllar sonra sorun çıkaracak noktaları da elden geçiriyoruz.",
         "İşe başlamadan önce <a href=\"/tadilat-planlayici/\">tadilat planlayıcımızla</a> oda oda iş listenizi çıkarabilir, <a href=\"/rehber/tadilat-oncesi-kontrol-listesi/\">kontrol listemizle</a> hazırlığınızı tamamlayabilirsiniz."],
  feats=[("Komple daire tadilatı","Tesisattan boyaya kadar tüm daireyi tek bir planla yeniliyoruz."),
         ("Mutfak yenileme","Dolap, tezgah, armatür ve aydınlatmayı yeni yerleşimle birlikte ele alıyoruz."),
         ("Banyo yenileme","Su yalıtımından seramik ve vitrifiyeye kadar banyoyu baştan yapıyoruz."),
         ("Tesisat yenileme","Eskiyen elektrik ve su tesisatını, yüzeyler kapanmadan yeniliyoruz."),
         ("Zemin ve duvar","Parke, seramik, alçı, boya ve duvar kaplamalarını uyguluyoruz."),
         ("Ofis ve mağaza","Ticari mekânları kısa sürede ve iş akışını en az etkileyecek planla dönüştürüyoruz.")],
  steps=[("Keşif","Mekânı yerinde inceliyor, mevcut tesisat ve yüzeylerin durumunu tespit ediyoruz."),
         ("Tasarım ve teklif","İhtiyaçlara göre çözümü 3D gösteriyor, kalem kalem teklif ve takvim sunuyoruz."),
         ("Uygulama","Ekipleri planlı sırayla çalıştırıyor, ortak alanları koruma altına alıyoruz."),
         ("Temiz teslim","Eksik kontrolü ve ince temizlikle mekânı kullanıma hazır teslim ediyoruz.")],
  faq=[("Tadilat sırasında evde kalabilir miyim?","Kapsama göre değişir. Tek oda veya banyo yenilemelerinde çoğu zaman evde kalınabilir; komple tadilatlarda toz, gürültü ve tesisat kesintileri nedeniyle geçici olarak başka bir yerde kalmanızı öneriyoruz."),
       ("Komple tadilat ne kadar sürer?","Süre; metrekareye, işlerin kapsamına ve malzeme tedarik sürelerine bağlıdır. Keşif sonrası size yazılı bir iş programı veriyoruz."),
       ("Apartmanda tadilat için nelere dikkat etmeliyim?","Apartman yönetimine önceden bilgi vermek, çalışma saatlerine uymak ve ortak alanları korumak gerekir. Kolon, kiriş ve perde duvar gibi taşıyıcı elemanlara kesinlikle müdahale edilmemelidir."),
       ("Malzemeyi kendim alabilir miyim?","Evet, dilerseniz belirli kalemlerin malzemesini kendiniz temin edebilirsiniz. Bu durumda doğru miktar ve teslim zamanı için birlikte bir liste hazırlıyoruz.")],
  related=["tadilat-oncesi-kontrol-listesi","ic-mimari-stilleri-rehberi"]),
]

# ================================================================
# REHBER YAZILARI
# ================================================================
CHECK = [
 ("Tasarım ve kararlar",[
   "Tadilattan beklentilerimi (daha ferah, daha çok depolama, daha kolay temizlik vb.) yazdım",
   "Hangi odaların yenileneceğine ve hangilerinin dokunulmadan kalacağına karar verdim",
   "Beğendiğim örnek görselleri bir panoda topladım",
   "Mutfak ve banyoda yerleşimin değişip değişmeyeceğini netleştirdim",
   "Kalacak mobilyaların ölçülerini aldım",
   "Renk ve malzeme tercihlerimi kabaca belirledim"]),
 ("Bütçe ve sözleşme",[
   "Toplam bütçemi ve beklenmedik işler için ayıracağım payı belirledim",
   "En az bir firmadan kalem kalem ayrılmış yazılı teklif aldım",
   "Teklife nelerin dahil, nelerin hariç olduğunu tek tek okudum",
   "Ödeme planının iş aşamalarına bağlı olduğundan emin oldum",
   "Başlangıç ve bitiş tarihini yazılı hale getirdim",
   "Malzemeyi kimin alacağını (firma mı, ben mi) netleştirdim"]),
 ("Teknik ve bina",[
   "Elektrik ve su tesisatının yaşını ve durumunu kontrol ettirdim",
   "Taşıyıcı elemanlara (kolon, kiriş, perde) müdahale edilmeyeceğini teyit ettim",
   "Islak hacimlerde su yalıtımının yenileneceğini konuştum",
   "Priz, anahtar ve aydınlatma noktalarının yerlerini planladım",
   "Kombi, klima ve beyaz eşya yerlerini netleştirdim",
   "Apartman yönetimine bilgi verdim ve çalışma saatlerini öğrendim"]),
 ("Yaşam düzeni",[
   "Tadilat süresince nerede kalacağıma karar verdim",
   "Kırılacak ve değerli eşyaları paketleyip güvenli yere kaldırdım",
   "Evcil hayvanlar ve çocuklar için geçici bir düzen planladım",
   "Komşulara tadilat tarihleri hakkında bilgi verdim",
   "Teslimde kontrol edeceğim eksik listesini hazırladım",
   "Teslim sonrası temizliğin kimde olduğunu netleştirdim"]),
]
def check_html():
    out=[]; k=0
    for g,items in CHECK:
        gid = g.lower().replace(" ","-").replace("ı","i").replace("ş","s").replace("ğ","g").replace("ü","u").replace("ö","o").replace("ç","c")
        lis=[]
        for it in items:
            k+=1; lis.append(f'<li><label><input type="checkbox" data-k="k{k}"><span>{it}</span></label></li>')
        out.append(f'<h2 id="{gid}">{g}</h2><ul class="check">{"".join(lis)}</ul>')
    return "".join(out)

ARTICLES = [
 dict(slug="ev-yaptirmadan-once-sorulacak-sorular", img="e6", cat="Yeni yapı", mins=7,
  title="Ev Yaptırmadan Önce Kendinize Sormanız Gereken 10 Soru",
  desc="Müstakil ev veya villa yaptırmayı düşünüyorsanız; arsa, bütçe, takvim, yaşam düzeni ve ekip seçimiyle ilgili cevaplamanız gereken 10 temel soru.",
  lead="Hayalinizdeki evin ilk adımı çizim değil, doğru sorulardır. Bu on soruyu cevapladığınızda mimarınızla çok daha verimli bir ilk görüşme yaparsınız.",
  body=[("arsa","Arsa ve imar",[
    "<h3>1. Arsamın imar durumu neye izin veriyor?</h3><p>Bir arsada ne kadar büyük ve kaç katlı bir yapı yapabileceğinizi imar durumu belirler. Taban alanı, emsal, çekme mesafeleri ve kat sınırı öğrenilmeden yapılan her tasarım, sonradan değişmek zorunda kalabilir. İmar durumu belgesini ilgili belediyeden alabilir, mimarınızla birlikte yorumlayabilirsiniz.</p>",
    "<h3>2. Arsanın eğimi, yönü ve zemini nasıl?</h3><p>Eğimli bir arsa bodrum katı avantaja çevirebilir; güney cephe kışın ısınma giderlerini düşürür; zemin yapısı ise temel çözümünü ve dolayısıyla maliyeti doğrudan etkiler. Bu yüzden zemin etüdü sonuçları tasarımın en başında masada olmalıdır.</p>",
    "<h3>3. Çevremde neler var, ileride neler olacak?</h3><p>Komşu parsellerin yapılaşma hakları, manzaranın kalıcı olup olmadığı ve yola göre konum, pencerelerin ve yaşam alanlarının nereye bakacağını belirler.</p>"]),
   ("butce","Bütçe ve takvim",[
    "<h3>4. Toplam bütçem ne kadar ve buna neler dahil?</h3><p>İnşaat maliyeti, proje ve mühendislik bedelleri, harçlar, peyzaj, mobilya ve beklenmedik giderler ayrı kalemlerdir. Başlangıç için <a href=\"/yapi-maliyeti-hesaplama/\">yapı maliyeti hesaplayıcımız</a> resmi birim maliyetlerle kaba bir çerçeve çizmenize yardım eder.</p>",
    "<h3>5. Ne zaman taşınmak istiyorum?</h3><p>Proje, onay ve yapım süreçleri art arda gelir. Hedef taşınma tarihinden geriye doğru bir takvim çıkarmak, gerçekçi beklentiler oluşturmanın en kolay yoludur.</p>",
    "<h3>6. Ödemeleri nasıl planlayacağım?</h3><p>Ödemelerin iş aşamalarına bağlanması hem sizi hem yükleniciyi korur. Kredi kullanacaksanız bankanın ekspertiz ve ödeme takvimini de hesaba katın.</p>"]),
   ("yasam","Yaşam ve tasarım",[
    "<h3>7. Evde bir günüm nasıl geçiyor?</h3><p>Kaç kişi yaşayacak, evden çalışan var mı, misafir sık gelir mi, mutfakta ne kadar vakit geçiriliyor? Odaların sayısından çok bu alışkanlıklar planı şekillendirir.</p>",
    "<h3>8. On yıl sonra ihtiyaçlarım değişecek mi?</h3><p>Büyüyen çocuklar, yaşlanan ebeveynler ya da evden çalışma düzeni zamanla değişir. Esnek kullanılabilen bir oda veya ileride bölünebilecek bir alan, uzun vadede büyük kolaylık sağlar.</p>",
    "<h3>9. Hangi tarzı seviyorum?</h3><p>Beğendiğiniz evlerin görsellerini toplamak, tarzınızı kelimelerle anlatmaktan çok daha etkilidir. <a href=\"/ilham-galerisi/\">İlham galerimizden</a> bir pano oluşturabilir ya da <a href=\"/stil-testi/\">stil testimizi</a> çözebilirsiniz.</p>"]),
   ("ekip","Ekip",[
    "<h3>10. Tasarım ve uygulamayı kim yapacak?</h3><p>Tasarımı bir ekibin, uygulamayı başka bir ekibin yaptığı projelerde detaylar sık sık kaybolur. Tasarlayan ekibin sahada da sorumluluk aldığı bir yapı, çizimdeki evin gerçekte de aynı çıkmasını sağlar.</p>",
    "<p class=\"note\">Bu soruların cevaplarını not alıp ilk görüşmeye getirmeniz, ilk günden doğru yöne ilerlemenizi sağlar. <a href=\"/iletisim/\">Bizimle iletişime geçin</a>, cevaplamakta zorlandığınız soruları birlikte netleştirelim.</p>"])],
  related_svc="mimari-tasarim"),
 dict(slug="tadilat-oncesi-kontrol-listesi", img="m5", cat="Tadilat", mins=6, interactive=True,
  title="Tadilat Öncesi Kontrol Listesi: 24 Maddede Sorunsuz Tadilat",
  desc="Ev tadilatına başlamadan önce tasarım, bütçe, teknik konular ve yaşam düzeni için hazırlanmış 24 maddelik interaktif kontrol listesi. İşaretleriniz kaydedilir.",
  lead="Aşağıdaki maddeleri işaretledikçe ilerlemeniz bu cihazda kaydedilir. İstediğiniz zaman geri dönüp kaldığınız yerden devam edebilirsiniz.",
  body=None, related_svc="tadilat-renovasyon"),
 dict(slug="ic-mimari-stilleri-rehberi", img="s1", cat="İç mimari", mins=8,
  title="İç Mimari Stilleri Rehberi: Evinize Hangi Tarz Yakışır?",
  desc="Modern minimal, sıcak doğal (Japandi), klasik modern ve koyu dramatik iç mimari stillerinin özellikleri, renk ve malzeme önerileri.",
  lead="Tarzınızı bilmek, binlerce seçenek arasında kaybolmadan karar vermenizi sağlar. En sık tercih edilen dört iç mimari stili ve onları evinize taşımanın yollarını derledik.",
  body=[("modern-minimal","Modern minimal",[
    "<figure>"+IMG("s3",sizes="(max-width:960px) 100vw, 800px")+"<figcaption>Modern minimal salonda büyük pencere ve sade yüzeyler</figcaption></figure>",
    "<p>Az eşya, temiz çizgiler ve bol ışık. Modern minimal stil, mekânın kendisini ön plana çıkarır. Beyaz ve açık gri tonlar, düz kapaklı dolaplar ve gizli tutamaklar bu tarzın temelidir.</p>",
    "<p><strong>Kime uygun:</strong> Dağınıklıktan hoşlanmayan, kolay temizlik ve ferahlık arayanlara. <strong>Dikkat:</strong> Fazla sadelik soğuk durabilir; bir ahşap yüzey ya da dokulu bir kumaş mekânı yumuşatır.</p>"]),
   ("sicak-dogal","Sıcak doğal (Japandi)",[
    "<figure>"+IMG("s8",sizes="(max-width:960px) 100vw, 800px")+"<figcaption>Hasır, ahşap ve bitkilerle sıcak bir oturma alanı</figcaption></figure>",
    "<p>İskandinav sadeliği ile Japon zanaat anlayışının buluşması. Açık meşe, keten, hasır ve taş gibi doğal malzemeler; toprak tonları ve az ama nitelikli eşya bu stili tanımlar.</p>",
    "<p><strong>Kime uygun:</strong> Evini huzurlu bir sığınak olarak görenlere. <strong>İpucu:</strong> Sıcak renk sıcaklığındaki aydınlatma ve bol bitki, bu tarzın etkisini katlar.</p>"]),
   ("klasik-modern","Klasik modern",[
    "<figure>"+IMG("s5",sizes="(max-width:960px) 100vw, 800px")+"<figcaption>Mermer şömine ve koyu ahşap raflarla klasik modern salon</figcaption></figure>",
    "<p>Klasik mimarinin oranlarını ve zarafetini, bugünün sade mobilyalarıyla buluşturur. Mermer, pirinç detaylar, çıtalı duvarlar ve simetrik düzenler öne çıkar.</p>",
    "<p><strong>Kime uygun:</strong> Zamansız ve şık bir ev isteyenlere. <strong>Dikkat:</strong> Detayları sınırlı tutmak, mekânın ağırlaşmasını önler.</p>"]),
   ("koyu-dramatik","Koyu ve dramatik",[
    "<figure>"+IMG("m4",sizes="(max-width:960px) 100vw, 800px")+"<figcaption>Siyah dolaplı, karakterli bir mutfak</figcaption></figure>",
    "<p>Antrasit, siyah ve koyu ahşap tonları; metal detaylar ve noktasal aydınlatma. Cesur ve karakterli bu stil, özellikle bol gün ışığı alan mekânlarda çok etkileyici sonuçlar verir.</p>",
    "<p><strong>Kime uygun:</strong> Farklı ve akılda kalan bir ev isteyenlere. <strong>İpucu:</strong> Koyu yüzeylerin yanında açık bir zemin veya tavan, mekânın daralmasını engeller.</p>"]),
   ("nasil-secilir","Hangi stil size uygun?",[
    "<p>Çoğu ev tek bir stile birebir uymaz; en iyi sonuçlar genellikle bir ana stilin üzerine birkaç farklı detay eklenerek elde edilir. Kendi eğiliminizi görmek için <a href=\"/stil-testi/\">5 soruluk stil testimizi</a> çözebilir, <a href=\"/ilham-galerisi/\">ilham galerisinden</a> beğendiklerinizi panonuza ekleyebilirsiniz.</p>",
    "<p class=\"note\">Panonuzu tek tıkla bize gönderdiğinizde, ilk görüşmeye sizin tarzınıza uygun öneri ve malzeme örnekleriyle geliyoruz.</p>"])],
  related_svc="ic-mimari"),
 dict(slug="mimari-proje-asamalari", img="c2", cat="Yeni yapı", mins=7,
  title="Mimari Proje Aşamaları: Konseptten Uygulamaya Adım Adım",
  desc="Bir yapının mimari proje süreci nasıl ilerler? Ön hazırlık, konsept, avan proje, uygulama projesi, detaylar, ruhsat ve şantiye aşamalarının sade bir anlatımı.",
  lead="Bir yapı, temeli atılmadan çok önce kâğıt üzerinde defalarca inşa edilir. Mimari proje sürecinin aşamalarını bilmek, hangi kararı ne zaman vermeniz gerektiğini anlamanızı sağlar.",
  body=[("on-hazirlik","Ön hazırlık",[
    "<p>Her şey arsanın ve ihtiyaçların anlaşılmasıyla başlar. İmar durumu, tapu bilgileri, zemin etüdü ve arsanın ölçümü bu aşamanın temel girdileridir. Aynı zamanda kaç oda, hangi kullanımlar ve hangi bütçe sorularına ilk cevaplar verilir.</p>"]),
   ("konsept","Konsept tasarım",[
    "<p>Mimar, arsanın koşulları ve sizin ihtiyaçlarınız arasında bir denge kurarak ilk fikirleri ortaya koyar. Kütle çalışmaları, ilk plan şemaları ve 3D eskizler bu aşamada hazırlanır. Yapının karakteri burada belirlenir; değişiklik yapmak için en ucuz an da budur.</p>"]),
   ("avan","Avan proje",[
    "<p>Seçilen konsept; ölçekli planlar, kesitler ve görünüşlerle netleşir. Odaların büyüklükleri, kapı ve pencere yerleri, merdiven ve ıslak hacimlerin konumu bu aşamada sabitlenir. Avan proje, sonraki tüm teknik çalışmaların omurgasıdır.</p>"]),
   ("uygulama","Uygulama projesi",[
    "<p>Avan proje, şantiyede okunabilecek detay seviyesine taşınır. Mimari uygulama projesiyle birlikte statik, mekanik ve elektrik projeleri de hazırlanır ve birbiriyle uyumlu hale getirilir. Bu koordinasyon, şantiyede kolonla çakışan bir tesisat borusu gibi sürprizlerin önüne geçer.</p>"]),
   ("detay","Detay projeleri",[
    "<p>Merdiven korkulukları, ıslak hacim kaplamaları, doğrama birleşimleri ve özel mobilyalar gibi noktalar büyük ölçekli çizimlerle tarif edilir. Detay projesi ne kadar eksiksizse, uygulamada yorum payı o kadar azalır.</p>"]),
   ("ruhsat","Ruhsat ve yapı denetimi",[
    "<p>Proje dosyası tamamlandığında yapı ruhsatı için ilgili belediyeye başvurulur. Ruhsat sürecinde istenen belgeler ve süreler belediyeden belediyeye farklılık gösterebileceği için başvuru öncesi güncel listeyi teyit etmek önemlidir. Yapım süresince yapı denetim kuruluşu, uygulamanın projeye ve mevzuata uygunluğunu denetler.</p>"]),
   ("santiye","Şantiye ve teslim",[
    "<p>Projeyi hazırlayan ekibin şantiyeyi takip etmesi, çizimlerin doğru okunmasını ve sahada çıkan soruların hızla çözülmesini sağlar. Yapı tamamlandığında eksik listesi kontrol edilir ve yapı kullanıma hazır hale getirilir.</p>",
    "<p class=\"note\">Yapınızın yaklaşık maliyetini merak ediyorsanız <a href=\"/yapi-maliyeti-hesaplama/\">yapı maliyeti hesaplayıcımızı</a> deneyebilir, proje sürecini konuşmak için <a href=\"/iletisim/\">bize ulaşabilirsiniz</a>.</p>"])],
  related_svc="mimari-tasarim"),
]
ARTICLES += new_articles(IMG) + articles_a(IMG) + articles_b(IMG)
CATS = ["Mimari proje","Yeni yapı","İç mimari","Tadilat","Ticari mekân"]
CAT_FIX = {"ev-yaptirmadan-once-sorulacak-sorular":"Yeni yapı","mimari-proje-asamalari":"Mimari proje","tadilat-oncesi-kontrol-listesi":"Tadilat",
           "banyo-tadilati-rehberi":"Tadilat","ic-mimari-stilleri-rehberi":"İç mimari","kafe-acarken-ic-mimari-rehberi":"Ticari mekân"}
import re as _re
for _a in ARTICLES:
    _a["cat"] = CAT_FIX.get(_a["slug"], _a["cat"])
    if _a.get("body"):
        _w = len(_re.sub(r"<[^>]+>", " ", " ".join(" ".join(b) for _, _, b in _a["body"])).split())
        _a["mins"] = max(3, round(_w / 170))
SECTORS = build_sectors(CITY, BR)
ART = {a["slug"]:a for a in ARTICLES}

def post_card(a):
    return f'<a class="post" href="/rehber/{a["slug"]}/"><div class="im">{IMG(a["img"],sizes="(max-width:960px) 100vw, 33vw")}</div><small>{a["cat"]} · {a["mins"]} dk okuma</small><h3>{a["title"]}</h3><p>{a["desc"]}</p></a>'

# ================================================================
# SAYFALAR
# ================================================================
def build_home():
    svc_cards = "".join(f'<a class="svc" href="/hizmetler/{s["slug"]}/">{IMG(s["img"][0],sizes="(max-width:960px) 100vw, 50vw",alt=s["name"]+" — "+ALT(s["img"][0]))}<div><h3>{s["name"]}</h3><p>{s["lead"]}</p><span>Detayları görün</span></div></a>' for s in SERVICES)
    tool_icons = {
      "/yapi-maliyeti-hesaplama/":'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="8" y="5" width="24" height="30"/><rect x="12" y="9" width="16" height="7"/><path d="M13 22h2M19 22h2M25 22h2M13 27h2M19 27h2M25 27h2"/></svg>',
      "/stil-testi/":'<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="14" cy="14" r="7"/><rect x="21" y="21" width="13" height="13"/><path d="M6 34l8-12 8 12z"/></svg>',
      "/tadilat-planlayici/":'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="6" y="6" width="28" height="28"/><path d="M6 20h16M22 6v28M12 13l2 2 4-4M27 27l2 2 4-4"/></svg>',
      "/ilham-galerisi/":'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="5" y="8" width="30" height="24"/><path d="M5 26l9-8 7 6 5-4 9 7"/><circle cx="26" cy="15" r="2.5"/></svg>'}
    tools = "".join(f'<a class="tool" href="{u}">{tool_icons[u]}<h3>{n}</h3><p>{s}.</p><span>Hemen deneyin</span></a>' for u,n,s in TOOLS_NAV)
    strip_keys = ["e7","s2","m2","b6","c2"]
    strip = "".join(f'<a href="/ilham-galerisi/#{P[k][2]}">{IMG(k,sizes="(max-width:960px) 50vw, 33vw")}</a>' for k in strip_keys)
    posts = "".join(post_card(a) for a in ARTICLES[:3])
    main = f'''
<section class="hero">
  <div class="hero-txt">
    <h1>Çizgiden yapıya, tek elden.</h1>
    <p>{CITY}'da evler, kafeler, mağazalar ve ofisler tasarlıyor, anahtar teslim uyguluyoruz. İlk eskizden açılış gününe kadar tek muhatabınız biziz.</p>
    <div class="hero-act"><a href="/teklif-al/" class="btn fill">Projenizi anlatın</a><a href="/projeler/" class="btn ghost">Projeleri inceleyin</a></div>
  </div>
  <div class="hero-vis">
    {IMG("e2",eager=True,cls="on",sizes="(max-width:960px) 100vw, 50vw")}
    {IMG("k1",sizes="(max-width:960px) 100vw, 50vw")}
    {IMG("s2",sizes="(max-width:960px) 100vw, 50vw")}
    {IMG("r3",sizes="(max-width:960px) 100vw, 50vw")}
    <div class="drawing" id="drawing" aria-hidden="true">
      <svg viewBox="0 0 600 420">
        <line x1="10" y1="340" x2="590" y2="340" pathLength="1"/><line class="thin" x1="40" y1="352" x2="560" y2="352" pathLength="1"/>
        <rect x="70" y="230" width="300" height="110" pathLength="1"/><rect x="190" y="120" width="340" height="110" pathLength="1"/>
        <line x1="170" y1="112" x2="550" y2="112" pathLength="1"/>
        <rect class="thin" x="95" y="255" width="120" height="85" pathLength="1"/><line class="thin" x1="155" y1="255" x2="155" y2="340" pathLength="1"/>
        <rect class="thin" x="240" y="262" width="56" height="78" pathLength="1"/><rect class="thin" x="215" y="145" width="190" height="62" pathLength="1"/>
        <line class="thin" x1="278" y1="145" x2="278" y2="207" pathLength="1"/><line class="thin" x1="341" y1="145" x2="341" y2="207" pathLength="1"/>
        <polyline class="thin" points="430,135 430,215" pathLength="1"/><polyline class="thin" points="448,135 448,215" pathLength="1"/><polyline class="thin" points="466,135 466,215" pathLength="1"/><polyline class="thin" points="484,135 484,215" pathLength="1"/><polyline class="thin" points="502,135 502,215" pathLength="1"/>
        <line x1="510" y1="230" x2="510" y2="340" pathLength="1"/>
        <line class="dim" x1="70" y1="385" x2="530" y2="385" pathLength="1"/><line class="dim" x1="70" y1="377" x2="70" y2="393" pathLength="1"/><line class="dim" x1="530" y1="377" x2="530" y2="393" pathLength="1"/>
        <line class="dim" x1="570" y1="112" x2="570" y2="340" pathLength="1"/><line class="dim" x1="562" y1="112" x2="578" y2="112" pathLength="1"/><line class="dim" x1="562" y1="340" x2="578" y2="340" pathLength="1"/>
        <text x="280" y="378" text-anchor="middle">18.40</text><text x="584" y="232" transform="rotate(-90 584 232)" text-anchor="middle">7.20</text><text x="70" y="98">GÖRÜNÜŞ A-A</text>
      </svg>
    </div>
    <div class="hero-dots"></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sh"><h2>Üç adımda biten iş</h2><p>Tasarımı çizen ekip, sahaya da çıkar. Böylece çizimde söz verilen her detay, yapıda karşınıza aynı şekilde çıkar.</p></div>
    <div class="steps">
      <div class="step"><span class="n">1</span><h3>Tasarım</h3><p>İhtiyaçlarınızı ve bütçenizi dinler, yaşam ve çalışma alanlarınız için ilk konsepti birlikte oluştururuz.</p></div>
      <div class="step"><span class="n">2</span><h3>Proje</h3><p>Onaylanan konsepti 3D görselleştirme ve detaylı teknik çizimlere dönüştürür, uygulamaya hazır hale getiririz.</p></div>
      <div class="step"><span class="n">3</span><h3>Uygulama</h3><p>İnşaat, mekanik ve elektrik işlerini uzman ekiplerle yürütür, işi anahtar teslim ederiz.</p></div>
    </div>
  </div>
</section>

<section class="sec panel">
  <div class="wrap">
    <div class="sh"><h2>Evinizden işletmenize</h2><p>Konut ya da ticari, küçük ya da büyük; her mekânı aynı özenle tasarlıyor ve anahtar teslim uyguluyoruz.</p></div>
    <div class="ptabs" role="tablist" aria-label="Proje grubu"><button role="tab" aria-selected="true" data-pt="Konut">Konut</button><button role="tab" aria-selected="false" data-pt="Ticari">Ticari mekânlar</button></div>
    <div class="svc-grid three ptab-grid">{"".join(sector_card(x).replace('class="svc sm"','class="svc sm" data-g="'+x["group"]+'"') for x in SECTORS)}</div>
    <p style="margin-top:28px"><a class="link" href="/projeler/">Tüm proje türleri</a></p>
  </div>
</section>

<section class="sec light">
  <div class="wrap">
    <div class="sh"><h2>Neler yapıyoruz</h2><p>Konuttan ticari mekâna, sıfırdan yapıdan tadilata kadar her ölçekte projeyi üstleniyoruz.</p></div>
    <div class="svc-grid">{svc_cards}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sh"><h2>Projenizi burada başlatın</h2><p>Bizimle konuşmadan önce bütçenizi, tarzınızı ve iş listenizi netleştirmenize yardım eden ücretsiz araçlar.</p></div>
    <div class="tools">{tools}</div>
  </div>
</section>

<section class="sec tight" style="padding-top:0">
  <div class="wrap">
    <div class="sh"><h2>İlham galerisi</h2><p>Cephe, salon, mutfak ve banyo fikirlerini gezin, beğendiklerinizi kendi panonuza ekleyip bize tek tıkla gönderin.</p></div>
    <div class="strip">{strip}</div>
    <p style="margin-top:24px"><a class="link" href="/ilham-galerisi/">Tüm galeriyi görün</a></p>
  </div>
</section>

<section class="sec panel">
  <div class="wrap split">
    <div class="img">{IMG("c2",sizes="(max-width:960px) 100vw, 50vw")}</div>
    <div>
      <h2>Tasarlayan da, yapan da aynı ekip</h2>
      <p>{NM}, mimarlık ve inşaatı tek çatı altında buluşturan bir tasarım ve uygulama ofisidir. Mimar, iç mimar ve saha ekiplerimiz projeye ilk günden birlikte dahil olur.</p>
      <p>Bu sayede tasarım ile uygulama arasında kaybolan detay, uzayan süre ve sürpriz maliyet olmaz.</p>
      <div class="facts" style="margin-top:34px">
        <div><b>Tek muhatap</b><span>Tasarımdan teslime aynı ekip</span></div>
        <div><b>Şeffaf bütçe</b><span>Kalem kalem yazılı teklif</span></div>
        <div><b>3D önizleme</b><span>Yapılmadan önce görün</span></div>
        <div><b>Planlı takvim</b><span>Yazılı iş programı</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sh"><h2>Rehber</h2><p>Ev yaptırırken ya da tadilata başlarken işinize yarayacak pratik bilgiler.</p></div>
    <div class="posts">{posts}</div>
    <p style="margin-top:32px"><a class="link" href="/rehber/">Tüm yazılar</a></p>
  </div>
</section>
{cta_band()}'''
    page("/", f"{BR} | {CITY} Mimarlık, İç Mimari, İnşaat ve Tadilat",
         f"{NM} ({BR}): {CITY}'da mimari proje, iç mimari ve anahtar teslim uygulama. Villa, daire, mutfak, banyo, kafe, mağaza, ofis ve otel projeleri.",
         main, home=True, og="e2")

def build_services():
    cards = "".join(f'<a class="svc" href="/hizmetler/{s["slug"]}/">{IMG(s["img"][0],sizes="(max-width:960px) 100vw, 50vw",alt=s["name"]+" — "+ALT(s["img"][0]))}<div><h3>{s["name"]}</h3><p>{s["lead"]}</p><span>Detayları görün</span></div></a>' for s in SERVICES)
    cr=[("Ana sayfa","/"),("Hizmetler","/hizmetler/")]
    main = ph("Fikirden anahtar teslime her aşama", f"{CITY}'da mimari tasarım, iç mimari, inşaat ve tadilat hizmetlerini tek ekip olarak sunuyoruz. İhtiyacınız olan aşamadan başlayabilirsiniz.", cr) + f'''
<section class="sec"><div class="wrap"><div class="svc-grid">{cards}</div></div></section>
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Nasıl çalışıyoruz</h2><p>Hangi hizmetle başlarsanız başlayın, süreç aynı netlikte ilerler.</p></div>
  <div class="steps four">
    <div class="step"><span class="n">1</span><h3>Tanışma</h3><p>Projenizi, beklentilerinizi ve bütçenizi dinliyoruz.</p></div>
    <div class="step"><span class="n">2</span><h3>Keşif</h3><p>Arsayı ya da mekânı yerinde inceliyor, ölçü alıyoruz.</p></div>
    <div class="step"><span class="n">3</span><h3>Teklif</h3><p>Kalem kalem teklif ve yazılı iş programı sunuyoruz.</p></div>
    <div class="step"><span class="n">4</span><h3>Başlangıç</h3><p>Sözleşmeyle birlikte tasarım ya da uygulamaya başlıyoruz.</p></div>
  </div>
</div></section>
{cta_band()}'''
    ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{D}/hizmetler/{s['slug']}/","name":s["name"]} for i,s in enumerate(SERVICES)]}]
    page("/hizmetler/", f"Hizmetler | Mimari Tasarım, İç Mimari, İnşaat, Tadilat {CITY} | {BR}",
         f"{NM} hizmetleri: {CITY} mimari proje, iç mimari tasarım, anahtar teslim inşaat ve tadilat-renovasyon. Tek ekip, şeffaf teklif, planlı takvim.",
         main, crumbs=cr, ld=ld, og="e7", ptype="CollectionPage")

    for s in SERVICES:
        path=f"/hizmetler/{s['slug']}/"
        cr=[("Ana sayfa","/"),("Hizmetler","/hizmetler/"),(s["name"],path)]
        feats="".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in s["feats"])
        gal="".join(f'<button data-lb="{s["slug"]}" data-src="{U(k,2200)}" data-cap="{esc(ALT(k))}" aria-label="Büyüt: {esc(ALT(k))}">{IMG(k,sizes="(max-width:960px) 50vw, 30vw")}</button>' for k in s["img"])
        steps="".join(f'<div class="step"><span class="n">{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(s["steps"]))
        side="".join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{n}</a>' for u,n,_ in SERVICES_NAV)
        rel="".join(post_card(ART[r]) for r in s["related"])
        main = ph(s["h1"], s["lead"], cr, img=s["img"][0]) + f'''
<section class="sec"><div class="wrap svc-body">
  <div>
    <div class="prose">{"".join("<p>"+p+"</p>" for p in s["intro"])}</div>
    <h2 class="sr">Kapsam</h2>
    <div class="feat">{feats}</div>
    <div class="gal">{gal}</div>
  </div>
  <aside class="aside">
    <h3>{s["name"]} için teklif alın</h3>
    <p>Projenizi kısaca anlatın, size bir iş günü içinde dönüş yapalım.</p>
    <a class="btn fill" href="/teklif-al/">Teklif alın</a>
    <a class="btn ghost" href="/yapi-maliyeti-hesaplama/">Maliyeti hesaplayın</a>
    <nav aria-label="Diğer hizmetler">{side}</nav>
  </aside>
</div></section>
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Süreç nasıl ilerler</h2><p>{s["name"]} projelerinde her aşamayı önceden bilir, kararları zamanında verirsiniz.</p></div>
  <div class="steps four">{steps}</div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sh"><h2>Sık sorulanlar</h2><p>Aklınıza takılan başka bir soru varsa <a class="link" href="/sss/">tüm soruları</a> inceleyebilir ya da bize yazabilirsiniz.</p></div>
  {faq_html(s["faq"])}
</div></section>
<section class="sec panel"><div class="wrap">
  <div class="sh"><h2>Okumaya devam edin</h2><p>Bu hizmetle ilgili rehber yazılarımız.</p></div>
  <div class="posts">{rel}</div>
</div></section>
{cta_band(f"{s['name']} projenizi konuşalım")}'''
        ld=[{"@type":"Service","@id":D+path+"#service","name":s["name"],"serviceType":s["name"],"description":s["desc"],
             "provider":{"@id":D+"/#org"},"areaServed":{"@type":"City","name":CITY},"url":D+path,"image":U(s["img"][0],1200),
             "hasOfferCatalog":{"@type":"OfferCatalog","name":s["name"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b}} for a,b in s["feats"]]}},
            faq_ld(s["faq"])]
        page(path, s["title"], s["desc"], main, crumbs=cr, ld=ld, og=s["img"][0])

def build_gallery():
    cats=[("all","Tümü"),("cephe","Dış cephe"),("salon","Salon"),("mutfak","Mutfak"),("banyo","Banyo"),("ticari","Ticari mekân"),("santiye","Şantiye")]
    order=["e2","s2","m2","b1","e7","s5","m3","c2","b6","e1","s1","m4","e6","b4","s7","c4","m5","e4","s8","b3","e9","m1","s3","c3","b5","e3","s6","m7","e10","b7","s4","c6","m6","e5","s9","c1","m8","e8","b2","c7","k1","r3","o1","h2","k4","r4","o3","k2","h3","r5","k6","o2","h1","k5","r2","k8","o4","k7"]
    tiles="".join(f'''<figure class="tile" data-id="{k}" data-c="{P[k][2]}" data-cap="{esc(ALT(k))}" data-src="{U(k,1600)}"><button class="open" data-lb="galeri" data-src="{U(k,2200)}" data-cap="{esc(ALT(k))}" aria-label="Büyüt: {esc(ALT(k))}">{IMG(k,sizes="(max-width:700px) 100vw, (max-width:1100px) 50vw, 33vw")}</button><button class="fav" aria-pressed="false" aria-label="Panoma ekle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-7.5-10.1A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.8c0 5.5-7.5 10.1-7.5 10.1z"/></svg></button><figcaption>{ALT(k)}</figcaption></figure>''' for k in order)
    btns="".join(f'<button data-f="{a}"{" class=on" if a=="all" else ""}>{b}</button>' for a,b in cats)
    cr=[("Ana sayfa","/"),("İlham Galerisi","/ilham-galerisi/")]
    main = ph("İlham galerisi", "Cephe, salon, mutfak, banyo, kafe, mağaza ve ofislerden fikirlerin seçkisi. Beğendiğiniz görsellerdeki kalbe dokunun, panonuzu oluşturun ve bize tek tıkla gönderin.", cr) + f'''
<section class="sec tight" id="galleryPage"><div class="wrap">
  <div class="gbar"><div class="filters" role="group" aria-label="Kategori">{btns}</div><button class="board-btn" id="boardBtn">Panom <b id="boardCount">0</b></button></div>
  <div class="board-acts"><button class="btn fill sm" id="boardSend" data-send-label>WhatsApp ile gönder</button><button class="btn ghost sm" id="boardClear">Panoyu temizle</button></div>
  <div class="empty" id="boardEmpty" hidden><b>Panonuz henüz boş</b>Beğendiğiniz görsellerdeki kalbe dokunarak panonuza ekleyin.</div>
  <div class="masonry" id="masonry">{tiles}</div>
  <p class="small" style="margin-top:28px">Galerideki görseller ilham amaçlıdır ve Unsplash lisansıyla kullanılmaktadır.</p>
</div></section>
{cta_band("Beğendiğiniz tarzı evinize taşıyalım", ("/stil-testi/","Stil testini çözün"))}'''
    ld=[{"@type":"ImageGallery","name":"İlham galerisi","url":D+"/ilham-galerisi/","image":[{"@type":"ImageObject","contentUrl":U(k,1600),"caption":ALT(k)} for k in order[:20]]}]
    page("/ilham-galerisi/", f"İlham Galerisi | Ev Dekorasyonu, Mutfak, Banyo, Cephe Fikirleri | {BR}",
         "Modern ev cepheleri, salon dekorasyonu, mutfak ve banyo tasarım fikirleri. Beğendiklerinizi panonuza ekleyin, iç mimar ekibimize tek tıkla gönderin.",
         main, crumbs=cr, ld=ld, og="s2", ptype="CollectionPage")

def build_calc():
    BM = {"cls":{"II-C":15100,"III-A":19800,"III-B":21050,"III-C":23400,"IV-A":26450,"IV-B":33900},
      "types":{
        "apt3":{"l":"Apartman tipi konut (3 kata kadar)","c":"III-A"},
        "apt21":{"l":"Konut (3 kat üzeri, yapı yüksekliği 21,50 m'ye kadar)","c":"III-B"},
        "apt30":{"l":"Konut (yapı yüksekliği 21,50–30,50 m)","c":"III-C"},
        "apt51":{"l":"Konut (yapı yüksekliği 30,50–51,50 m)","c":"IV-A"},
        "mustakil":{"l":"Müstakil veya ikiz konut / villa","byArea":[{"max":200,"c":"III-B"},{"max":500,"c":"III-C"},{"max":1e12,"c":"IV-B"}],
                    "n":"Müstakil ve ikiz konutlarda sınıf, bağımsız bölüm brüt alanına göre otomatik seçilir (200 m² altı III-B, 200–500 m² III-C, 500 m² ve üzeri IV-B)."},
        "kirsal":{"l":"Bağ, dağ, köy veya yayla evi (kırsalda, 200 m² altı)","c":"II-C"},
        "ticari3":{"l":"İş merkezi / ticari yapı (3 kata kadar)","c":"III-B"},
        "ticari21":{"l":"İş merkezi / ticari yapı (yapı yüksekliği 21,50 m'ye kadar)","c":"III-C"}}}
    opts="".join(f'<option value="{k}"{" selected" if k=="mustakil" else ""}>{v["l"]}</option>' for k,v in BM["types"].items())
    rows=[("II-C","Bağ/dağ/köy ve yayla evleri (kırsal, 200 m² altı), bungalov evleri",15100),
          ("III-A","Apartman tipi konutlar (üç kata kadar)",19800),
          ("III-B","Konutlar (3 kat üzeri, 21,50 m'ye kadar); müstakil/ikiz konutlar (200 m² altı); ticari yapılar (3 kata kadar)",21050),
          ("III-C","Konutlar (21,50–30,50 m); müstakil/ikiz konutlar (200–500 m²); ticari yapılar (21,50 m'ye kadar)",23400),
          ("IV-A","Konutlar (30,50–51,50 m); 1–2 yıldızlı oteller",26450),
          ("IV-B","Müstakil/ikiz konutlar (500 m² ve üzeri); konutlar (51,50 m üzeri)",33900)]
    tbl="".join(f'<tr><td>{a}</td><td>{b}</td><td>{format(c,",").replace(",",".")} TL/m²</td></tr>' for a,b,c in rows)
    faq=[("Bu hesaplama gerçek inşaat maliyetini mi gösterir?","Hayır, resmi bir başlangıç değeri gösterir. Bakanlığın yayımladığı yapı yaklaşık birim maliyetleri ortalama nitelikli malzeme varsayımıyla belirlenir ve öncelikle mimarlık ve mühendislik hizmet bedellerinin hesabında kullanılır. Gerçek maliyet; malzeme seçimi, zemin koşulları ve piyasa fiyatlarına göre farklılık gösterir."),
         ("Hangi giderler hesaba dahil değildir?","Tebliğe göre arsa bedeli, çevre düzenlemesi (peyzaj, bahçe sulama, yağmur suyu drenajı, çevre aydınlatması, ihata duvarları, ada içi yollar) ve bina dışı altyapı giderleri (zemin iyileştirme, elektrik, içme suyu, doğalgaz, kanalizasyon, haberleşme bağlantıları) birim maliyetlere dahil değildir."),
         ("Birim maliyetlere KDV dahil mi?","Hayır. Tebliğdeki tutarlar KDV hariçtir; genel giderler (%15) ve yüklenici kârı (%10) ise dahildir. Hesaplayıcıda dilerseniz KDV oranını kendiniz girerek ekleyebilirsiniz."),
         ("Yapımın sınıfını nasıl bilebilirim?","Sınıf; yapının kullanım amacına, yüksekliğine ve müstakil konutlarda bağımsız bölüm alanına göre belirlenir. Tereddüt edilen durumlarda sınıf, projeden hesaplanan maliyete göre en yakın gruba atanır. Projeniz için kesin sınıfı mimarınızla birlikte netleştirmeniz gerekir.")]
    cr=[("Ana sayfa","/"),("Yapı Maliyeti Hesaplama","/yapi-maliyeti-hesaplama/")]
    main = ph("2026 yapı maliyeti hesaplama", "Yapınızın türünü ve alanını girin; 2026 yılı resmi yapı yaklaşık birim maliyetlerine göre yaklaşık maliyeti anında görün.", cr) + f'''
<section class="sec tight"><div class="wrap">
  <div class="calc" id="calc">
    <div class="calc-in">
      <div class="fld"><label for="cType">Yapı türü</label><select id="cType">{opts}</select></div>
      <div class="fld"><label for="cArea">Toplam inşaat alanı (brüt m²)</label>
        <div class="range-row"><input type="range" id="cAreaR" min="30" max="1500" step="5" value="180" aria-label="Alan kaydırıcı"><input type="number" id="cArea" min="1" step="1" value="180" inputmode="numeric"></div></div>
      <label class="toggle"><input type="checkbox" id="cKdv"> KDV ekle</label>
      <div class="fld"><label for="cKdvR">KDV oranı (%) — yapı türü ve alana göre değişir</label><input type="number" id="cKdvR" min="0" max="30" step="1" value="20"></div>
      <p class="small" id="oNote"></p>
    </div>
    <div class="calc-out" aria-live="polite">
      <span class="cls" id="oCls">—</span>
      <span class="small" id="oTotalLbl">KDV hariç yaklaşık maliyet</span>
      <div class="big" id="oTotal">—</div>
      <div>
        <div class="row"><span>Birim maliyet</span><b id="oUnit">—</b></div>
        <div class="row"><span>Alan</span><b id="oArea">—</b></div>
        <div class="row"><span>KDV hariç tutar</span><b id="oBase">—</b></div>
        <div class="row" id="oKdvRow" hidden><span>KDV</span><b id="oKdv">—</b></div>
      </div>
      <p class="small">Arsa, peyzaj ve bina dışı altyapı giderleri dahil değildir. Kaynak: 3 Şubat 2026 tarihli, 33157 sayılı Resmî Gazete.</p>
      <button class="btn fill" id="cSend" style="align-self:flex-start">Gerçek teklif isteyin</button>
    </div>
  </div>
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap art">
  <nav class="toc" aria-label="İçindekiler"><b>Bu sayfada</b><a href="#nedir">Birim maliyet nedir?</a><a href="#tablo">2026 tablosu</a><a href="#dahil">Neler dahil değil?</a><a href="#sss">Sık sorulanlar</a></nav>
  <div class="prose">
    <h2 id="nedir">Yapı yaklaşık birim maliyeti nedir?</h2>
    <p>Çevre, Şehircilik ve İklim Değişikliği Bakanlığı her yıl, yapıların sınıf ve gruplarına göre metrekare başına yaklaşık maliyetleri yayımlar. 2026 yılı değerleri <strong>3 Şubat 2026 tarihli ve 33157 sayılı Resmî Gazete'de</strong> yayımlanmış ve 1 Ocak 2026'dan itibaren geçerli olmuştur.</p>
    <p>Bu değerler KDV hariç olup <strong>%15 genel gider ve %10 yüklenici kârı dahil</strong> belirlenir ve ortalama nitelikli yapı malzemeleri esas alınarak hesaplanır. Öncelikli kullanım alanı mimarlık ve mühendislik hizmet bedellerinin hesabıdır; ancak bir yapının bütçesi hakkında ilk fikri edinmek için de sağlam bir başlangıç noktasıdır.</p>
    <h2 id="tablo">2026 konut ve ticari yapı birim maliyetleri</h2>
    <p>Konut ve küçük ölçekli ticari yapılar için en sık kullanılan sınıflar:</p>
    <div class="tbl"><table><thead><tr><th>Sınıf</th><th>Kapsadığı başlıca yapılar</th><th>Birim maliyet</th></tr></thead><tbody>{tbl}</tbody></table></div>
    <p class="small">Tablo, tebliğdeki listenin konut ve ticari yapılarla ilgili bölümünün özetidir. Tam liste için Resmî Gazete'deki tebliğe bakabilirsiniz.</p>
    <h2 id="dahil">Hesaba neler dahil değil?</h2>
    <p>Tebliğe göre birim maliyetlere şu giderler dahil edilmez:</p>
    <ul><li>Yapının bulunduğu arsa bedeli</li><li>Peyzaj, bahçe sulama, yağmur suyu drenajı, çevre aydınlatması, ihata duvarları ve ada içi yollar gibi çevre düzenlemesi giderleri</li><li>Zemin iyileştirme ile bina dışı elektrik, içme suyu, doğalgaz, kanalizasyon, internet ve haberleşme bağlantıları gibi altyapı giderleri</li></ul>
    <p class="note">Bu hesaplayıcı yalnızca bilgilendirme amaçlıdır. Projenize özel, malzeme seçimlerinizi ve sahanın koşullarını dikkate alan net bir teklif için <a href="/iletisim/">bizimle iletişime geçin</a>.</p>
    <h2 id="sss">Sık sorulanlar</h2>
    {faq_html(faq)}
  </div>
</div></section>
{cta_band("Rakamları netleştirelim", ("/hizmetler/insaat-anahtar-teslim/","Anahtar teslim inşaat"))}'''
    head=f'<script>window.BM={json.dumps(BM,ensure_ascii=False)};</script>'
    ld=[faq_ld(faq),{"@type":"WebApplication","name":"2026 Yapı Maliyeti Hesaplama","url":D+"/yapi-maliyeti-hesaplama/","applicationCategory":"BusinessApplication","operatingSystem":"Tüm cihazlar","inLanguage":"tr-TR","offers":{"@type":"Offer","price":"0","priceCurrency":"TRY"},"provider":{"@id":D+"/#org"}}]
    page("/yapi-maliyeti-hesaplama/", "2026 Yapı Maliyeti Hesaplama | Metrekare İnşaat Maliyeti | " + BR,
         "2026 inşaat maliyeti hesaplama aracı: villa, müstakil ev, apartman ve ticari yapılar için Resmî Gazete'de yayımlanan yapı yaklaşık birim maliyetleriyle m² başı maliyet.",
         main, crumbs=cr, ld=ld, og="c4", head_extra=head)

def build_quiz():
    I = lambda ks: [{"s":U(k,900),"a":ALT(k)} for k in ks]
    QUIZ={"q":[
      {"t":"Sabah kahvenizi nerede içmek istersiniz?","o":[
        {"l":"Bol ışık alan, eşyasız bir pencere önünde","s":"min"},
        {"l":"Bitkilerin arasında, ahşap bir masada","s":"jap"},
        {"l":"Şömine karşısında, zarif bir koltukta","s":"kla"},
        {"l":"Karanlık tonlu, loş ve sakin bir köşede","s":"koy"}]},
      {"t":"Hangi renk paleti size daha yakın?","o":[
        {"l":"Beyaz, açık gri, taş","s":"min","sw":["#F2F1EE","#D9D8D4","#B9B6AF"]},
        {"l":"Meşe, keten, toprak","s":"jap","sw":["#C9A87C","#E6DCCB","#8C7457"]},
        {"l":"Krem, mermer, pirinç","s":"kla","sw":["#EFE6D6","#D8D2C8","#B8925A"]},
        {"l":"Antrasit, siyah, koyu ceviz","s":"koy","sw":["#3A3B38","#1E1E1C","#5B4636"]}]},
      {"t":"Hangi yüzeye dokunmak istersiniz?","o":[
        {"l":"Pürüzsüz mat lake","s":"min"},{"l":"Doğal damarlı ahşap","s":"jap"},
        {"l":"Soğuk ve parlak mermer","s":"kla"},{"l":"Fırçalanmış siyah metal","s":"koy"}]},
      {"t":"Eşyalarla ilişkiniz nasıl?","o":[
        {"l":"Az ama öz, her şey yerli yerinde","s":"min"},{"l":"Doğal, el yapımı, hikâyesi olan","s":"jap"},
        {"l":"Zamansız, şık, uyumlu takımlar","s":"kla"},{"l":"Cesur, karakterli, dikkat çeken","s":"koy"}]},
      {"t":"Akşam ışığı nasıl olsun?","o":[
        {"l":"Gün ışığı gibi aydınlık ve net","s":"min"},{"l":"Sıcak, yumuşak ve loş","s":"jap"},
        {"l":"Avizenin parıltısı","s":"kla"},{"l":"Spotlar ve derin gölgeler","s":"koy"}]}],
     "r":{
      "min":{"n":"Modern minimal","d":"Sade yüzeyler, bol ışık ve az ama doğru eşya. Sizin için ev, zihni dinlendiren ferah bir alan.","k":["Düz kapaklı, gizli tutamaklı dolaplar","Beyaz ve açık gri ana renkler","Geniş cam yüzeyler ve sade perde","Mekânı ısıtmak için bir ahşap ya da dokulu kumaş"],"img":I(["s3","m2","b2"]),"g":"ilham-galerisi/#salon"},
      "jap":{"n":"Sıcak doğal (Japandi)","d":"Doğal malzemeler, toprak tonları ve huzur. Eviniz sizin için bir sığınak.","k":["Açık meşe ve ceviz yüzeyler","Keten, hasır ve taş dokular","Sıcak renk sıcaklığında aydınlatma","Bol bitki ve el yapımı objeler"],"img":I(["s1","s8","m1"]),"g":"ilham-galerisi/#salon"},
      "kla":{"n":"Klasik modern","d":"Zarif oranlar, kaliteli malzemeler ve zamansız bir şıklık.","k":["Mermer tezgah ve şömine detayları","Pirinç ve altın tonlu aksesuarlar","Çıtalı duvarlar ve simetrik düzen","Avize ve aplik ile katmanlı ışık"],"img":I(["s5","s4","b5"]),"g":"ilham-galerisi/#salon"},
      "koy":{"n":"Koyu ve dramatik","d":"Derin renkler, güçlü kontrastlar ve karakter. Eviniz akılda kalmalı.","k":["Antrasit ve siyah dolap yüzeyleri","Metal ve cam detaylar","Noktasal ve gizli LED aydınlatma","Kontrast için açık bir zemin ya da tavan"],"img":I(["m4","b3","s6"]),"g":"ilham-galerisi/#mutfak"}}}
    cr=[("Ana sayfa","/"),("Stil Testi","/stil-testi/")]
    main = ph("Eviniz hangi tarzı yansıtıyor?", "5 kısa soruyu cevaplayın, iç mimari tarzınızı ve size uygun renk, malzeme ve aydınlatma önerilerini görün.", cr) + f'''
<section class="sec tight"><div class="wrap">
  <div class="quiz" id="quiz">
    <div class="q-top"><span id="qNum">Soru 1 / 5</span><button class="link" id="qBack" hidden>Geri dön</button></div>
    <div class="q-bar"><i id="qBar" style="width:0"></i></div>
    <div class="q-body" id="qBody"><noscript>Testi çözmek için tarayıcınızda JavaScript açık olmalıdır.</noscript></div>
  </div>
  <p class="small" style="margin-top:18px">Stiller hakkında daha fazla bilgi için <a class="link" href="/rehber/ic-mimari-stilleri-rehberi/">iç mimari stilleri rehberimizi</a> okuyabilirsiniz.</p>
</div></section>
{cta_band("Tarzınızı birlikte hayata geçirelim", ("/hizmetler/ic-mimari/","İç mimari hizmeti"))}'''
    head=f'<script>window.QUIZ={json.dumps(QUIZ,ensure_ascii=False)};</script>'
    page("/stil-testi/", f"İç Mimari Stil Testi | Evinize Hangi Tarz Uygun? | {BR}",
         "5 soruluk ücretsiz iç mimari stil testi: modern minimal, Japandi, klasik modern veya koyu dramatik. Sonucunuza uygun renk, malzeme ve aydınlatma önerileri.",
         main, crumbs=cr, og="s1", head_extra=head)

def build_planner():
    rooms=[("Mutfak",["Dolap ve tezgah","Seramik / zemin","Tesisat","Elektrik ve aydınlatma","Beyaz eşya yerleşimi"]),
           ("Banyo",["Komple yenileme","Su yalıtımı","Seramik","Vitrifiye ve armatür","Duşakabin / küvet"]),
           ("Salon",["Zemin (parke)","Boya / duvar kaplaması","Aydınlatma","TV ünitesi / özel mobilya","Kapı ve pencere"]),
           ("Yatak odası",["Zemin (parke)","Boya","Gardırop","Aydınlatma"]),
           ("Çocuk odası",["Zemin","Boya","Özel mobilya","Aydınlatma"]),
           ("Antre ve koridor",["Vestiyer","Zemin","Boya","Aydınlatma"]),
           ("Balkon / teras",["Zemin kaplaması","Su yalıtımı","Cam balkon","Aydınlatma"]),
           ("Tüm ev genel",["Elektrik tesisatı","Su tesisatı","Isıtma / kombi","Kapılar","Pencereler","Boya"])]
    def room(n,ws):
        ch="".join(f'<label class="chip"><input type="checkbox" data-w value="{w}"><span>{w}</span></label>' for w in ws)
        return f'<div class="room" data-name="{n}"><label><input type="checkbox" data-room> {n}</label><div class="works"><div class="chips">{ch}</div><div class="fld" style="max-width:220px"><label>Yaklaşık alan (m², isteğe bağlı)</label><input type="number" data-m min="0" inputmode="numeric"></div></div></div>'
    cr=[("Ana sayfa","/"),("Tadilat Planlayıcı","/tadilat-planlayici/")]
    main = ph("Tadilat planlayıcı", "Yenilemek istediğiniz odaları ve işleri seçin, iş listeniz anında oluşsun. Listeniz bu cihazda kaydedilir; hazır olduğunuzda tek tıkla bize gönderin.", cr) + f'''
<section class="sec tight"><div class="wrap planner" id="planner">
  <div>
    <div class="rooms">{"".join(room(n,w) for n,w in rooms)}</div>
    <div class="form" style="margin-top:30px">
      <div class="fld"><label for="pTime">Ne zaman başlamak istiyorsunuz?</label><select id="pTime"><option>Henüz belli değil</option><option>1 ay içinde</option><option>1–3 ay içinde</option><option>3 aydan sonra</option></select></div>
      <div class="fld"><label for="pBudget">Bütçe aralığınız</label><select id="pBudget"><option>Paylaşmak istemiyorum</option><option>Önce teklif görmek istiyorum</option><option>Kesin bir bütçem var, görüşmede paylaşırım</option></select></div>
    </div>
  </div>
  <aside class="summary">
    <h3>İş listeniz</h3>
    <p class="small" id="planEmpty">Soldan oda seçerek başlayın.</p>
    <ul id="planSum"></ul>
    <button class="btn fill" id="planSend" data-send-label disabled>WhatsApp ile gönder</button>
    <p style="margin-top:14px"><button class="link" id="planReset">Listeyi temizle</button></p>
    <p class="small" style="margin-top:16px">Hazırlığınızı tamamlamak için <a class="link" href="/rehber/tadilat-oncesi-kontrol-listesi/">tadilat kontrol listesine</a> göz atın.</p>
  </aside>
</div></section>
{cta_band("Keşif için randevu alın", ("/hizmetler/tadilat-renovasyon/","Tadilat hizmeti"))}'''
    page("/tadilat-planlayici/", f"Tadilat Planlayıcı | Oda Oda Tadilat İş Listesi Oluşturun | {BR}",
         "Ücretsiz tadilat planlayıcı: mutfak, banyo, salon ve diğer odalar için yapılacak işleri seçin, listenizi kaydedin ve keşif-teklif için tek tıkla gönderin.",
         main, crumbs=cr, og="m5")


TR_ORDER = "abcçdefgğhıijklmnoöprsştuüvyz"
def tr_key(t):
    t = t.replace("I", "ı").replace("İ", "i").lower()
    return [TR_ORDER.index(c) if c in TR_ORDER else 100 + ord(c) for c in t]
def slugify(t):
    import unicodedata
    m = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    t = "".join(c for c in unicodedata.normalize("NFD", t.translate(m)) if not unicodedata.combining(c))
    return _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def rb_card(a):
    q = esc((a["title"] + " " + a["desc"] + " " + a["cat"]).lower())
    return post_card(a).replace('<a class="post"', f'<a class="post" data-cat="{a["cat"]}" data-q="{q}"', 1)

def rb_hub():
    counts = {c: sum(1 for a in ARTICLES if a["cat"] == c) for c in CATS}
    btns = "".join(f'<button data-rc="{c}">{c} <b>{counts[c]}</b></button>' for c in CATS if counts[c])
    order = sorted(ARTICLES, key=lambda a: (CATS.index(a["cat"]) if a["cat"] in CATS else 9))
    return f"""<section class="sec tight"><div class="wrap">
  <div class="rb-bar"><div class="filters" role="group" aria-label="Kategori"><button class="on" data-rc="all">Tümü <b>{len(ARTICLES)}</b></button>{btns}</div>
  <input type="search" id="rbSearch" placeholder="Rehberde ara: imar, mutfak, yalıtım…" aria-label="Rehberde ara"></div>
  <a class="rb-dict" href="/rehber/sozluk/"><span><b>Mimarlık ve inşaat sözlüğü</b><small>{len(GLOSSARY)} terim, sade açıklamalarla. TAKS'tan şapa, rölöveden iskâna.</small></span><em>Sözlüğü açın</em></a>
  <div class="posts" id="rbGrid">{"".join(rb_card(a) for a in order)}</div>
  <p class="empty" id="rbEmpty" hidden><b>Sonuç bulunamadı</b>Farklı bir kelimeyle aramayı ya da <a class="link" href="/rehber/sozluk/">sözlüğe</a> bakmayı deneyin.</p>
</div></section>"""

def build_glossary():
    cr = [("Ana sayfa","/"),("Rehber","/rehber/"),("Sözlük","/rehber/sozluk/")]
    terms = sorted(GLOSSARY, key=lambda t: tr_key(t[0]))
    groups = {}
    for t in terms:
        L = t[0][0].upper().replace("i", "İ")
        groups.setdefault(L, []).append(t)
    letters = "".join(f'<a href="#harf-{slugify(L) or "x"}">{L}</a>' for L in groups)
    body = ""
    for L, ts in groups.items():
        items = "".join(f'<div class="gt" id="{slugify(n)}" data-q="{esc((n+" "+d).lower())}"><dt>{n}</dt><dd>{d}</dd></div>' for n, d in ts)
        body += f'<section class="gl-grp" id="harf-{slugify(L) or "x"}"><h2>{L}</h2><dl>{items}</dl></section>'
    main = ph("Mimarlık ve inşaat terimleri sözlüğü", f"Mimarınızla, müteahhidinizle ya da ustanızla konuşurken karşınıza çıkan {len(GLOSSARY)} terimin sade açıklamaları.", cr) + f"""
<section class="sec tight"><div class="wrap">
  <div class="gl-bar"><input type="search" id="glSearch" placeholder="Terim ara: emsal, kot, mantolama…" aria-label="Sözlükte ara"><nav class="gl-letters" aria-label="Harfler">{letters}</nav></div>
  <div id="glList">{body}</div>
  <p class="empty" id="glEmpty" hidden><b>Terim bulunamadı</b>Aradığınız terimi bize sorabilirsiniz; sözlüğe ekleyelim.</p>
</div></section>
{cta_band("Terimlerle değil, projenizle uğraşın", ("/rehber/","Rehbere dönün"))}"""
    ld = [{"@type":"DefinedTermSet","@id":D+"/rehber/sozluk/#set","name":"Mimarlık ve inşaat terimleri sözlüğü","inLanguage":"tr-TR",
           "hasDefinedTerm":[{"@type":"DefinedTerm","name":n,"description":_re.sub(r"<[^>]+>","",d),"url":f"{D}/rehber/sozluk/#{slugify(n)}"} for n,d in terms]}]
    page("/rehber/sozluk/", f"Mimarlık ve İnşaat Terimleri Sözlüğü | TAKS, Emsal, Kot, İskân | {BR}",
         f"Mimarlık ve inşaat terimleri sözlüğü: TAKS, KAKS (emsal), kot, aks, rölöve, mantolama, iskân, şap ve {len(GLOSSARY)} terimin sade açıklamaları.",
         main, crumbs=cr, ld=ld, og="c2", ptype="CollectionPage")

def build_blog():
    cr=[("Ana sayfa","/"),("Rehber","/rehber/")]
    main = ph("Mimarlık rehberi", "İmar durumundan ruhsata, temelden çatıya, mutfak dolabından aydınlatmaya: projenizin her aşamasında işinize yarayacak detaylı ve sade yazılar.", cr) + rb_hub() + f'''
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Ücretsiz araçlar</h2><p>Okuduklarınızı kendi projenize uygulamanız için.</p></div>
  <div class="posts">{"".join(f'<a class="post" href="{u}"><h3>{n}</h3><p>{s}.</p><small>Aracı açın</small></a>' for u,n,s in TOOLS_NAV[:3])}</div>
</div></section>
{cta_band()}'''
    ld=[{"@type":"Blog","name":f"{NM} Rehber","url":D+"/rehber/","blogPost":[{"@type":"BlogPosting","headline":a["title"],"url":f"{D}/rehber/{a['slug']}/"} for a in ARTICLES]}]
    page("/rehber/", f"Mimarlık Rehberi | İmar, Proje, Ruhsat, İç Mimari ve Tadilat | {BR}",
         "Mimarlık rehberi: imar durumu, zemin etüdü, proje türleri, ruhsat ve iskân, villa yapımı, yalıtım, mutfak, aydınlatma, tadilat ve ticari mekân tasarımı üzerine detaylı yazılar.",
         main, crumbs=cr, ld=ld, og="c2", ptype="CollectionPage")

    for a in ARTICLES:
        path=f"/rehber/{a['slug']}/"
        cr=[("Ana sayfa","/"),("Rehber","/rehber/"),(a["title"],path)]
        if a.get("interactive"):
            toc="".join(f'<a href="#{g.lower().replace(" ","-").replace("ı","i").replace("ş","s").replace("ğ","g").replace("ü","u").replace("ö","o").replace("ç","c")}">{g}</a>' for g,_ in CHECK)
            content=f'''<div class="ck-bar"><span id="ckTxt">0 / 24 tamamlandı</span><div class="q-bar"><i id="ckBar" style="width:0"></i></div></div>
<p>Tadilatın sorunsuz geçmesi, büyük ölçüde işe başlamadan önce verilen kararlara bağlıdır. Bu listeyi ister kendi başınıza kullanın, ister tamamlayamadığınız maddeleri bize gönderip birlikte netleştirelim.</p>
{check_html()}
<p class="note">Listeyi bitirdiniz mi? Henüz netleşmeyen maddeleri bize gönderin, keşif sırasında birlikte çözelim.</p>
<p><button class="btn fill" id="ckSend">Açık maddeleri gönderin</button> &nbsp; <button class="link" id="ckReset">Listeyi sıfırla</button></p>'''
        else:
            toc="".join(f'<a href="#{i}">{t}</a>' for i,t,_ in a["body"])
            content="".join(f'<h2 id="{i}">{t}</h2>'+"".join(blocks) for i,t,blocks in a["body"])
        _same=[o for o in ARTICLES if o["slug"]!=a["slug"] and o["cat"]==a["cat"]]
        _rest=[o for o in ARTICLES if o["slug"]!=a["slug"] and o["cat"]!=a["cat"]]
        others="".join(post_card(o) for o in (_same+_rest)[:3])
        svc=next(s for s in SERVICES if s["slug"]==a["related_svc"])
        main=f'''<div class="progress" aria-hidden="true"></div>
<article>
{ph(a["title"], a["lead"], cr, img=a["img"]).replace('<p class="lead">', '<p class="lead">',1).replace("</h1>", "</h1>",1)}
<div class="wrap"><div class="meta"><a class="link" href="/rehber/#{slugify(a["cat"])}">{a["cat"]}</a><span>{a["mins"]} dk okuma</span><span>Güncelleme: 13 Aralık 2026</span></div></div>
<section class="sec" style="padding-top:50px"><div class="wrap art">
  <nav class="toc" aria-label="İçindekiler"><b>İçindekiler</b>{toc}</nav>
  <div class="prose">{content}</div>
</div></section>
</article>
<section class="sec light"><div class="wrap split">
  <div class="img" style="aspect-ratio:4/3">{IMG(svc["img"][1],sizes="(max-width:960px) 100vw, 50vw")}</div>
  <div><h2>{svc["name"]}</h2><p>{svc["lead"]}</p><p style="margin-top:26px"><a class="btn fill" href="/hizmetler/{svc["slug"]}/">Hizmeti inceleyin</a></p></div>
</div></section>
<section class="sec"><div class="wrap"><div class="sh"><h2>Okumaya devam edin</h2><p>Bu konuyla ilgili diğer rehber yazıları. Bilmediğiniz bir terim mi var? <a class="link" href="/rehber/sozluk/">Sözlüğe</a> bakın.</p></div><div class="posts">{others}</div></div></section>
{cta_band()}'''
        ld=[{"@type":"Article","@id":D+path+"#article","headline":a["title"],"description":a["desc"],"image":[OG(a["img"])],
             "datePublished":"2026-12-13","dateModified":SITE["updated"],"inLanguage":"tr-TR",
             "author":{"@type":"Organization","name":NM,"url":D+"/"},"publisher":{"@id":D+"/#org"},"mainEntityOfPage":D+path}]
        page(path, f'{a["title"]} | {BR}', a["desc"], main, crumbs=cr, ld=ld, og=a["img"], ptype="Article")


def sector_card(x, sizes="(max-width:960px) 100vw, 33vw"):
    return f'<a class="svc sm" href="/projeler/{x["slug"]}/">{IMG(x["img"][0],sizes=sizes,alt=x["name"]+" — "+ALT(x["img"][0]))}<div><small>{x["group"]}</small><h3>{x["name"]}</h3><span>Projeyi inceleyin</span></div></a>'

def build_projects():
    cr=[("Ana sayfa","/"),("Projeler","/projeler/")]
    kon="".join(sector_card(x) for x in SECTORS if x["group"]=="Konut")
    tic="".join(sector_card(x) for x in SECTORS if x["group"]=="Ticari")
    main = ph("Evlerden işletmelere, her ölçekte proje", f"Villa, daire, mutfak ve banyodan kafe, mağaza, ofis, otel ve kliniklere kadar {CITY}'da tasarlıyor, anahtar teslim uyguluyoruz.", cr, img="k1") + f"""
<section class="sec"><div class="wrap">
  <div class="sh"><h2>Konut projeleri</h2><p>Yaşadığınız evi sıfırdan inşa ediyor ya da baştan yeniliyoruz.</p></div>
  <div class="svc-grid four">{kon}</div>
</div></section>
<section class="sec panel"><div class="wrap">
  <div class="sh"><h2>Ticari mekânlar</h2><p>İşletmenizin kimliğini yansıtan, çalışanı ve müşteriyi düşünen mekânlar.</p></div>
  <div class="svc-grid three">{tic}</div>
</div></section>
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Anahtar teslim ne demek?</h2><p>Proje türü ne olursa olsun, bütün süreci tek sözleşme ve tek ekiple yürütüyoruz.</p></div>
  <div class="steps four">
    <div class="step"><span class="n">1</span><h3>Tek muhatap</h3><p>Tasarımdan uygulamaya tüm ekipleri biz yönetiyoruz.</p></div>
    <div class="step"><span class="n">2</span><h3>Tek bütçe</h3><p>Kalem kalem yazılı teklifle neye ödeme yaptığınızı bilirsiniz.</p></div>
    <div class="step"><span class="n">3</span><h3>Tek takvim</h3><p>Yazılı iş programıyla teslim tarihiniz baştan bellidir.</p></div>
    <div class="step"><span class="n">4</span><h3>Hazır teslim</h3><p>Mekânı temizlenmiş ve kullanıma hazır teslim ediyoruz.</p></div>
  </div>
</div></section>
{cta_band("Projenizin türü listede yok mu?")}"""
    ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{D}/projeler/{x['slug']}/","name":x["name"]} for i,x in enumerate(SECTORS)]}]
    page("/projeler/", f"Projeler | Villa, Daire, Mutfak, Banyo, Kafe, Mağaza, Ofis {CITY} | {BR}",
         f"{NM} proje türleri: {CITY}'da anahtar teslim villa, daire tadilatı, mutfak ve banyo tasarımı, kafe-restoran, mağaza, ofis, otel ve klinik projeleri.",
         main, crumbs=cr, ld=ld, og="k1", ptype="CollectionPage")

    for x in SECTORS:
        path=f"/projeler/{x['slug']}/"
        cr=[("Ana sayfa","/"),("Projeler","/projeler/"),(x["name"],path)]
        scope="".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in x["scope"])
        focus="".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in x["focus"])
        gal="".join(f'<button data-lb="{x["slug"]}" data-src="{U(k,2200)}" data-cap="{esc(ALT(k))}" aria-label="Büyüt: {esc(ALT(k))}">{IMG(k,sizes="(max-width:960px) 50vw, 30vw")}</button>' for k in x["img"])
        steps="".join(f'<div class="step"><span class="n">{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(x["steps"]))
        same=[y for y in SECTORS if y["group"]==x["group"] and y["slug"]!=x["slug"]][:3]
        side="".join(f'<a href="/projeler/{y["slug"]}/"{" aria-current=page" if y["slug"]==x["slug"] else ""}>{y["name"]}</a>' for y in SECTORS)
        svc=next(v for v in SERVICES if v["slug"]==x["svc"]); art=ART[x["post"]]
        main = ph(x["h1"], x["lead"], cr, img=x["img"][0]) + f"""
<section class="sec"><div class="wrap svc-body">
  <div>
    <div class="prose">{"".join("<p>"+p+"</p>" for p in x["intro"])}</div>
    <div class="gal wide">{gal}</div>
    <h2 class="h2s">Neleri kapsar</h2>
    <div class="feat">{scope}</div>
  </div>
  <aside class="aside">
    <h3>{x["name"]} projeniz için teklif alın</h3>
    <p>Kısaca anlatın, keşif için size bir iş günü içinde dönüş yapalım.</p>
    <a class="btn fill" href="/teklif-al/?tur={x["slug"]}">Teklif alın</a>
    <a class="btn ghost" href="/tadilat-planlayici/">İş listenizi çıkarın</a>
    <nav aria-label="Diğer proje türleri">{side}</nav>
  </aside>
</div></section>
<section class="sec panel"><div class="wrap split">
  <div><h2>Tasarımda öncelik verdiklerimiz</h2><p>{x["short"]} projelerinde sonucu belirleyen, deneyimle öğrenilmiş detaylar.</p></div>
  <div class="facts">{focus}</div>
</div></section>
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Süreç nasıl ilerler</h2><p>Her aşamayı önceden bilir, kararları zamanında verirsiniz.</p></div>
  <div class="steps four">{steps}</div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sh"><h2>Sık sorulanlar</h2><p>Başka bir sorunuz varsa <a class="link" href="/sss/">tüm soruları</a> inceleyebilir ya da bize yazabilirsiniz.</p></div>
  {faq_html(x["faq"])}
</div></section>
<section class="sec panel"><div class="wrap">
  <div class="sh"><h2>Bunlar da ilginizi çekebilir</h2><p>Benzer proje türleri ve ilgili rehber yazımız.</p></div>
  <div class="svc-grid three">{"".join(sector_card(y) for y in same)}</div>
  <div class="posts" style="margin-top:clamp(30px,4vw,50px)">{post_card(art)}<a class="post" href="/hizmetler/{svc["slug"]}/"><div class="im">{IMG(svc["img"][1],sizes="(max-width:960px) 100vw, 33vw")}</div><small>Hizmet</small><h3>{svc["name"]}</h3><p>{svc["lead"]}</p></a></div>
</div></section>
{cta_band(f"{x['name']} projenizi konuşalım")}"""
        ld=[{"@type":"Service","@id":D+path+"#service","name":f"{x['name']} tasarım ve uygulama","serviceType":x["name"],"description":x["desc"],
             "provider":{"@id":D+"/#org"},"areaServed":{"@type":"City","name":CITY},"url":D+path,"image":U(x["img"][0],1200),
             "hasOfferCatalog":{"@type":"OfferCatalog","name":x["name"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b}} for a,b in x["scope"]]}},
            faq_ld(x["faq"])]
        page(path, x["title"], x["desc"], main, crumbs=cr, ld=ld, og=x["img"][0])


WZ_TYPES = [("anahtar-teslim-villa","Villa / müstakil ev","Sıfırdan yapı, anahtar teslim"),
            ("daire-tadilati","Daire tadilatı","Komple ya da kısmi yenileme"),
            ("mutfak-tasarimi","Mutfak","Tasarım, dolap, tezgah"),
            ("banyo-tasarimi","Banyo","Yalıtımdan armatüre"),
            ("kafe-restoran","Kafe / restoran","Konseptten açılışa"),
            ("magaza-showroom","Mağaza / showroom","Teşhir, vitrin, akış"),
            ("ofis-tasarimi","Ofis","Çalışma alanı planlaması"),
            ("otel-butik-otel","Otel / butik otel","Lobi, oda, ortak alan"),
            ("klinik-salon","Klinik / salon","Kuaför, güzellik, klinik"),
            ("diger","Başka bir şey","Kısaca anlatacağım")]

def wz_radio(name, items, cols=""):
    out=[]
    for it in items:
        v,t,d = (it+("",""))[:3] if isinstance(it,tuple) else (it,it,"")
        slug = v if name=="tur" else ""
        val = t if name=="tur" else v
        out.append(f'<label class="wz-card"><input type="radio" name="{name}" value="{esc(val)}"{f" data-slug={slug}" if slug else ""}><span><b>{t}</b>{f"<small>{d}</small>" if d else ""}</span></label>')
    return f'<div class="wz-opts{cols}">{"".join(out)}</div>'

def wz_chips(name, items, kind="checkbox"):
    return '<div class="chips">'+"".join(f'<label class="chip"><input type="{kind}" name="{name}" value="{esc(i)}"><span>{i}</span></label>' for i in items)+'</div>'

def build_wizard():
    cr=[("Ana sayfa","/"),("Teklif Al","/teklif-al/")]
    dist="".join(f"<option>{d}</option>" for d in SITE["districts"])
    main = f"""
<section class="ph wz-ph"><div class="wrap">{crumbs_html(cr)}<h1>Projenizi anlatın, size özel teklif hazırlayalım</h1><p class="lead">Altı kısa adım, yaklaşık iki dakika. Cevaplarınız bu cihazda saklanır; istediğiniz an kaldığınız yerden devam edebilirsiniz.</p></div></section>
<section class="sec tight"><div class="wrap wz-wrap">
<form class="wz" id="wizard" novalidate>
  <div class="wz-top"><span id="wzNum">Adım 1 / 6</span><button type="button" class="link" id="wzReset">Baştan başla</button></div>
  <div class="q-bar"><i id="wzBar" style="width:0"></i></div>

  <fieldset class="wz-step" data-step="1" data-req="tur" data-auto>
    <legend>Ne yaptırmak istiyorsunuz?</legend>
    <p class="wz-help">Size en yakın olanı seçin. Birden fazla işiniz varsa ana işi seçip ayrıntıyı sonra yazabilirsiniz.</p>
    {wz_radio("tur", WZ_TYPES)}
  </fieldset>

  <fieldset class="wz-step" data-step="2" data-req="kapsam" data-auto hidden>
    <legend>Bizden nasıl bir destek bekliyorsunuz?</legend>
    <p class="wz-help">Emin değilseniz sorun değil; keşifte birlikte netleştiririz.</p>
    {wz_radio("kapsam", [("Tasarım ve uygulama","Tasarım + uygulama","Anahtar teslim, tek ekip"),("Sadece tasarım / proje","Sadece tasarım / proje","Çizim, 3D ve teknik proje"),("Sadece uygulama","Sadece uygulama","Elimde hazır bir proje var"),("Henüz karar vermedim","Henüz karar vermedim","Seçenekleri konuşalım")], " two")}
  </fieldset>

  <fieldset class="wz-step" data-step="3" hidden>
    <legend>Mekânı biraz tanıyalım</legend>
    <div class="fld"><label class="lbl" for="wzArea">Yaklaşık alan (m²)</label>
      <div class="range-row"><input type="range" id="wzAreaR" min="5" max="1000" step="5" value="100" aria-label="Alan kaydırıcı"><input type="number" id="wzArea" name="alan" min="1" inputmode="numeric" placeholder="Bilmiyorum"></div>
      <p class="small">Bilmiyorsanız boş bırakın.</p></div>
    <div class="fld"><label class="lbl" for="wzIlce">Konum</label><select id="wzIlce" name="ilce"><option value="">İlçe seçin</option>{dist}</select></div>
    <div class="fld"><span class="lbl">Mekânın durumu</span>{wz_chips("durum",["Mekân / arsa hazır","Kiralama veya satın alma aşamasında","Henüz arıyorum"],"radio")}</div>
  </fieldset>

  <fieldset class="wz-step" data-step="4" data-req="zaman" hidden>
    <legend>Ne zaman başlamak istiyorsunuz?</legend>
    {wz_chips("zaman",["Hemen","1–3 ay içinde","3–6 ay içinde","Sadece fikir topluyorum"],"radio")}
    <div class="fld" style="margin-top:30px"><span class="lbl">Bütçe</span>{wz_chips("butce",["Önce teklif görmek istiyorum","Belirli bir bütçem var"],"radio")}
      <input type="text" id="wzBudget" name="butce_tutar" placeholder="Bütçeniz (isteğe bağlı)" hidden></div>
    <p class="small">Yeni yapılar için yaklaşık maliyeti <a class="link" href="/yapi-maliyeti-hesaplama/" target="_blank">hesaplayıcıdan</a> görebilirsiniz.</p>
  </fieldset>

  <fieldset class="wz-step" data-step="5" hidden>
    <legend>Aklınızdakini anlatın</legend>
    <div class="fld"><label class="lbl" for="wzMsg">Projeniz hakkında (isteğe bağlı)</label><textarea id="wzMsg" name="mesaj" placeholder="Örneğin: 3+1 dairemizin mutfak ve banyosunu yenilemek, salonla mutfak arasını açmak istiyoruz."></textarea></div>
    <div class="fld"><span class="lbl">İsterseniz ekleyin</span>{wz_chips("ekler",["3D görselleştirme","Mobilya dahil olsun","Keşif randevusu istiyorum","Malzeme seçiminde destek"])}</div>
    <p class="small">Fotoğraf, plan ya da ilham görselleriniz varsa gönderimden sonra WhatsApp üzerinden iletebilirsiniz. <a class="link" href="/ilham-galerisi/" target="_blank">İlham panonuzu</a> da paylaşabilirsiniz.</p>
  </fieldset>

  <fieldset class="wz-step" data-step="6" hidden>
    <legend>Size nasıl ulaşalım?</legend>
    <div class="form">
      <div class="fld"><label class="lbl" for="wzAd">Adınız *</label><input id="wzAd" name="ad" autocomplete="name" required></div>
      <div class="fld"><label class="lbl" for="wzTel">Telefonunuz *</label><input id="wzTel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required placeholder="05xx xxx xx xx"></div>
      <div class="fld"><label class="lbl" for="wzMail">E-posta</label><input id="wzMail" name="eposta" type="email" autocomplete="email"></div>
      <div class="fld"><label class="lbl" for="wzSaat">Size uygun saat</label><select id="wzSaat" name="saat"><option>Fark etmez</option><option>Sabah (09–12)</option><option>Öğleden sonra (12–17)</option><option>Akşam (17–20)</option></select></div>
      <div class="fld full"><span class="lbl">Nasıl dönelim?</span>{wz_chips("tercih",["WhatsApp","Telefon","E-posta"],"radio")}</div>
      <label class="toggle full"><input type="checkbox" name="onay" id="wzOnay" required> Bilgilerimin yalnızca bu talep için benimle iletişime geçilmesinde kullanılmasını kabul ediyorum.</label>
    </div>
  </fieldset>

  <div class="wz-step wz-sum" data-step="7" hidden>
    <h2>Talebinizi kontrol edin</h2>
    <p class="wz-help">Bir şeyi değiştirmek isterseniz yanındaki bağlantıya dokunun.</p>
    <dl id="wzSum"></dl>
  </div>

  <div class="wz-step wz-done" data-step="8" hidden>
    <h2>Talebiniz hazır</h2>
    <p id="wzDoneTxt"></p>
    <div class="steps" style="margin-top:30px">
      <div class="step"><span class="n">1</span><h3>İnceleme</h3><p>Talebinizi ekibimiz inceler, gerekirse kısa bir soru için sizi arar.</p></div>
      <div class="step"><span class="n">2</span><h3>Keşif</h3><p>Uygun bir gün belirleyip mekânı ya da arsayı yerinde görürüz.</p></div>
      <div class="step"><span class="n">3</span><h3>Teklif</h3><p>Kalem kalem yazılı teklif ve iş programını size sunarız.</p></div>
    </div>
    <p style="margin-top:26px"><button type="button" class="btn ghost" id="wzResend">Tekrar gönder</button> <a class="btn ghost" href="/projeler/">Projeleri inceleyin</a></p>
  </div>

  <p class="wz-err" id="wzErr" role="alert"></p>
  <div class="wz-nav"><button type="button" class="btn ghost" id="wzBack">Geri</button><button type="button" class="btn fill" id="wzNext">Devam</button></div>
</form>

<aside class="wz-side">
  <h3>Talebiniz</h3>
  <ul id="wzLive"><li class="small">Seçimleriniz burada görünecek.</li></ul>
  <div class="wz-note"><b>Ücretsiz ve bağlayıcı değil</b><span>Teklif almak hiçbir yükümlülük doğurmaz.</span></div>
  <div class="wz-note"><b>Bir iş günü içinde dönüş</b><span>Talebinizi aldıktan sonra sizinle iletişime geçiyoruz.</span></div>
</aside>
</div></section>"""
    page("/teklif-al/", f"Teklif Al | Mimarlık, İç Mimari, İnşaat ve Tadilat {CITY} | {BR}",
         f"{NM}'dan ücretsiz teklif alın: villa, daire tadilatı, mutfak, banyo, kafe, mağaza, ofis ve otel projeniz için 2 dakikalık formu doldurun, size dönüş yapalım.",
         main, crumbs=cr, og="c2", ptype="ContactPage")


REGIONS = build_regions(BR)

def de(n):
    v=[c for c in n.lower() if c in "aıoueiöü"][-1]
    t="t" if n[-1].lower() in "fsthçşkp" else "d"
    return t+("a" if v in "aıou" else "e")

def build_regions_pages():
    cr=[("Ana sayfa","/"),("Hizmet Bölgeleri","/bolgeler/")]
    cards="".join(f'<a class="svc sm" href="/bolgeler/{r["slug"]}/">{IMG(r["img"],sizes="(max-width:960px) 100vw, 33vw",alt=r["name"]+" — "+ALT(r["img"]))}<div><small>{CITY}</small><h3>{r["name"]}</h3><span>Bölge sayfasını açın</span></div></a>' for r in REGIONS)
    main = ph(f"{CITY} genelinde hizmet bölgelerimiz", f"Merkezden sahile, sanayiden yeni yerleşim alanlarına kadar {CITY}'nın farklı ilçelerinde konut ve ticari projeleri yerinde yürütüyoruz.", cr, img="e9") + f"""
<section class="sec"><div class="wrap">
  <div class="sh"><h2>İlçeler</h2><p>Her ilçenin yapı stoku ve ihtiyaçları farklı. Bölgenize özel sayfada sık yapılan işleri ve dikkat ettiğimiz noktaları bulabilirsiniz.</p></div>
  <div class="svc-grid three">{cards}</div>
  <p class="small" style="margin-top:28px">İlçeniz listede yok mu? {CITY} ve çevresindeki diğer ilçeler için de <a class="link" href="/teklif-al/">teklif formundan</a> bize ulaşabilirsiniz.</p>
</div></section>
{cta_band()}"""
    ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{D}/bolgeler/{r['slug']}/","name":r["name"]} for i,r in enumerate(REGIONS)]}]
    page("/bolgeler/", f"Hizmet Bölgeleri | {CITY} İlçelerinde Mimarlık, İç Mimari ve Tadilat | {BR}",
         f"{NM} hizmet bölgeleri: Nilüfer, Osmangazi, Yıldırım, Mudanya, Gemlik ve İnegöl başta olmak üzere {CITY} genelinde mimarlık, iç mimari, inşaat ve tadilat.",
         main, crumbs=cr, ld=ld, og="e9", ptype="CollectionPage")

    SEC={x["slug"]:x for x in SECTORS}
    for r in REGIONS:
        path=f"/bolgeler/{r['slug']}/"
        cr=[("Ana sayfa","/"),("Hizmet Bölgeleri","/bolgeler/"),(r["name"],path)]
        secs=[SEC[k] for k in r["sectors"] if k in SEC]
        notes="".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in r["notes"])
        others="".join(f'<a href="/bolgeler/{o["slug"]}/">{o["name"]}</a>' for o in REGIONS if o["slug"]!=r["slug"])
        quick="".join(f'<a href="/projeler/{x["slug"]}/">{x["name"]}</a>' for x in secs[:5])
        main = ph(r["h1"], r["lead"], cr, img=r["img"]) + f"""
<section class="sec"><div class="wrap svc-body">
  <div class="prose">{"".join("<p>"+p+"</p>" for p in r["intro"])}</div>
  <aside class="aside">
    <h3>{r["name"]} projeniz için teklif alın</h3>
    <p>Kısaca anlatın, keşif için size bir iş günü içinde dönüş yapalım.</p>
    <a class="btn fill" href="/teklif-al/?ilce={r["name"]}">Teklif alın</a>
    <nav aria-label="{r["name"]} için sık talep edilenler">{quick}</nav>
  </aside>
</div></section>
<section class="sec panel"><div class="wrap">
  <div class="sh"><h2>{r["name"]}'{de(r["name"])} sık yaptığımız işler</h2><p>Bölgedeki taleplere göre en çok konuştuğumuz proje türleri.</p></div>
  <div class="svc-grid three">{"".join(sector_card(x) for x in secs)}</div>
</div></section>
<section class="sec light"><div class="wrap split">
  <div><h2>{r["name"]} projelerinde dikkat ettiklerimiz</h2><p class="mute">Bölgenin yapı stoku ve kullanım alışkanlıkları, tasarım ve uygulama kararlarımızı doğrudan etkiler.</p></div>
  <div class="facts lt">{notes}</div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sh"><h2>Sık sorulanlar</h2><p>Başka bir sorunuz varsa <a class="link" href="/sss/">tüm soruları</a> inceleyebilirsiniz.</p></div>
  {faq_html(r["faq"])}
  <nav class="rlinks" aria-label="Diğer bölgeler"><b>Diğer bölgeler</b>{others}</nav>
</div></section>
{cta_band(r['name']+"'"+de(r['name'])+"ki projenizi konuşalım")}"""
        ld=[{"@type":"Service","@id":D+path+"#service","name":f"{r['name']} mimarlık, iç mimari ve tadilat","serviceType":"Mimarlık, iç mimari, inşaat ve tadilat",
             "description":r["desc"],"provider":{"@id":D+"/#org"},"url":D+path,"image":U(r["img"],1200),
             "areaServed":{"@type":"AdministrativeArea","name":f"{r['name']}, {CITY}","containedInPlace":{"@type":"City","name":CITY}}},
            faq_ld(r["faq"])]
        page(path, r["title"], r["desc"], main, crumbs=cr, ld=ld, og=r["img"])

FAQ_ALL=[
 ("Hangi bölgelerde hizmet veriyorsunuz?",f"Merkezimiz {CITY}'dadır ve {CITY} ile çevresindeki projeleri yerinde yürütüyoruz. Farklı bir şehirdeki projeniz için de bizimle iletişime geçebilirsiniz."),
 ("İlk görüşme ücretli mi?","Hayır. İlk görüşmede projenizi, beklentilerinizi ve bütçenizi dinliyor, size nasıl bir yol izlenebileceğini anlatıyoruz."),
 ("Sadece tasarım ya da sadece uygulama hizmeti alabilir miyim?","Evet. Mimari veya iç mimari projeyi tek başına alabilir, başka bir ekibin hazırladığı projenin uygulamasını da bize yaptırabilirsiniz. En iyi sonucu ise tasarım ve uygulamanın aynı ekipte olduğu projelerde alıyoruz."),
 ("Teklifi nasıl hazırlıyorsunuz?","Keşif ve ihtiyaç analizinden sonra işleri kalem kalem ayırıyor, her kalemin kapsamını ve süresini yazılı olarak sunuyoruz. Böylece neye ödeme yaptığınızı açıkça görürsünüz."),
 ("Yaklaşık maliyeti görüşmeden önce öğrenebilir miyim?","Yeni yapılar için <a href=\"/yapi-maliyeti-hesaplama/\">yapı maliyeti hesaplayıcımız</a> 2026 resmi birim maliyetleriyle bir başlangıç fikri verir. Tadilat için <a href=\"/tadilat-planlayici/\">tadilat planlayıcımızla</a> iş listenizi çıkarıp teklif isteyebilirsiniz."),
 ("Projeyi yapılmadan önce görebilir miyim?","Evet. Tasarım aşamasında iç ve dış mekânları 3D görsellerle sunuyoruz; malzeme ve renk kararlarını bu görseller üzerinden birlikte veriyoruz."),
 ("Süreci nasıl takip edeceğim?","Her projede yazılı bir iş programı hazırlıyor, uygulama süresince düzenli fotoğraf ve ilerleme bilgisi paylaşıyoruz."),
 ("Ödemeler nasıl planlanıyor?","Ödemeler sözleşmede tanımlanan iş aşamalarına bağlanır. Böylece ödenen tutar ile tamamlanan iş arasındaki denge korunur."),
 ("Tarzımı nasıl anlatacağımı bilmiyorum, ne yapmalıyım?","<a href=\"/stil-testi/\">Stil testimizi</a> çözebilir ya da <a href=\"/ilham-galerisi/\">ilham galerisinden</a> beğendiğiniz görselleri panonuza ekleyip bize gönderebilirsiniz."),
 ("Teslimden sonra bir sorun çıkarsa ne oluyor?","Teslimden sonra karşılaşılan sorunlar için bize ulaşmanız yeterli. Kapsam ve süreler sözleşmede yazılı olarak yer alır."),
]
def build_static():
    cr=[("Ana sayfa","/"),("Sık Sorulan Sorular","/sss/")]
    main = ph("Sık sorulan sorular", "Mimari proje, iç mimari, inşaat ve tadilat süreçleriyle ilgili en çok merak edilenler.", cr) + f'''
<section class="sec tight"><div class="wrap" style="max-width:960px">{faq_html(FAQ_ALL)}</div></section>{cta_band("Sorunuzun cevabı burada yok mu?")}'''
    page("/sss/", f"Sık Sorulan Sorular | Mimarlık, İnşaat ve Tadilat | {BR}",
         "Mimari proje, iç mimari, anahtar teslim inşaat ve tadilat hakkında sık sorulan sorular: teklif, süreç, ödeme, 3D görselleştirme ve daha fazlası.",
         main, crumbs=cr, ld=[faq_ld(FAQ_ALL)], og="c2", ptype="FAQPage")

    cr=[("Ana sayfa","/"),("Hakkımızda","/hakkimizda/")]
    main = ph("Tasarlayan da, yapan da aynı ekip", f"{NM}, mimarlık ve inşaatı tek çatı altında buluşturan {CITY} merkezli bir tasarım ve uygulama ofisidir.", cr, img="c2") + f'''
<section class="sec"><div class="wrap split">
  <div class="img">{IMG("e6",sizes="(max-width:960px) 100vw, 50vw")}</div>
  <div>
    <h2>Çizgiden yapıya, tek elden</h2>
    <p>Bir yapının en çok zarar gördüğü an, çizimlerin bir ekipten diğerine el değiştirdiği andır. Biz bu anı ortadan kaldırmak için kurulduk: Projeyi çizen mimarlar, şantiyede de sorumluluk alır.</p>
    <p>Logomuzdaki iki kelime bu yüzden yan yana durur: Design ve Architecture. Tasarımı yaparken uygulamayı, uygulamayı yaparken tasarımı düşünürüz.</p>
    <p>Villa ve dairelerden kafe, mağaza, ofis ve otellere kadar mimari tasarım, iç mimari, anahtar teslim inşaat ve tadilat projelerinde müşterilerimize tek bir muhatap, tek bir takvim ve kalem kalem şeffaf bir bütçe sunuyoruz.</p>
  </div>
</div></section>
<section class="sec light"><div class="wrap">
  <div class="sh"><h2>Nasıl çalışırız</h2><p>Her projede aynı ilkelere bağlı kalırız.</p></div>
  <div class="steps four">
    <div class="step"><span class="n">1</span><h3>Önce dinleriz</h3><p>Çizime başlamadan önce yaşam düzeninizi ve beklentilerinizi anlarız.</p></div>
    <div class="step"><span class="n">2</span><h3>Önceden gösteririz</h3><p>Her kararı 3D görsellerle yapılmadan önce birlikte görürüz.</p></div>
    <div class="step"><span class="n">3</span><h3>Yazılı söz veririz</h3><p>Kapsam, bütçe ve takvim her zaman yazılıdır.</p></div>
    <div class="step"><span class="n">4</span><h3>Sahada oluruz</h3><p>Projeyi çizen ekip, uygulamanın da başındadır.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap"><div class="sh"><h2>Hizmetlerimiz</h2><p>İhtiyacınız olan aşamadan başlayın.</p></div>
<div class="svc-grid">{"".join(f'<a class="svc" href="/hizmetler/{s["slug"]}/">{IMG(s["img"][0],sizes="(max-width:960px) 100vw, 50vw",alt=s["name"])}<div><h3>{s["name"]}</h3><span>Detayları görün</span></div></a>' for s in SERVICES)}</div></div></section>
{cta_band()}'''
    page("/hakkimizda/", f"Hakkımızda | {NM} — {CITY} Mimarlık ve İnşaat Ofisi",
         f"{NM} ({BR}) hakkında: mimari tasarım ve uygulamayı tek çatı altında buluşturan {CITY} merkezli ofis. Çalışma ilkelerimiz ve hizmetlerimiz.",
         main, crumbs=cr, og="e6", ptype="AboutPage")

    cr=[("Ana sayfa","/"),("İletişim","/iletisim/")]
    ph_html = f'<div><span>Telefon</span><a href="tel:{SITE["phone"].replace(" ","")}">{SITE["phone"]}</a></div>' if SITE["phone"] else ""
    ad_html = f'<div><span>Adres</span><p>{esc(SITE["address"])}</p></div>' if SITE["address"] else f'<div><span>Bölge</span><p>{CITY}</p></div>'
    mp = f'<div class="map"><iframe title="Konum haritası" loading="lazy" src="https://www.google.com/maps?q={html.escape(SITE["map_query"])}&output=embed"></iframe></div>' if SITE["map_query"] else ""
    main = ph("Projenizi konuşalım", "Kısaca anlatın, size en geç bir iş günü içinde dönüş yapalım. Ofisimizde de sizi ağırlamaktan memnuniyet duyarız.", cr) + f'''
<section class="sec tight"><div class="wrap">
  <div class="contact">
    <div class="info">
      {ph_html}
      <div><span>E-posta</span><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></div>
      {ad_html}
      <div><span>Instagram</span><a href="https://www.instagram.com/{SITE["instagram"]}/" target="_blank" rel="noopener">@{SITE["instagram"]}</a></div>
      <div><span>Detaylı teklif</span><p style="font-size:16px;color:var(--mute)">Projenizi adım adım anlatmak için <a class="link" href="/teklif-al/">teklif formunu</a> doldurun; 2 dakika sürer.</p></div>
      <div><span>Görüşmeden önce</span><p style="font-size:16px;color:var(--mute)"><a class="link" href="/yapi-maliyeti-hesaplama/">Maliyetinizi hesaplayın</a>, <a class="link" href="/tadilat-planlayici/">tadilat listenizi çıkarın</a> ya da <a class="link" href="/ilham-galerisi/">ilham panonuzu</a> oluşturun.</p></div>
    </div>
    <form class="form" id="contactForm" novalidate>
      <div class="fld"><label for="f-ad">Adınız</label><input id="f-ad" name="ad" autocomplete="name" required></div>
      <div class="fld"><label for="f-tel">Telefonunuz</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" required></div>
      <div class="fld"><label for="f-tur">Proje türü</label><select id="f-tur" name="tur"><option>Mimari tasarım</option><option>İç mimari</option><option>İnşaat / anahtar teslim</option><option>Tadilat / renovasyon</option><option>Diğer</option></select></div>
      <div class="fld"><label for="f-konum">Proje konumu</label><input id="f-konum" name="konum" placeholder="İlçe / mahalle"></div>
      <div class="fld full"><label for="f-msj">Projenizden bahsedin</label><textarea id="f-msj" name="msj" placeholder="Metrekare, beklentileriniz, zamanlama…"></textarea></div>
      <button class="btn fill" type="submit" data-send-label>WhatsApp ile gönder</button>
      <p class="form-note" id="formNote">Mesajınız doğrudan bize iletilir, bilgileriniz başka bir yerde saklanmaz.</p>
    </form>
  </div>
  {mp}
</div></section>'''
    page("/iletisim/", f"İletişim | {NM} {CITY} — Teklif Alın",
         f"{NM} ile iletişime geçin: {CITY} mimari proje, iç mimari, inşaat ve tadilat için teklif ve keşif talebi. E-posta ve Instagram @{SITE['instagram']}.",
         main, crumbs=cr, og="e7", ptype="ContactPage")

def build_misc():
    # 404
    global PAGES
    main = f'<section class="ph" style="min-height:70svh;display:flex;align-items:center"><div class="wrap"><h1>Aradığınız sayfa burada değil</h1><p class="lead">Adres değişmiş ya da yanlış yazılmış olabilir. Aşağıdaki bağlantılardan devam edebilirsiniz.</p><div class="hero-act"><a class="btn fill" href="/">Ana sayfa</a><a class="btn ghost" href="/hizmetler/">Hizmetler</a><a class="btn ghost" href="/ilham-galerisi/">İlham galerisi</a></div></div></section>'
    page("/404/", f"Sayfa bulunamadı | {BR}", "Aradığınız sayfa bulunamadı.", main, og="e2")
    PAGES.remove("/404/")
    shutil.move(os.path.join(OUT,"404","index.html"), os.path.join(OUT,"404.html")); os.rmdir(os.path.join(OUT,"404"))
    with open(os.path.join(OUT,"404.html"),encoding="utf-8") as f: t=f.read()
    t=t.replace('<meta name="robots" content="index, follow, max-image-preview:large">','<meta name="robots" content="noindex">')
    t=t.replace('href="../','href="/').replace('src="../','src="/').replace('"base":"../"','"base":"/"')
    with open(os.path.join(OUT,"404.html"),"w",encoding="utf-8") as f: f.write(t)
    # sitemap
    pri = lambda p: "1.0" if p=="/" else ("0.9" if p.startswith("/hizmetler/") else "0.8")
    urls="".join(f"<url><loc>{D}{p}</loc><lastmod>{SITE['updated']}</lastmod><priority>{pri(p)}</priority></url>\n" for p in PAGES)
    open(os.path.join(OUT,"sitemap.xml"),"w",encoding="utf-8").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    open(os.path.join(OUT,"CNAME"),"w").write(D.replace("https://","")+"\n")
    open(os.path.join(OUT,".nojekyll"),"w").write("")
    open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -14 128 128"><rect x="-14" y="-14" width="128" height="128" rx="14" fill="#191A18"/><g fill="none" stroke="#E2D9CB" stroke-width="4.2" color="#E2D9CB"><path d="M0 46.5V0H40.5M50.5 0H100V100H0V57"/><path d="M21.6 0V21"/><path d="M21.6 19.4L32.6 35.2H10.6Z" fill="currentColor" stroke="none"/><path stroke-linejoin="round" d="M14.2 92.6V67.3L28.3 92.6V67.3M37.2 92.6L47.4 67.3L57.6 92.6M41.2 82.8H53.6M64.8 92.6V67.3L76.1 83.4L87.3 67.3V92.6"/></g></svg>')
    open(os.path.join(OUT,"site.webmanifest"),"w",encoding="utf-8").write(json.dumps({"name":NM,"short_name":BR,"start_url":"/","display":"standalone","background_color":"#191A18","theme_color":"#191A18","icons":[{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"},{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/logo-512.png","sizes":"512x512","type":"image/png"}]},ensure_ascii=False))

if __name__=="__main__":
    build_home(); build_services(); build_projects(); build_gallery(); build_calc(); build_quiz(); build_planner(); build_blog(); build_glossary(); build_static(); build_wizard(); build_regions_pages(); build_misc()
    print(f"{len(PAGES)} sayfa üretildi:"); [print("  "+p) for p in PAGES]
