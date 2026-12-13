# -*- coding: utf-8 -*-
# Rehber yazıları B: İç mimari, Tadilat, Ticari mekân
def articles_b(IMG):
    F = lambda k, cap: '<figure>' + IMG(k, sizes="(max-width:960px) 100vw, 800px") + '<figcaption>' + cap + '</figcaption></figure>'
    return [
dict(slug="mutfak-dolabi-nasil-secilir", img="m3", cat="İç mimari", mins=9,
 title="Mutfak Dolabı Nasıl Seçilir? Yerleşim, Ölçüler, Kapak ve Tezgah Rehberi",
 desc="Mutfak tasarımında L, U, paralel ve ada yerleşim, tezgah yüksekliği ve ergonomik ölçüler, lake, akrilik, laminat kapaklar, kuvars ve porselen tezgahların karşılaştırması.",
 lead="Mutfak, evin en çok kullanılan ve en çok karar gerektiren mekânıdır. Doğru yerleşim ve ölçüler günlük işleri kolaylaştırır; doğru malzeme ise mutfağın yıllarca ilk günkü gibi kalmasını sağlar.",
 body=[("yerlesim","Yerleşim tipleri",[
  '''<ul><li><b>Tek duvar:</b> Dar ve küçük mutfaklar ya da açık planlı stüdyolar için.</li><li><b>L mutfak:</b> Köşeyi verimli kullanır, yemek masasına yer bırakır; en yaygın çözümdür.</li><li><b>U mutfak:</b> Bol tezgah ve depolama sağlar; geniş mutfaklarda idealdir.</li><li><b>Paralel (koridor):</b> Karşılıklı iki hat; dar ve uzun mutfaklarda verimlidir.</li><li><b>Ada mutfak:</b> Açık planlarda sosyal bir merkez oluşturur; çevresinde yeterli geçiş alanı gerektirir.</li></ul>
<p>Hangi yerleşimi seçerseniz seçin, buzdolabı, eviye ve ocak arasındaki yolun kısa ve engelsiz olması, yani klasik "çalışma üçgeni" fikri hâlâ iyi bir başlangıç noktasıdır.</p>''']),
 ("olculer","Ergonomik ölçüler",[
  '''<div class="tbl"><table><thead><tr><th>Ölçü</th><th>Yaygın değer</th></tr></thead><tbody>
<tr><td>Tezgah yüksekliği</td><td>Yaklaşık 90 cm (kullanıcının boyuna göre ayarlanabilir)</td></tr>
<tr><td>Alt dolap derinliği</td><td>Yaklaşık 60 cm</td></tr>
<tr><td>Tezgah ile üst dolap arası</td><td>Yaklaşık 50–65 cm</td></tr>
<tr><td>Üst dolap derinliği</td><td>Yaklaşık 30–35 cm</td></tr>
<tr><td>Ada çevresinde geçiş</td><td>Yaklaşık 100–120 cm</td></tr>
<tr><td>Ocak ile davlumbaz arası</td><td>Üreticinin önerdiği mesafe</td></tr></tbody></table></div>
<p>Bu değerler genel kabul görmüş aralıklardır; cihaz ölçüleri ve kullanıcıların boyu son kararı belirler. Ankastre cihazları tasarımdan önce seçmek, dolap ölçülerinin sonradan değişmesini önler.</p>''']),
 ("kapak","Kapak malzemeleri",[
  F("m4","Koyu renkli mat kapaklar mutfağa karakter katar") +
  '''<div class="tbl"><table><thead><tr><th>Kapak</th><th>Görünüm</th><th>Dikkat</th></tr></thead><tbody>
<tr><td>Lake (boyalı MDF)</td><td>Mat ya da parlak, sınırsız renk</td><td>Darbelere karşı özen ister; tamiri mümkündür</td></tr>
<tr><td>Akrilik</td><td>Yüksek parlaklık, derin renk</td><td>Çizilmeye karşı dikkat</td></tr>
<tr><td>Membran</td><td>Profilli, klasik formlar</td><td>Yüksek ısı kaynaklarına yakınlığa dikkat</td></tr>
<tr><td>Laminat / melamin</td><td>Ahşap ve düz renk desenleri</td><td>Ekonomik ve dayanıklı; kenar bantlarının kalitesi önemli</td></tr>
<tr><td>Masif / kaplama ahşap</td><td>Doğal, sıcak</td><td>Nem ve bakım; daha yüksek bütçe</td></tr></tbody></table></div>
<p>Kapak kadar önemli olan, gövde malzemesinin neme dayanıklılığı, menteşe ve rayların kalitesidir. Frenli (yavaş kapanan) menteşe ve tam açılır çekmece rayları kullanım konforunu belirgin şekilde artırır.</p>''']),
 ("tezgah","Tezgah seçimi",[
  '''<ul><li><b>Kuvars:</b> Gözeneksiz, leke tutmaz, çok seçenekli; sıcak tencereye karşı nihale kullanın.</li><li><b>Porselen / sinterlenmiş yüzey:</b> Isıya ve çizilmeye dayanıklı, ince ve modern görünüm; kenar darbelerine dikkat.</li><li><b>Granit:</b> Doğal ve dayanıklı; periyodik koruyucu uygulama gerekebilir.</li><li><b>Mermer:</b> Çok estetik ama asitli gıdalardan lekelenebilir.</li><li><b>Laminat:</b> En ekonomik seçenek; eviye ve birleşim yerlerinde neme karşı dikkatli işçilik ister.</li><li><b>Masif ahşap:</b> Sıcak bir görünüm; düzenli yağlama ister.</li></ul>''']),
 ("depolama","Depolama ve detaylar",[
  '''<p>Alt dolaplarda kapak yerine çekmeceler, köşelerde döner ya da çekilebilir mekanizmalar, tavana kadar uzanan uzun dolaplar ve kiler dolabı depolamayı büyük ölçüde artırır. Tezgah üstü priz sayısı, dolap altı aydınlatma ve çöp ayrıştırma modülleri de baştan planlanmalıdır.</p>
<p class="note">Mutfak projelerimiz için <a href="/projeler/mutfak-tasarimi/">mutfak tasarımı sayfamıza</a> göz atabilir, aydınlatma için <a href="/rehber/aydinlatma-tasarimi-rehberi/">aydınlatma rehberimizi</a> okuyabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),

dict(slug="aydinlatma-tasarimi-rehberi", img="s2", cat="İç mimari", mins=8,
 title="Ev Aydınlatma Tasarımı: Katmanlar, Renk Sıcaklığı ve Oda Oda Öneriler",
 desc="Evde aydınlatma nasıl planlanır? Genel, görev ve vurgu aydınlatması, Kelvin cinsinden renk sıcaklığı, CRI, lümen, dimmer kullanımı ve salon, mutfak, banyo, yatak odası için öneriler.",
 lead="Aynı oda, ışığı değiştiğinde bambaşka görünür. Aydınlatma, iç mimarinin en ucuz ama en etkili araçlarından biridir; yeter ki tesisat aşamasında doğru planlansın.",
 body=[("katman","Aydınlatma katmanları",[
  '''<ul><li><b>Genel aydınlatma:</b> Mekânın tamamını eşit şekilde aydınlatan temel ışık (gömme spotlar, lineer armatürler, tavan lambaları).</li><li><b>Görev aydınlatması:</b> Bir işin yapıldığı yüzeye odaklı ışık: mutfak tezgahı, çalışma masası, ayna önü.</li><li><b>Vurgu aydınlatması:</b> Bir tabloyu, dokulu bir duvarı ya da rafı öne çıkaran yönlendirilmiş ışık.</li><li><b>Dekoratif aydınlatma:</b> Kendisi bir obje olan sarkıt, lambader ve aplikler.</li></ul>
<p>İyi bir aydınlatma tasarımı bu katmanları birlikte kullanır ve her birini ayrı anahtarlardan kontrol edilebilir yapar.</p>''']),
 ("renk","Renk sıcaklığı ve renk sunumu",[
  '''<div class="tbl"><table><thead><tr><th>Renk sıcaklığı</th><th>Etkisi</th><th>Nerede?</th></tr></thead><tbody>
<tr><td>2700–3000 K (sıcak beyaz)</td><td>Rahat, samimi</td><td>Salon, yatak odası, yemek alanı</td></tr>
<tr><td>3500–4000 K (nötr beyaz)</td><td>Dengeli, net</td><td>Mutfak tezgahı, banyo, çalışma alanı</td></tr>
<tr><td>5000 K ve üzeri (soğuk beyaz)</td><td>Klinik, uyarıcı</td><td>Teknik hacimler, bazı ticari alanlar</td></tr></tbody></table></div>
<p><b>CRI (renk sunum indeksi)</b>, ışığın renkleri ne kadar doğal gösterdiğini anlatır. Yaşam alanlarında 90 ve üzeri CRI değerine sahip ürünler, ahşabın, cildin ve yemeklerin renklerini daha doğru gösterir. Aynı mekânda farklı renk sıcaklıklarını karıştırmamak bütünlüğü korur.</p>''']),
 ("oda","Oda oda öneriler",[
  F("s7","Gün ışığını tamamlayan katmanlı aydınlatma, salonu akşam da sıcak tutar") +
  '''<h3>Salon</h3><p>Kısılabilir genel ışık, okuma köşesinde lambader, duvar ya da raf vurguları. Tavanı tümüyle spotlarla doldurmak yerine ışığı ihtiyaç olan yerlere vermek daha etkilidir.</p>
<h3>Mutfak</h3><p>Üst dolap altına lineer ışık, tezgahı gölgede bırakmaz. Adanın üzerinde sarkıtlar hem görev hem dekoratif ışık sağlar.</p>
<h3>Banyo</h3><p>Ayna çevresinde yüzü önden ve yanlardan aydınlatan ışık; nem bölgelerine uygun koruma sınıfında (IP) armatürler.</p>
<h3>Yatak odası</h3><p>Yatak başında okuma ışığı, gece için alçak seviyeli yönlendirme ışığı ve sıcak tonlu genel aydınlatma.</p>
<h3>Koridor ve merdiven</h3><p>Duvar içi basamak ya da süpürgelik ışıkları güvenliği artırır, gece göz kamaştırmaz.</p>''']),
 ("plan","Tesisat aşamasında unutulmaması gerekenler",[
  '''<ul><li>Mobilya yerleşimini netleştirmeden armatür yeri belirlemeyin.</li><li>Kısılabilir armatürler için uyumlu dimmer ve sürücüleri birlikte seçin.</li><li>Sarkıt ve aplik için kablo çıkışlarını önceden bırakın.</li><li>Akıllı aydınlatma düşünüyorsanız altyapıyı şimdiden planlayın.</li></ul>
<p class="note">Işık ve renk birbirini etkiler. Duvar renkleri için <a href="/rehber/renk-secimi-rehberi/">renk seçimi rehberimize</a> bakabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),

dict(slug="zemin-kaplamalari-rehberi", img="s1", cat="İç mimari", mins=7,
 title="Zemin Kaplamaları Rehberi: Parke, Laminat, SPC, Seramik ve Mikro Beton",
 desc="Ev için zemin kaplaması seçimi: masif ve lamine parke, laminat (AC sınıfı), SPC ve vinil, porselen seramik, doğal taş, mikro beton ve epoksinin avantajları ve kullanım alanları.",
 lead="Zemin, evde en çok yıpranan ve en geniş yüzeydir. Seçerken yalnızca görünüme değil; nem, trafik, ısıtma sistemi ve bakım alışkanlıklarınıza da bakmak gerekir.",
 body=[("karsilastirma","Seçenekleri karşılaştırın",[
  '''<div class="tbl"><table><thead><tr><th>Kaplama</th><th>Artıları</th><th>Dikkat</th><th>Uygun alanlar</th></tr></thead><tbody>
<tr><td>Masif parke</td><td>Doğal, birkaç kez zımparalanabilir</td><td>Neme ve sıcaklık değişimine duyarlı</td><td>Salon, yatak odası</td></tr>
<tr><td>Lamine (çok katmanlı) parke</td><td>Gerçek ahşap yüzey, daha stabil</td><td>Üst katman kalınlığı ömrü belirler</td><td>Yaşam alanları, yerden ısıtma ile uyumlu seçenekler</td></tr>
<tr><td>Laminat</td><td>Ekonomik, dayanıklı yüzey</td><td>Suya karşı sınırlı; AC sınıfına bakın</td><td>Yatak odası, ofis</td></tr>
<tr><td>SPC / vinil</td><td>Suya dayanıklı, sessiz, hafif</td><td>Zemin düzgünlüğü önemli</td><td>Tadilatlar, mutfak, kiralık evler</td></tr>
<tr><td>Porselen seramik</td><td>Çok dayanıklı, suya ve lekeye dirençli</td><td>Sert ve soğuk hissi, derz bakımı</td><td>Islak hacimler, giriş, her yer</td></tr>
<tr><td>Doğal taş</td><td>Benzersiz doku, uzun ömür</td><td>Gözenekli taşlar koruyucu ister</td><td>Giriş, banyo, salon</td></tr>
<tr><td>Mikro beton / epoksi</td><td>Derzsiz, modern</td><td>Uygulama ustalığı kritik</td><td>Açık plan, ticari mekânlar</td></tr></tbody></table></div>''']),
 ("ipuclari","Seçerken dikkat edilecekler",[
  '''<ul><li><b>Aşınma sınıfı:</b> Laminatta AC, seramikte PEI gibi sınıflar yüzeyin dayanımını gösterir; yoğun kullanılan alanlar için yüksek sınıf seçin.</li><li><b>Yerden ısıtma:</b> Kaplamanın yerden ısıtmaya uygun olup olmadığını üreticiden teyit edin.</li><li><b>Kot farkları:</b> Farklı kaplamaların kalınlıkları farklıdır; odalar arasında eşik oluşmaması için şap kotları buna göre ayarlanmalı.</li><li><b>Akustik:</b> Apartmanlarda yüzen döşemelerin altına uygun ses yalıtım şiltesi kullanın.</li><li><b>Kaymazlık:</b> Banyo ve dış mekânda kaymaz yüzeyli ürünler tercih edin.</li></ul>
<p class="note">Büyük ebatlı ve aynı kaplamanın tüm evde devam etmesi mekânı daha geniş gösterir. Bu konuda <a href="/rehber/kucuk-daireyi-ferah-gosterme/">küçük daireyi ferah gösterme</a> yazımıza bakabilirsiniz.</p>'''])],
 related_svc="tadilat-renovasyon"),

dict(slug="kucuk-daireyi-ferah-gosterme", img="s9", cat="İç mimari", mins=7,
 title="Küçük Daireyi Ferah Gösterme: Plan, Işık, Renk ve Depolama Önerileri",
 desc="Küçük ev ve daireleri daha geniş ve ferah göstermek için açık plan, gün ışığı, ayna, gömme dolap, çok fonksiyonlu mobilya, renk ve zemin önerileri.",
 lead="Bir evin ferah hissettirmesi metrekareden çok, o metrekarenin nasıl kullanıldığıyla ilgilidir. Küçük bir dairede doğru kararlarla gözle görülür bir genişlik hissi elde edilebilir.",
 body=[("plan","Planı açın",[
  '''<p>Mutfak, yemek ve oturma alanlarını tek mekânda birleştirmek, gün ışığının evin derinine ulaşmasını sağlar. Bölme gerekiyorsa tam duvar yerine cam bölme, yarım yükseklikte kitaplık ya da sürgülü panel kullanılabilir. Duvar kaldırmadan önce duvarın taşıyıcı olup olmadığı mutlaka kontrol edilmelidir; <a href="/rehber/tadilat-izinleri/">tadilat izinleri</a> yazımızda anlattık.</p>''']),
 ("isik","Işığı çoğaltın",[
  '''<ul><li>Pencere önlerini boş bırakın, ağır perdeler yerine tül ya da stor kullanın.</li><li>Pencerenin karşısına konan büyük bir ayna gün ışığını ve manzarayı ikiye katlar.</li><li>Akşam için tek tavan lambası yerine katmanlı aydınlatma kullanın; köşeleri aydınlatmak odayı büyütür.</li></ul>''']),
 ("depolama","Depolamayı görünmez yapın",[
  F("s1","Açık renkler ve sade yüzeyler küçük alanları daha geniş gösterir") +
  '''<p>Dağınıklık, küçük evin en büyük düşmanıdır. Tavana kadar uzanan gömme dolaplar, kapı üstü ve yatak altı depolama, merdiven altı ya da niş içi çözümler eşyaları gözden kaldırır. Dolap kapaklarını duvar rengiyle aynı yapmak, dolabı duvarın bir parçası gibi gösterir.</p>''']),
 ("mobilya","Mobilyayı akıllı seçin",[
  '''<ul><li>Ayaklı ve ince profilli mobilyalar zemini görünür bırakır, ferahlık hissi verir.</li><li>Açılır yemek masası, yataklı kanepe, duvara monte çalışma masası gibi çok amaçlı parçalar tercih edin.</li><li>Mekâna oranla az sayıda ama doğru ölçüde mobilya kullanın.</li><li>Kapılarda sürgülü ya da cebe giren sistemler, kapı açılma alanını kazandırır.</li></ul>''']),
 ("renk","Renk ve malzeme",[
  '''<p>Açık ve sıcak tonlar, duvar ile tavanın aynı ya da yakın renkte olması ve tüm evde devam eden tek tip zemin kaplaması mekânı bütünleştirir. Koyu renkler tamamen yasak değildir; tek bir duvarda kullanıldığında derinlik bile yaratabilir. Renk kararları için <a href="/rehber/renk-secimi-rehberi/">renk seçimi rehberimize</a> göz atın.</p>
<p class="note">Daireniz için <a href="/projeler/daire-tadilati/">daire tadilatı sayfamıza</a> göz atabilir, iş listenizi <a href="/tadilat-planlayici/">tadilat planlayıcıyla</a> çıkarabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),
dict(slug="renk-secimi-rehberi", img="s4", cat="İç mimari", mins=6,
 title="Evde Renk Seçimi: 60-30-10 Kuralı, Işık Yönü ve Renk Paletleri",
 desc="Ev için duvar rengi nasıl seçilir? 60-30-10 kuralı, kuzey ve güney ışığının renklere etkisi, sıcak ve soğuk tonlar, tavan rengi ve renk denemesi için pratik öneriler.",
 lead="Renk seçimi kişisel bir karardır ama bazı basit kurallar, mekânın dengeli ve bütünlüklü görünmesine yardım eder.",
 body=[("kural","60-30-10 kuralı",[
  '''<p>Bir mekândaki renklerin yaklaşık <b>%60'ı ana renk</b> (duvarlar, büyük yüzeyler), <b>%30'u ikincil renk</b> (mobilya, perde, zemin) ve <b>%10'u vurgu rengi</b> (yastık, obje, sanat eseri) olarak düşünülebilir. Kesin bir formül değil, dengeyi kurmak için bir başlangıç noktasıdır.</p>''']),
 ("isik","Işık yönü rengi değiştirir",[
  '''<ul><li><b>Kuzeye bakan odalar</b> gün boyu daha soğuk ve dolaylı ışık alır; sıcak alt tonlu renkler (bej, kum, sıcak beyaz) odayı dengeler.</li><li><b>Güneye bakan odalar</b> bol ve sıcak ışık alır; serin tonlar da rahatlıkla kullanılabilir.</li><li><b>Doğu ve batı</b> cephelerde ışık gün içinde belirgin değişir; rengi sabah ve akşam ayrı ayrı görmek gerekir.</li></ul>
<p>Yapay ışığın renk sıcaklığı da etkilidir; aynı boya sıcak beyaz ışık altında daha sarı, nötr ışık altında daha net görünür.</p>''']),
 ("deneme","Rengi doğru denemek",[
  '''<ol><li>Küçük kartelalar yerine en az A3 boyutunda deneme yapın.</li><li>Rengi odanın farklı duvarlarında, gün içinde farklı saatlerde gözlemleyin.</li><li>Parlaklık derecesini de seçin: mat yüzeyler kusurları gizler, saten ve yarı mat yüzeyler daha kolay silinir.</li><li>Zemin, mobilya ve kumaş örneklerini rengin yanına koyarak birlikte değerlendirin.</li></ol>''']),
 ("ipucu","Pratik ipuçları",[
  '''<ul><li>Tavanı duvardan bir ton açık boyamak tavanı yüksek gösterir; alçak ve büyük odalarda koyu tavan ise sıcak bir kabuk hissi yaratır.</li><li>Açık planlı evlerde tüm alanlarda ortak bir ana renk kullanıp vurguları alandan alana değiştirmek bütünlük sağlar.</li><li>Doğal malzemelerin (ahşap, taş, keten) rengi de paletin bir parçasıdır.</li></ul>
<p class="note">Hangi stile yakın olduğunuzu bilmiyorsanız <a href="/stil-testi/">stil testimizi</a> çözebilir, <a href="/rehber/ic-mimari-stilleri-rehberi/">iç mimari stilleri</a> yazımızı okuyabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),

dict(slug="tadilat-izinleri", img="c5", cat="Tadilat", mins=7,
 title="Tadilatta İzin Gerekir mi? Duvar Kaldırma, Cephe ve Kat Malikleri",
 desc="Daire tadilatında hangi işler izin gerektirir? Taşıyıcı duvar ve kolon, balkon kapatma, cephe değişikliği, kat maliklerinin onayı, belediye izni ve apartman kuralları hakkında genel rehber.",
 lead="Evinizin içini yenilemek çoğu zaman sizin kararınızdır; ancak bazı işler binanın güvenliğini, ortak alanları ya da cepheyi etkilediği için komşularınızın ve belediyenin onayını gerektirir.",
 body=[("tasiyici","Asla izinsiz yapılmaması gereken: taşıyıcı sisteme müdahale",[
  '''<p>Kolon, kiriş, perde duvar ve döşemeler binanın taşıyıcı sistemidir. Bunların kesilmesi, delinmesi ya da kaldırılması binanın deprem güvenliğini doğrudan etkiler ve bütün komşularınızın hayatını ilgilendirir. Bir duvarı kaldırmadan önce o duvarın taşıyıcı olup olmadığı statik proje ve mühendis incelemesiyle tespit edilmelidir.</p>
<p class="note">Taşıyıcı elemanlara yapılacak her türlü müdahale yalnızca mühendis hesabı, gerekli izinler ve projeyle yapılabilir. Bu, tasarruf edilecek bir konu değildir.</p>''']),
 ("ortak","Ortak alanlar ve kat malikleri",[
  '''<p>Kat Mülkiyeti Kanunu, kat maliklerinin ana yapının mimari durumunu ve güzelliğini bozacak değişiklikler yapmasını kısıtlar. Cephe, çatı, merdiven, bahçe gibi ortak yerlerde yapılacak değişiklikler için kanun, kat maliklerinin yazılı onayını arar (güncel düzenlemede beşte dört oranı aranır). Balkon kapatma, cephede pencere değiştirme ya da dış ünite yerleşimi gibi işler bu kapsamda değerlendirilebilir.</p>
<p>Ayrıca binanızın yönetim planı, çalışma saatleri, moloz taşıma ve ortak alanların kullanımı gibi konularda ek kurallar koyabilir.</p>''']),
 ("belediye","Belediye izni ne zaman gerekir?",[
  '''<p>İmar mevzuatı, taşıyıcı sistemi etkilemeyen, kullanım amacını ve alanı değiştirmeyen iç düzenlemeleri genellikle "basit tamir ve tadil" kapsamında değerlendirir. Buna karşılık taşıyıcı sisteme, cepheye, bağımsız bölümün alanına veya kullanım amacına etki eden değişiklikler tadilat ruhsatı ya da onaylı proje gerektirebilir.</p>
<p>Hangi işin hangi kapsama girdiği belediyeye ve yapının durumuna göre değişebileceği için, sınırda kalan işlerde başlamadan önce belediyenin imar birimine danışmak ya da bir mimardan görüş almak en doğrusudur.</p>''']),
 ("ozet","Genel bir çerçeve",[
  '''<div class="tbl"><table><thead><tr><th>İş</th><th>Genel durum</th></tr></thead><tbody>
<tr><td>Boya, zemin, mutfak ve banyo yenileme</td><td>Genellikle izin gerektirmez; apartman kurallarına uyulur</td></tr>
<tr><td>Taşıyıcı olmayan bölme duvar değişikliği</td><td>Taşıyıcı olmadığı mühendisçe teyit edilmeli</td></tr>
<tr><td>Kolon, kiriş, perde, döşemeye müdahale</td><td>Proje, mühendis hesabı ve izin olmadan yapılmamalı</td></tr>
<tr><td>Balkon kapatma, cephe değişikliği</td><td>Kat malikleri onayı ve imar mevzuatına uygunluk</td></tr>
<tr><td>Islak hacmin yerini değiştirme</td><td>Alttaki daireyi ve tesisatı etkiler; proje ile değerlendirilmeli</td></tr></tbody></table></div>
<p class="note">Bu yazı genel bilgilendirme amaçlıdır, hukuki görüş yerine geçmez. Kendi durumunuz için belediyenize ve gerekirse bir hukukçuya danışın. Hazırlık için <a href="/rehber/tadilat-oncesi-kontrol-listesi/">tadilat öncesi kontrol listemizi</a> kullanabilirsiniz.</p>'''])],
 related_svc="tadilat-renovasyon"),

dict(slug="ofis-tadilati-rehberi", img="o1", cat="Ticari mekân", mins=8,
 title="Ofis Tasarımı ve Tadilatı: Verimli Bir Çalışma Alanı İçin Rehber",
 desc="Ofis tasarımı ve tadilatı nasıl planlanır? Çalışma düzeni, açık ofis ve odak alanları, toplantı odaları, akustik, aydınlatma, kablolama ve iş sürekliliği için aşamalı uygulama.",
 lead="İyi tasarlanmış bir ofis, ekibin nasıl çalıştığını yansıtır. Masa sayısından önce iş yapma biçimini anlamak, hem verimi hem çalışan memnuniyetini artırır.",
 body=[("ihtiyac","Önce ihtiyacı tanımlayın",[
  '''<ul><li>Ekipte kaç kişi var, önümüzdeki yıllarda nasıl büyüyecek?</li><li>Çalışanlar ne kadar süre ofiste, ne kadar sahada ya da uzaktan çalışıyor?</li><li>Odaklanma, birlikte çalışma, telefon ve görüntülü görüşme için ne tür alanlar gerekiyor?</li><li>Misafir ağırlama, sunum ve arşiv ihtiyaçları neler?</li></ul>''']),
 ("duzen","Çalışma düzeni",[
  F("o3","Cam bölmeler açıklığı korurken sesi kontrol eder") +
  '''<p>Tamamen açık ofisler iletişimi kolaylaştırır ama gürültü ve dikkat dağınıklığı yaratabilir. Çoğu ekip için en iyi sonuç, açık çalışma alanlarını <b>sessiz odak odaları</b>, <b>telefon kabinleri</b>, farklı boyutlarda <b>toplantı odaları</b> ve <b>ortak mutfak / sosyal alanlarla</b> birleştiren karma düzenlerden gelir.</p>''']),
 ("konfor","Konforun teknik tarafı",[
  '''<h3>Akustik</h3><p>Sert yüzeylerle dolu ofislerde ses yankılanır. Akustik tavan, duvar panelleri, halı ya da yumuşak zemin ve bölme sistemleri konuşma anlaşılırlığını ve sessizliği dengeler.</p>
<h3>Aydınlatma</h3><p>Masa üstü çalışmalar için, Avrupa standardı EN 12464-1'de yaklaşık 500 lüks düzeyinde aydınlatma önerilir. Gün ışığını engellemeyen yerleşim, ekranlarda parlama yapmayan armatürler ve toplantı odalarında kısılabilir ışık konforu artırır.</p>
<h3>İklimlendirme ve hava kalitesi</h3><p>Kalabalık toplantı odaları hızla ısınır ve havası ağırlaşır; mekanik havalandırma odaların kullanım yoğunluğuna göre planlanmalıdır.</p>
<h3>Kablolama ve teknoloji</h3><p>Masa yerleşimi değiştikçe yeniden kablo çekmemek için yükseltilmiş döşeme, kablo kanalları ya da tavandan inen esnek çözümler planlanabilir. Toplantı odalarında ekran ve görüntülü görüşme altyapısı baştan düşünülmelidir.</p>''']),
 ("uygulama","İşi durdurmadan uygulama",[
  '''<p>Faaliyet devam eden bir ofiste tadilat, aşamalara bölünerek ve gürültülü işler mesai dışına alınarak yapılabilir. Net bir iş programı, geçici çalışma alanları ve taşınma planı süreci herkes için kolaylaştırır.</p>
<p class="note">Kiralık ofislerde bina yönetiminin teknik şartnamesini, yangın ve kaçış kurallarını işe başlamadan inceleyin. Örnek projeler için <a href="/projeler/ofis-tasarimi/">ofis tasarımı sayfamıza</a> bakabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),

dict(slug="magaza-tasarimi-musteri-akisi", img="r4", cat="Ticari mekân", mins=7,
 title="Mağaza Tasarımı: Müşteri Akışı, Vitrin, Teşhir ve Aydınlatma",
 desc="Mağaza ve showroom tasarımında giriş alanı, müşteri dolaşım rotası, vitrin, teşhir üniteleri, kasa konumu, prova kabinleri ve vurgu aydınlatmasıyla satışları destekleyen planlama.",
 lead="İyi bir mağaza, müşteriyi zorlamadan yönlendirir: içeri davet eder, ürünleri keşfettirir ve kasaya rahatça ulaştırır. Bunun büyük kısmı plan ve ışıkla ilgilidir.",
 body=[("giris","Giriş ve vitrin",[
  '''<p>Vitrin, mağazanın sokaktaki reklamıdır; sade, değişebilir ve iyi aydınlatılmış olmalıdır. Kapıdan girer girmez müşterinin birkaç adım boyunca mekâna alıştığı bir <b>geçiş alanı</b> oluşur. Bu alana yoğun teşhir ya da önemli ürünler koymak yerine, mekânın genel havasını gösteren sakin bir düzen kurmak daha etkilidir.</p>''']),
 ("akis","Müşteri akışı",[
  F("r3","Net bir dolaşım rotası müşteriyi mekânın tamamına davet eder") +
  '''<ul><li><b>Dolaşım rotası:</b> Müşterinin mağazanın arka bölümüne kadar ilerlemesini sağlayan açık bir rota tasarlayın; önemli ürün gruplarını bu rota üzerine yerleştirin.</li><li><b>Odak duvarı:</b> Girişten görünen arka ya da yan duvar, mağazanın en dikkat çekici teşhirini taşıyabilir.</li><li><b>Geçiş genişlikleri:</b> Bebek arabası ya da tekerlekli sandalye ile rahat dolaşılabilen koridorlar, müşterinin mağazada kalma süresini artırır.</li><li><b>Dinlenme noktaları:</b> Uzun süre kalınan mağazalarda oturma alanı, refakatçiler için de konfor sağlar.</li></ul>''']),
 ("teshir","Teşhir ve kasa",[
  '''<p>Teşhir üniteleri ürünlere göre esnek olmalı; sezon değiştiğinde yeniden düzenlenebilmelidir. Göz hizası, en çok satması istenen ürünler için en değerli raf seviyesidir. Kasa, akışı kesmeyecek ama mağazanın tamamını görebilecek bir noktada, paketleme ve sıra alanıyla birlikte planlanır. Prova kabinlerinde iyi ışık, ayna ve askı detayları satış kararını doğrudan etkiler.</p>''']),
 ("isik","Aydınlatma",[
  '''<p>Mağazada genel ışık mekânı tanımlar, vurgu ışıkları ise ürünleri öne çıkarır. Ürün üzerindeki ışık, çevreden belirgin şekilde daha parlak olduğunda göz doğal olarak o noktaya yönelir. Yüksek renk sunumlu (CRI 90+) ışık kaynakları, özellikle tekstil, kozmetik ve gıdada ürünün gerçek rengini gösterir.</p>
<p class="note">Mağaza ve showroom projeleri için <a href="/projeler/magaza-showroom/">bu sayfaya</a>, kafe ve restoranlar için <a href="/rehber/kafe-acarken-ic-mimari-rehberi/">kafe rehberimize</a> göz atabilirsiniz.</p>'''])],
 related_svc="ic-mimari"),
    ]
