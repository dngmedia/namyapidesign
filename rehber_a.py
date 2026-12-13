# -*- coding: utf-8 -*-
# Rehber yazıları A: Mimari proje ve Yeni yapı
def articles_a(IMG):
    F = lambda k, cap: '<figure>' + IMG(k, sizes="(max-width:960px) 100vw, 800px") + '<figcaption>' + cap + '</figcaption></figure>'
    return [
dict(slug="imar-durumu-nasil-okunur", img="c2", cat="Mimari proje", mins=8,
 title="İmar Durumu Nasıl Okunur? TAKS, KAKS (Emsal), Hmax ve Çekme Mesafeleri",
 desc="İmar durumu belgesi nasıl okunur? TAKS, KAKS (emsal), Hmax, kat adedi, yapı nizamı ve çekme mesafelerinin anlamı ve örnek hesapla arsanıza ne kadar yapı sığacağı.",
 lead="Bir arsaya ne kadar büyük, kaç katlı ve nereye yerleşen bir yapı yapılabileceğini belirleyen belge imar durumudur. Arsa almadan ya da proje çizdirmeden önce bu belgeyi okumayı bilmek, sizi en pahalı hatalardan korur.",
 body=[("nedir","İmar durumu nedir, nereden alınır?",[
  '''<p>İmar durumu, bir parselin yürürlükteki imar planına göre hangi koşullarla yapılaşabileceğini gösteren resmi bilgidir. Parselin hangi kullanım alanında kaldığını (konut, ticaret, tarım vb.), yapılaşma oranlarını, izin verilen yüksekliği, yapı nizamını ve bahçe mesafelerini içerir.</p>
<p>Belge, parselin bağlı olduğu belediyenin imar ve şehircilik birimlerinden alınır; birçok belediye bu bilgiyi e-Belediye ya da e-Devlet üzerinden de sunar. Belgeyi istediğinizde ada ve parsel numaranızı hazır bulundurun.</p>
<p class="note">İmar durumu, planın değişmesiyle güncellenebilir. Arsa satın almadan hemen önce ve proje çizimine başlarken güncel belgeyi yeniden almak en güvenli yoldur.</p>''']),
 ("kavramlar","Belgedeki temel kavramlar",[
  '''<h3>TAKS (Taban Alanı Kat Sayısı)</h3><p>Yapının zemine oturduğu alanın, parsel alanına oranıdır. TAKS 0,30 ise bina tabanı parselin en fazla %30'unu kaplayabilir.</p>
<h3>KAKS ya da emsal (Kat Alanı Kat Sayısı)</h3><p>Yapılabilecek toplam kat alanının parsel alanına oranıdır. Emsal 0,60 ise tüm katların toplam alanı parsel alanının 0,60 katını geçemez. İmar mevzuatı merdiven, asansör, otopark, sığınak gibi bazı alanları belirli sınırlar içinde emsal dışında sayar; bu nedenle emsal hesabı mutlaka yürürlükteki yönetmeliğe göre mimarınızca yapılmalıdır.</p>
<h3>Hmax ve kat adedi</h3><p>Hmax, yapının izin verilen en yüksek yüksekliğidir. Bazı planlarda yükseklik metre olarak, bazılarında kat adedi olarak verilir. Yükseklik genellikle tabii ya da tesviye edilmiş zemin ile bina kotu üzerinden ölçülür; eğimli arsalarda bu ölçümün nasıl yapılacağı ayrıca önem kazanır.</p>
<h3>Yapı nizamı</h3><p><b>Ayrık nizam (A)</b>: Bina dört yandan bahçe mesafesi bırakılarak yapılır. <b>Bitişik nizam (B)</b>: Bina yan parsellerdeki yapılara bitişik olur. <b>Blok nizam (BL)</b>: Birden fazla parselde birlikte projelendirilen bloklar söz konusudur.</p>
<h3>Çekme mesafeleri</h3><p>Binanın ön, yan ve arka parsel sınırlarından ne kadar geride durması gerektiğini gösterir. Plan notlarında özel bir değer yoksa yönetmelikteki genel değerler uygulanır; ancak birçok planda bu mesafeler ayrıca belirlenir. Kendi parselinizin değerini belgeden okuyun.</p>''']),
 ("ornek","Örnek hesap: arsanıza ne sığar?",[
  '''<p>500 m² bir arsa ve imar durumunda <b>TAKS 0,30, KAKS 0,60, Hmax 6,50 m, ayrık nizam</b> yazdığını varsayalım.</p>
<div class="tbl"><table><thead><tr><th>Değer</th><th>Hesap</th><th>Sonuç</th></tr></thead><tbody>
<tr><td>En büyük taban alanı</td><td>500 × 0,30</td><td>150 m²</td></tr>
<tr><td>En büyük toplam inşaat alanı</td><td>500 × 0,60</td><td>300 m²</td></tr>
<tr><td>Bu alanla kat sayısı</td><td>300 ÷ 150</td><td>2 kat</td></tr>
<tr><td>Yükseklik sınırı</td><td>Hmax 6,50 m</td><td>2 kata uygun</td></tr></tbody></table></div>
<p>Bu örnekte 150 m² tabanlı iki katlı, toplam 300 m² bir ev yapılabilir. Ancak gerçek hayatta çekme mesafeleri tabanı daha da küçültebilir: dar ya da düzensiz bir parselde bahçe mesafeleri düşüldükten sonra kalan yapılaşma alanı 150 m²'nin altında kalabilir. Ayrıca emsal dışı alanlar, bodrum kat ve çatı katıyla ilgili kurallar toplam kullanılabilir alanı değiştirir.</p>''']),
 ("dikkat","Dikkat edilmesi gereken diğer notlar",[
  '''<ul><li><b>Plan notları:</b> Belgenin altındaki notlar çoğu zaman en kritik bilgiyi taşır: çatı eğimi, bodrum kullanımı, otopark şartı, cephe ya da malzeme sınırlamaları gibi.</li>
<li><b>Yol ve terk durumu:</b> Parselin bir kısmı yola ya da yeşil alana ayrılmışsa (terk), yapılaşma hesabı kalan alan üzerinden yapılabilir.</li>
<li><b>Kot ve eğim:</b> Eğimli arsalarda bina kotunun nereden alınacağı, bodrum katın emsale dahil olup olmayacağını ve binanın yüksekliğini etkiler.</li>
<li><b>Koruma ve özel alanlar:</b> Sit alanı, kıyı, orman veya özel proje alanlarında ek onaylar gerekebilir.</li></ul>
<p class="note">Arsa almayı düşünüyorsanız imar durumunu bize gönderin, ne kadar ve nasıl bir yapı yapılabileceğini birlikte değerlendirelim. Sonrası için <a href="/rehber/ruhsat-ve-iskan-sureci/">ruhsat ve iskân rehberimize</a> ve <a href="/yapi-maliyeti-hesaplama/">maliyet hesaplayıcımıza</a> göz atabilirsiniz.</p>'''])],
 related_svc="mimari-tasarim"),

dict(slug="zemin-etudu-rehberi", img="c4", cat="Mimari proje", mins=7,
 title="Zemin Etüdü Nedir? Neden Yapılır, Raporda Neler Yazar?",
 desc="Zemin etüdü nedir, nasıl yapılır? Sondaj, laboratuvar deneyleri, zemin sınıfı, yeraltı suyu, sıvılaşma ve temel türlerinin (tekil, sürekli, radye, kazıklı) sade anlatımı.",
 lead="Bir binanın güvenliği, görmediğimiz yerde, yani zeminde başlar. Zemin etüdü, yapınızın üzerine oturacağı toprağın nasıl davrandığını ölçer ve temel tasarımının dayanağını oluşturur.",
 body=[("neden","Zemin etüdü neden gerekli?",[
  '''<p>Aynı mahallede bile iki parselin zemini birbirinden çok farklı olabilir. Zemin etüdü; toprağın taşıma gücünü, katmanlarını, yeraltı suyu seviyesini ve deprem sırasında nasıl davranacağını ortaya koyar. Statik proje bu verilere göre hazırlanır. Yapı ruhsatı başvurusunda da zemin ve temel etüt raporu istenen belgeler arasındadır.</p>''']),
 ("nasil","Etüt nasıl yapılır?",[
  '''<ol><li><b>Saha çalışması:</b> Parselde sondaj kuyuları açılır, farklı derinliklerden numune alınır. Sondaj sırasında standart penetrasyon deneyi (SPT) gibi arazi deneyleri yapılır.</li>
<li><b>Jeofizik ölçümler:</b> Zeminin deprem dalgalarını nasıl ilettiği sismik yöntemlerle ölçülür.</li>
<li><b>Laboratuvar deneyleri:</b> Numunelerin dane dağılımı, su içeriği, kıvam ve dayanım özellikleri incelenir.</li>
<li><b>Rapor:</b> Bütün veriler değerlendirilerek zemin sınıfı, taşıma gücü, oturma tahmini ve temel önerisi raporlanır.</li></ol>
<p>Sondaj sayısı ve derinliği, parselin büyüklüğüne, yapının yüküne ve yerel koşullara göre belirlenir.</p>''']),
 ("rapor","Raporda nelere bakmalı?",[
  '''<h3>Zemin sınıfı</h3><p>Türkiye Bina Deprem Yönetmeliği (TBDY 2018), zeminleri sağlam kaya olan ZA'dan sahaya özel inceleme gerektiren ZF'ye kadar sınıflandırır. Zemin sınıfı, deprem hesabında kullanılan yükleri doğrudan etkiler.</p>
<h3>Yeraltı suyu</h3><p>Su seviyesi yüksekse bodrum katta su yalıtımı, drenaj ve kazı sırasında su kontrolü bütçeye eklenmelidir.</p>
<h3>Sıvılaşma ve oturma</h3><p>Suya doygun gevşek kumlu zeminler depremde taşıma gücünü kaybedebilir. Raporda böyle bir risk varsa zemin iyileştirme ya da derin temel önerilebilir.</p>''']),
 ("temel","Temel türleri",[
  '''<div class="tbl"><table><thead><tr><th>Temel türü</th><th>Nedir?</th><th>Ne zaman tercih edilir?</th></tr></thead><tbody>
<tr><td>Tekil temel</td><td>Her kolonun altında ayrı bir temel pabucu</td><td>Sağlam zemin, hafif yapılar</td></tr>
<tr><td>Sürekli (mütemadi) temel</td><td>Kolonları bir hat boyunca birleştiren kiriş şeklinde temel</td><td>Orta sağlamlıkta zeminler, konutlar</td></tr>
<tr><td>Radye temel</td><td>Binanın altını tümüyle kaplayan betonarme plak</td><td>Zayıf zemin, farklı oturma riski, bodrumlu yapılar</td></tr>
<tr><td>Kazıklı temel</td><td>Yükü derindeki sağlam katmana ileten kazıklar</td><td>Üst katmanların çok zayıf olduğu sahalar</td></tr></tbody></table></div>
<p class="note">Temel, sonradan değiştirilemeyen tek parçadır. Zemin etüdünden tasarruf etmek, ileride çok daha büyük maliyetler doğurabilir. Sürecin bütününü <a href="/rehber/proje-turleri-rehberi/">proje türleri rehberimizde</a> anlattık.</p>'''])],
 related_svc="insaat-anahtar-teslim"),

dict(slug="proje-turleri-rehberi", img="c6", cat="Mimari proje", mins=7,
 title="Bir Bina İçin Hangi Projeler Gerekir? Mimari, Statik, Mekanik ve Elektrik",
 desc="Ev ya da bina yaptırırken hangi projeler hazırlanır? Mimari, statik (betonarme), mekanik tesisat, elektrik, zemin etüdü, harita ve enerji projelerinin ne işe yaradığını öğrenin.",
 lead="Bir bina tek bir çizimle yapılmaz. Farklı disiplinlerden mühendis ve mimarların hazırladığı projeler, birbiriyle uyumlu olduğunda sorunsuz bir yapı ortaya çıkar.",
 body=[("mimari","Mimari proje",[
  '''<p>Binanın biçimini, yerleşimini, mekânlarını, ölçülerini ve malzemelerini tanımlar. Vaziyet planı, kat planları, kesitler, görünüşler ve çatı planından oluşur. Diğer bütün projeler mimari projeye göre hazırlanır; bu yüzden mimari projede yapılan bir değişiklik tüm ekibi etkiler.</p>
<p>Süreç genellikle <b>konsept</b>, <b>avan proje</b> (ön proje) ve <b>uygulama projesi</b> olarak ilerler; ardından gerekli <b>detay projeleri</b> hazırlanır. Aşamaları <a href="/rehber/mimari-proje-asamalari/">mimari proje aşamaları</a> yazımızda anlattık.</p>''']),
 ("statik","Statik (betonarme) proje",[
  '''<p>Binanın taşıyıcı sistemini hesaplar ve çizer: temel, kolon, kiriş, perde ve döşemeler, donatıların çapı ve yerleşimi. Zemin etüdü verileri ve deprem yönetmeliği bu projenin temel girdileridir. Şantiyede donatı ve kalıp, bu projeye göre yapılır ve denetlenir.</p>''']),
 ("mekanik","Mekanik tesisat projesi",[
  '''<p>Temiz ve pis su, yağmur suyu, ısıtma, soğutma, havalandırma ve gerektiğinde yangın tesisatını kapsar. Kazan ya da ısı pompası yeri, şaft ve tesisat geçişleri bu projede çözülür. Doğalgaz tesisatı için ayrıca gaz dağıtım şirketine onaylatılan bir proje hazırlanır.</p>''']),
 ("elektrik","Elektrik projesi",[
  '''<p>Aydınlatma ve priz devreleri, pano, topraklama ve paratoner gibi <b>kuvvetli akım</b> sistemleriyle; internet, televizyon, diafon, kamera ve alarm gibi <b>zayıf akım</b> sistemlerini kapsar. Akıllı ev altyapısı düşünüyorsanız bu proje aşamasında planlanması gerekir.</p>''']),
 ("diger","Diğer belge ve projeler",[
  '''<ul><li><b>Zemin ve temel etüt raporu:</b> Statik projenin dayanağıdır. <a href="/rehber/zemin-etudu-rehberi/">Ayrıntılar</a>.</li>
<li><b>Harita ve aplikasyon:</b> Parsel sınırlarının arazide işaretlenmesi ve binanın doğru yere oturtulması için gereklidir.</li>
<li><b>Isı yalıtım hesabı ve enerji performansı:</b> Binanın ısı kayıplarının sınırlar içinde kaldığını gösterir. <a href="/rehber/isi-yalitimi-ve-enerji-verimliligi/">Ayrıntılar</a>.</li>
<li><b>Peyzaj, yangın ve asansör projeleri:</b> Yapının türüne ve büyüklüğüne göre istenebilir.</li></ul>''']),
 ("koordinasyon","Neden koordinasyon önemli?",[
  '''<p>Şantiyedeki sorunların önemli bir kısmı, projelerin birbiriyle çakışmasından doğar: kirişin içinden geçmesi gereken bir havalandırma kanalı, kolonun ortasına denk gelen bir kapı ya da tavana sığmayan bir tesisat. Bu çakışmaları çizim masasında yakalamak, sahada çözmekten her zaman daha ucuzdur.</p>
<p class="note">Tüm projeleri tek ekip olarak koordine ediyoruz. Sürecin resmi kısmı için <a href="/rehber/ruhsat-ve-iskan-sureci/">ruhsat ve iskân rehberimize</a> bakabilirsiniz.</p>'''])],
 related_svc="mimari-tasarim"),

dict(slug="ruhsat-ve-iskan-sureci", img="c5", cat="Mimari proje", mins=7,
 title="Yapı Ruhsatı ve İskân Süreci: Adım Adım Ne Olur?",
 desc="Yapı ruhsatı nasıl alınır, iskân (yapı kullanma izin belgesi) için ne gerekir? Başvuru dosyası, yapı denetim, şantiye süreci ve iskân aşamalarının genel anlatımı.",
 lead="Ruhsat ve iskân, kâğıt üzerinde bir formalite gibi görünse de yapınızın yasal varlığının temelidir. Süreci bilmek, nerede beklediğinizi ve neden beklediğinizi anlamanızı sağlar.",
 body=[("ruhsat","Yapı ruhsatı nedir?",[
  '''<p>Yapı ruhsatı, projelerin imar mevzuatına uygun olduğunu onaylayan ve inşaata başlama izni veren belgedir. Belediye sınırları içinde belediyeden alınır. Ruhsatsız başlanan yapılar mühürlenebilir, para cezasıyla karşılaşabilir ve ileride iskân alamaz.</p>''']),
 ("dosya","Başvuru dosyasında genelde neler olur?",[
  '''<ul><li>Tapu kaydı ve güncel imar durumu</li><li>Aplikasyon krokisi ve harita belgeleri</li><li>Zemin ve temel etüt raporu</li><li>Mimari, statik, mekanik ve elektrik projeleri ile enerji performansına ilişkin hesaplar</li><li>Yapı denetim kuruluşu ile yapılan sözleşme</li><li>Yapı müteahhidi ve şantiye şefine ilişkin belgeler</li><li>Harç ve ücretlerin ödendiğini gösteren belgeler</li></ul>
<p class="note">İstenen belgeler belediyeye, yapının türüne ve mevzuattaki güncellemelere göre değişebilir. Başvurudan önce ilgili belediyenin güncel listesini kontrol etmek gerekir.</p>''']),
 ("denetim","Yapı denetimi ve şantiye",[
  '''<p>Yapı denetim kuruluşu, inşaatın onaylı projelere ve standartlara uygun yapıldığını denetler. Temel, kalıp ve donatı aşamaları gibi kritik noktalarda kontroller yapılır; beton numuneleri alınıp test edilir. Şantiye şefi ise sahadaki uygulamanın teknik sorumlusudur.</p>
<p>İnşaat sırasında projede değişiklik gerekirse, bunun onaylı projeye işlenmesi (tadilat projesi) gerekebilir. Onaysız değişiklikler iskân aşamasında sorun çıkarır.</p>''']),
 ("iskan","İskân (yapı kullanma izin belgesi)",[
  '''<p>Yapı bittiğinde, binanın projeye uygun tamamlandığını gösteren yapı kullanma izin belgesi, yani iskân alınır. Su, elektrik ve doğalgaz aboneliklerinin kalıcı hale gelmesi, kat mülkiyetine geçiş ve tapu işlemleri büyük ölçüde iskâna bağlıdır.</p>
<p>İskân aşamasında genellikle yapı denetimin iş bitirme raporu, enerji kimlik belgesi, ilgili kurumlardan alınan uygunluk yazıları ve sigorta primleriyle ilgili ilişiksizlik belgesi istenir.</p>''']),
 ("ipucu","Süreci hızlandıran alışkanlıklar",[
  '''<ul><li>Projeleri başvurudan önce disiplinler arası kontrol ettirin; düzeltme talepleri en büyük gecikme nedenidir.</li><li>Şantiyede projeden sapmayın; zorunlu değişiklikleri zamanında onaylatın.</li><li>Fotoğraf ve tutanaklarla her aşamayı belgeleyin.</li></ul>
<p>Ruhsat öncesi ilk adım için <a href="/rehber/imar-durumu-nasil-okunur/">imar durumu rehberimizi</a> okuyabilirsiniz.</p>'''])],
 related_svc="mimari-tasarim"),
dict(slug="mimari-cizim-nasil-okunur", img="e8", cat="Mimari proje", mins=8,
 title="Mimari Çizim Nasıl Okunur? Plan, Kesit, Görünüş, Ölçek ve Semboller",
 desc="Mimari proje çizimleri nasıl okunur? Ölçek, kat planı, kesit, görünüş, vaziyet planı, kot, aks, ölçü çizgileri ve kapı, pencere, merdiven sembollerinin anlamı.",
 lead="Mimarınızın gönderdiği paftalar ilk bakışta karmaşık görünebilir. Birkaç temel kuralı öğrendiğinizde evinizin planını okuyabilir, doğru soruları sorabilirsiniz.",
 body=[("olcek","Ölçek: çizim gerçeğin kaçta kaçı?",[
  '''<p>1/100 ölçekli bir çizimde 1 cm, gerçekte 100 cm yani 1 metredir. 1/50 ölçekte aynı 1 cm 50 cm'yi gösterir. Ölçek büyüdükçe (1/50, 1/20, 1/5) çizim daha ayrıntılı hale gelir.</p>
<div class="tbl"><table><thead><tr><th>Ölçek</th><th>Tipik kullanım</th></tr></thead><tbody>
<tr><td>1/500 – 1/200</td><td>Vaziyet planı, parsel içindeki yerleşim</td></tr>
<tr><td>1/200 – 1/100</td><td>Avan proje, genel planlar</td></tr>
<tr><td>1/50</td><td>Uygulama projesi</td></tr>
<tr><td>1/20 – 1/1</td><td>Sistem ve imalat detayları</td></tr></tbody></table></div>''']),
 ("plan","Kat planı",[
  '''<p>Plan, binanın yaklaşık pencere hizasından yatay olarak kesilip yukarıdan bakıldığında görülen halidir. Kesilen duvarlar kalın, kesilmeyen ve aşağıda kalan öğeler ince çizgilerle gösterilir.</p>
<figure><svg viewBox="0 0 400 260" role="img" aria-label="Örnek basit kat planı: duvarlar, kapı yayı, pencere, ölçü çizgisi, kesit hattı ve kuzey oku" font-family="sans-serif" font-size="11" fill="none" stroke="#E2D9CB">
<rect x="40" y="40" width="260" height="170" stroke-width="6"/><line x1="170" y1="40" x2="170" y2="130" stroke-width="4"/>
<rect x="85" y="34" width="50" height="12" fill="#191A18" stroke-width="1.5"/><line x1="85" y1="40" x2="135" y2="40" stroke-width="1"/>
<rect x="40" y="150" width="12" height="40" fill="#191A18" stroke="none"/><path d="M46 150 L86 150 M46 150 A40 40 0 0 1 86 190" stroke-width="1.2"/>
<line x1="40" y1="232" x2="300" y2="232" stroke-width="1"/><line x1="40" y1="226" x2="40" y2="238"/><line x1="300" y1="226" x2="300" y2="238"/>
<text x="150" y="250" fill="#E2D9CB" stroke="none">650</text>
<path d="M20 120 H330" stroke-dasharray="8 4 2 4" stroke="#CFAE7C"/><text x="8" y="116" fill="#CFAE7C" stroke="none">A</text><text x="334" y="116" fill="#CFAE7C" stroke="none">A</text>
<text x="80" y="100" fill="#E2D9CB" stroke="none">Salon</text><text x="205" y="100" fill="#E2D9CB" stroke="none">Yatak odası</text>
<path d="M360 70 L370 40 L380 70 L370 62 Z" fill="#CFAE7C" stroke="none"/><text x="365" y="88" fill="#CFAE7C" stroke="none">K</text>
<text x="95" y="28" fill="#E2D9CB" stroke="none">pencere</text><text x="92" y="172" fill="#E2D9CB" stroke="none">kapı</text></svg>
<figcaption>Basit bir plan örneği: kalın çizgiler duvar, yay kapının açılma yönü, ince çift çizgi pencere, kesikli hat A-A kesitinin geçtiği yer, ok kuzey yönü</figcaption></figure>
<h3>Plandaki temel semboller</h3><ul><li><b>Kapı:</b> Kanat ve çeyrek daire yayıyla çizilir; yay kapının hangi yöne açıldığını gösterir.</li><li><b>Pencere:</b> Duvar içinde ince paralel çizgilerle gösterilir; yanında genişlik ve parapet yüksekliği yazabilir.</li><li><b>Merdiven:</b> Basamak çizgileri ve bir okla çizilir; ok genellikle çıkış yönünü gösterir.</li><li><b>Kesit hattı:</b> A-A, B-B gibi harflerle işaretlenen kesikli çizgi, kesit çiziminin nereden alındığını gösterir.</li><li><b>Kuzey oku:</b> Odaların güneş alıp almadığını anlamak için önce kuzeyi bulun.</li></ul>''']),
 ("olcu","Ölçüler, kot ve akslar",[
  '''<p>Ölçüler genellikle santimetre cinsinden yazılır; 650 yazan bir ölçü 6,50 metre demektir. Dışta toplam ölçüler, içe doğru ara ölçüler sıralanır.</p>
<p><b>Kot</b>, bir yüzeyin referans noktasına göre yüksekliğidir. Projede genellikle giriş katının bitmiş döşemesi <b>±0.00</b> kabul edilir; +3.00 bu noktanın 3 metre üstünü, −2.80 ise altını gösterir. Bir odaya basamak inip inmediğini kotlardan anlarsınız.</p>
<p><b>Akslar</b>, taşıyıcı elemanların yerleştiği hayali çizgilerdir. Bir yönde rakamlarla (1, 2, 3), diğer yönde harflerle (A, B, C) adlandırılır. "B-3 kolonu" dendiğinde iki aksın kesişimindeki kolon kastedilir.</p>''']),
 ("kesit","Kesit ve görünüş",[
  '''<p><b>Kesit</b>, binanın dikey olarak kesilip yandan bakıldığı çizimdir. Kat yükseklikleri, döşeme kalınlıkları, merdivenler, çatı ve temel kesitte okunur. <b>Görünüş</b> ise binaya dışarıdan bakıldığında görülen cephedir; pencerelerin düzeni, malzemeler ve çatı formu buradan anlaşılır.</p>
<p><b>Vaziyet planı</b> binanın parsel içindeki konumunu, bahçe mesafelerini, girişleri ve çevre düzenini gösterir.</p>''']),
 ("soru","Planınıza bakarken sorabileceğiniz sorular",[
  '''<ul><li>Mobilyalar çizildiğinde odalarda rahat dolaşım alanı kalıyor mu?</li><li>Yatak odaları ve salon hangi yöne bakıyor, ne zaman güneş alıyor?</li><li>Kapılar birbirine ya da dolaplara çarpıyor mu?</li><li>Islak hacimler (mutfak, banyo) üst üste mi, tesisat kolay çözülüyor mu?</li><li>Depolama için yeterli yer var mı?</li></ul>
<p class="note">Çizimlerde karşılaştığınız terimler için <a href="/rehber/sozluk/">mimarlık sözlüğümüze</a> bakabilirsiniz.</p>'''])],
 related_svc="mimari-tasarim"),

dict(slug="villa-yaptirma-sureci", img="e10", cat="Yeni yapı", mins=9,
 title="Villa Yaptırma Süreci: Arsadan Anahtar Teslime 10 Adım",
 desc="Villa veya müstakil ev yaptırmak isteyenler için arsa analizi, ihtiyaç programı, tasarım, ruhsat, kaba inşaat, ince işler, peyzaj ve teslim aşamalarını kapsayan detaylı rehber.",
 lead="Villa yaptırmak, yıllarca içinde yaşayacağınız bir yaşam alanını sıfırdan kurmak demektir. Doğru sırayla ilerlemek; bütçeyi, takvimi ve sonucun kalitesini belirler.",
 body=[("hazirlik","Hazırlık",[
  '''<h3>1. Arsayı tanıyın</h3><p>İmar durumu, zemin özellikleri, eğim, yön, manzara, komşu yapılar ve altyapı bağlantıları tasarımın sınırlarını çizer. Arsa almadan önce bu analizi yaptırmak, yanlış bir yatırımı önleyebilir. <a href="/rehber/imar-durumu-nasil-okunur/">İmar durumu nasıl okunur?</a></p>
<h3>2. İhtiyaç programını yazın</h3><p>Kaç yatak odası, kaç banyo, misafir odası, çalışma odası, kiler, teknik hacim, garaj ya da havuz gerekiyor? Ev içinde günün nasıl geçtiğini anlatmak, metrekare listesinden daha değerlidir.</p>
<h3>3. Bütçe ve takvim çerçevesi belirleyin</h3><p>İnşaat maliyetinin yanında proje, harç, yapı denetim, altyapı bağlantıları, peyzaj ve mobilya kalemlerini de hesaba katın. İlk fikir için <a href="/yapi-maliyeti-hesaplama/">maliyet hesaplayıcımızı</a> kullanabilirsiniz.</p>''']),
 ("tasarim","Tasarım",[
  F("e6","Geniş camlar ve bahçeyle kurulan bağ, villa tasarımının merkezindedir") +
  '''<h3>4. Konsept ve avan proje</h3><p>Yapının arsaya nasıl oturacağı, kütle, odaların yönü ve bahçeyle ilişki bu aşamada belirlenir. 3D görsellerle evinizi inşaattan önce görürsünüz.</p>
<h3>5. Uygulama ve mühendislik projeleri</h3><p>Mimari, statik, mekanik ve elektrik projeleri birbirine uyumlu şekilde hazırlanır. Isıtma sistemi, yalıtım, doğramalar ve akıllı ev altyapısı gibi kararlar burada netleşir. <a href="/rehber/proje-turleri-rehberi/">Hangi projeler gerekir?</a></p>
<h3>6. Ruhsat</h3><p>Projeler belediyeye sunulur, yapı denetim kuruluşuyla sözleşme yapılır ve ruhsat alınır. <a href="/rehber/ruhsat-ve-iskan-sureci/">Ruhsat ve iskân süreci</a>.</p>''']),
 ("insaat","İnşaat",[
  '''<h3>7. Kaba inşaat</h3><p>Hafriyat, temel, taşıyıcı sistem, duvarlar ve çatı yapılır. Bu aşamada su yalıtımı ve drenaj gibi sonradan ulaşılamayacak işlerin doğru yapılması kritik önemdedir.</p>
<h3>8. Tesisat ve kabuk</h3><p>Elektrik ve mekanik tesisat döşenir, doğramalar takılır, ısı yalıtımı ve cephe kaplaması uygulanır. Bina "kapanır" ve iç işlere hazır hale gelir.</p>
<h3>9. İnce işler</h3><p>Sıva, şap, zemin ve duvar kaplamaları, mutfak, banyo, kapılar, boya ve aydınlatma yapılır. Malzeme seçimlerini bu aşamadan önce tamamlamak, şantiyenin beklemesini önler.</p>''']),
 ("teslim","Teslim",[
  '''<h3>10. Peyzaj, kontrol ve teslim</h3><p>Bahçe düzenlemesi, son temizlik, sistemlerin test edilmesi ve eksik listesinin kapatılması ile süreç tamamlanır; iskân alınır ve anahtar teslim edilir.</p>
<div class="tbl"><table><thead><tr><th>Aşama</th><th>Sizin kararınızı en çok gerektiren konular</th></tr></thead><tbody>
<tr><td>Tasarım</td><td>Oda düzeni, yönler, büyük camlar, ısıtma sistemi</td></tr>
<tr><td>Kaba inşaat</td><td>Değişiklik isteklerinin son durağı</td></tr>
<tr><td>İnce işler</td><td>Seramik, parke, mutfak, armatür, renkler</td></tr></tbody></table></div>
<p class="note">Kaba inşaat ilerledikçe yapılan değişiklikler pahalılaşır. Plan ve tesisatla ilgili kararları olabildiğince tasarım aşamasında vermek, bütçeyi korumanın en etkili yoludur.</p>
<p>Daha önce sorulacak sorular için <a href="/rehber/ev-yaptirmadan-once-sorulacak-sorular/">ev yaptırmadan önce rehberimize</a>, örnek projeler için <a href="/projeler/anahtar-teslim-villa/">anahtar teslim villa sayfamıza</a> bakabilirsiniz.</p>'''])],
 related_svc="insaat-anahtar-teslim"),

dict(slug="tasiyici-sistem-secimi", img="c7", cat="Yeni yapı", mins=7,
 title="Betonarme mi, Çelik mi, Ahşap mı? Taşıyıcı Sistem Seçimi",
 desc="Ev ve bina yapımında betonarme, çelik, ahşap ve yığma taşıyıcı sistemlerin avantajları, dezavantajları, deprem davranışı, hız ve bakım açısından karşılaştırması.",
 lead="Taşıyıcı sistem binanın iskeletidir: depremde nasıl davranacağını, ne kadar sürede yapılacağını ve iç mekânın ne kadar esnek olacağını belirler.",
 body=[("secenekler","Başlıca sistemler",[
  '''<h3>Betonarme</h3><p>Türkiye'de en yaygın sistemdir. Beton basınca, içindeki çelik donatı çekmeye çalışır. Usta ve malzeme bulmak kolaydır; yangına karşı doğal olarak dayanıklıdır. Kalitesi ise büyük ölçüde şantiyedeki işçiliğe, beton sınıfına ve donatının doğru yerleştirilmesine bağlıdır.</p>
<h3>Çelik</h3><p>Fabrikada üretilen elemanlar sahada birleştirildiği için hızlıdır, hafiftir ve geniş açıklıklar geçmeye uygundur. Korozyon ve yangına karşı koruma (boya, kaplama) ve bağlantı detaylarının doğru yapılması önemlidir.</p>
<h3>Ahşap</h3><p>Hafif, sıcak ve sürdürülebilir bir seçenektir. Çapraz lamine ahşap (CLT) gibi mühendislik ürünleri, daha büyük yapılara da imkân tanır. Nem, böcek ve yangına karşı detaylandırma ve düzenli bakım gerektirir.</p>
<h3>Yığma</h3><p>Taşıyıcı duvarlarla yapılan sistemdir. Deprem yönetmeliği yığma yapılarda kat sayısı ve duvar düzeni gibi konularda sıkı sınırlar koyar; günümüzde daha çok küçük ve az katlı yapılarda karşımıza çıkar.</p>''']),
 ("karsilastirma","Karşılaştırma",[
  '''<div class="tbl"><table><thead><tr><th></th><th>Betonarme</th><th>Çelik</th><th>Ahşap</th></tr></thead><tbody>
<tr><td>Yapım hızı</td><td>Orta</td><td>Hızlı</td><td>Hızlı</td></tr>
<tr><td>Ağırlık</td><td>Ağır</td><td>Hafif</td><td>Çok hafif</td></tr>
<tr><td>Geniş açıklık</td><td>Orta</td><td>Çok iyi</td><td>Orta</td></tr>
<tr><td>Yangın</td><td>Doğal dayanım</td><td>Koruma gerekir</td><td>Detaylandırma gerekir</td></tr>
<tr><td>Bakım</td><td>Az</td><td>Korozyon kontrolü</td><td>Nem ve böcek kontrolü</td></tr>
<tr><td>Usta bulunabilirliği</td><td>Çok kolay</td><td>Orta</td><td>Sınırlı</td></tr></tbody></table></div>
<p>Bu tablo genel eğilimleri gösterir; projenize uygun sistemi arsa, zemin, mimari tasarım ve bütçe birlikte belirler.</p>''']),
 ("deprem","Deprem açısından ne önemli?",[
  '''<p>Depreme dayanıklılık tek başına malzemeden değil; doğru zemin etüdünden, yönetmeliğe uygun hesaptan, düzenli bir taşıyıcı sistemden ve şantiyede projeye sadık kalınmasından gelir. Kısa kolon, yumuşak kat ve düzensiz kütleler gibi riskli durumlar mimari tasarım aşamasında önlenebilir.</p>
<p class="note">Hangi sistem seçilirse seçilsin, taşıyıcı elemanlar yalnızca statik proje ve mühendis kontrolüyle değiştirilebilir. Tadilatta bu konuyu <a href="/rehber/tadilat-izinleri/">tadilat izinleri rehberimizde</a> anlattık.</p>'''])],
 related_svc="insaat-anahtar-teslim"),

dict(slug="isi-yalitimi-ve-enerji-verimliligi", img="e3", cat="Yeni yapı", mins=8,
 title="Isı Yalıtımı ve Enerji Verimliliği: Mantolama, Pencere ve Isı Köprüleri",
 desc="Evde ısı yalıtımı nasıl yapılır? Mantolama malzemeleri (EPS, XPS, taşyünü), çatı ve zemin yalıtımı, ısı köprüleri, yalıtımlı pencere ve Enerji Kimlik Belgesi hakkında rehber.",
 lead="İyi yalıtılmış bir ev kışın daha sıcak, yazın daha serin olur; enerji faturası düşer ve duvarlarda yoğuşma ile küf riski azalır. Yalıtım, sonradan eklenmesi zor ve pahalı olduğu için en baştan doğru planlanmalıdır.",
 body=[("kabuk","Isı nereden kaçar?",[
  '''<p>Bir binada ısı; dış duvarlardan, çatıdan, zeminden, pencerelerden ve hava sızıntılarından kaybedilir. Yalıtımın amacı bu "kabuğu" kesintisiz bir battaniye gibi sarmaktır. Bir noktadaki boşluk, tüm sistemin verimini düşürür.</p>''']),
 ("duvar","Dış duvar yalıtımı (mantolama)",[
  '''<p>Mantolama, yalıtım levhalarının dış cepheye yapıştırılıp dübellenmesi, üzerine fileli sıva ve son kat kaplama yapılmasıdır. Yalıtım dışarıda olduğu için kolon ve kirişleri de kesintisiz örter.</p>
<div class="tbl"><table><thead><tr><th>Malzeme</th><th>Öne çıkan özelliği</th><th>Dikkat edilecek nokta</th></tr></thead><tbody>
<tr><td>EPS (beyaz/grafitli köpük)</td><td>Ekonomik, yaygın</td><td>Yangın bariyeri detayları ve doğru yoğunluk</td></tr>
<tr><td>XPS</td><td>Neme dayanıklı, sert</td><td>Genellikle zemin, temel ve subasman bölgesi için</td></tr>
<tr><td>Taşyünü</td><td>Yanmaz, ses yalıtımına da katkı</td><td>Neme karşı korunmalı, uygulama hassasiyeti</td></tr></tbody></table></div>
<p>Yalıtım kalınlığı, binanın bulunduğu iklim bölgesine ve projede yapılan hesaplara göre belirlenir. Türkiye'de bu hesaplar TS 825 standardına dayanır.</p>''']),
 ("kopru","Isı köprüleri",[
  '''<p>Isı köprüsü, kabuktaki yalıtımın kesildiği ve ısının daha hızlı kaçtığı noktadır: balkon döşemeleri, kolon-kiriş birleşimleri, pencere lentoları ve denizlikler, yalıtımsız bırakılan subasman gibi. Bu noktalarda iç yüzey soğur, nemli havayla birleşince yoğuşma ve küf oluşabilir. İyi bir detaylandırma, bu noktaları tek tek çözer.</p>''']),
 ("pencere","Pencereler",[
  '''<p>Pencere, duvara göre çok daha fazla ısı kaybeden bir yüzeydir. Isı kontrol kaplamalı (Low-E) camlar, aradaki boşluğun gazla doldurulduğu çift ya da üçlü camlar ve yalıtımlı profiller kaybı belirgin ölçüde azaltır. Pencerenin duvara montajındaki boşlukların yalıtılması da en az cam kadar önemlidir.</p>
<p>Güney cephede kontrollü büyük camlar kışın güneşten kazanç sağlarken, batı cephede yaz güneşine karşı saçak ya da dış gölgeleme düşünülmelidir.</p>''']),
 ("cati","Çatı ve zemin",[
  '''<p>Sıcak hava yükseldiği için en büyük kayıplardan biri çatıdan olur. Kullanılmayan çatı arasında son kat döşemesinin üstü, kullanılan çatı katında ise eğimli çatı yalıtılmalıdır. Zeminde ise toprağa oturan döşemeler ve ısıtılmayan bodrumun üstündeki döşemeler yalıtılır.</p>''']),
 ("ekb","Enerji Kimlik Belgesi",[
  '''<p>Enerji Kimlik Belgesi (EKB), binanın enerji tüketimini ve karbon salımını A'dan G'ye sınıflandırır. Yeni binalarda iskân sürecinde istenir; satış ve kiralamalarda da gündeme gelir.</p>
<p class="note">Yalıtım, havalandırmayla birlikte düşünülmelidir. Hava sızdırmazlığı artan bir evde nemi dışarı atacak düzenli havalandırma planlanmazsa yoğuşma sorunları yaşanabilir. Cephe kaplamaları için <a href="/rehber/cephe-malzemeleri-rehberi/">cephe malzemeleri rehberimize</a> göz atın.</p>'''])],
 related_svc="insaat-anahtar-teslim"),

dict(slug="cephe-malzemeleri-rehberi", img="e7", cat="Yeni yapı", mins=7,
 title="Cephe Malzemeleri Rehberi: Sıva, Taş, Kompozit, Ahşap ve Daha Fazlası",
 desc="Ev ve bina cephesi için sıva ve boya, doğal taş, kompozit panel, seramik, ahşap, HPL, tuğla, brüt beton ve cam cephe seçeneklerinin görünüm, dayanım ve bakım açısından karşılaştırması.",
 lead="Cephe, binanın hem yüzü hem kalkanıdır. Doğru malzeme yağmura, güneşe ve zamana dayanırken yapının karakterini de belirler.",
 body=[("secenekler","Başlıca cephe malzemeleri",[
  F("e1","Beyaz sıva ve ahşap kaplamanın birlikte kullanıldığı sade bir cephe") +
  '''<div class="tbl"><table><thead><tr><th>Malzeme</th><th>Görünüm</th><th>Dayanım ve bakım</th></tr></thead><tbody>
<tr><td>Dekoratif sıva ve boya</td><td>Sade, her renge uygun</td><td>Ekonomik; zamanla boya yenilemesi gerekir</td></tr>
<tr><td>Doğal taş</td><td>Prestijli, zamansız</td><td>Çok dayanıklı; ağırdır, güçlü taşıyıcı ankraj ister</td></tr>
<tr><td>Kompozit panel</td><td>Modern, düz, metalik</td><td>Hafif ve hızlı; yangın sınıfı mutlaka kontrol edilmeli</td></tr>
<tr><td>Seramik / granit giydirme</td><td>Taş veya beton görünümü</td><td>Leke tutmaz, bakımı kolay</td></tr>
<tr><td>Ahşap</td><td>Sıcak, doğal</td><td>Düzenli koruyucu bakım ister; renk zamanla değişir</td></tr>
<tr><td>Kompozit ahşap / HPL</td><td>Ahşap ya da düz renk görünümü</td><td>Ahşaba göre daha az bakım</td></tr>
<tr><td>Tuğla</td><td>Dokulu, sıcak</td><td>Uzun ömürlü; derz bakımı</td></tr>
<tr><td>Brüt beton</td><td>Ham, güçlü</td><td>Kalıp kalitesi görünümü belirler; koruyucu uygulama gerekir</td></tr>
<tr><td>Cam giydirme</td><td>Şeffaf, kurumsal</td><td>Isı kontrolü ve temizlik planlanmalı</td></tr></tbody></table></div>''']),
 ("havalandirmali","Havalandırmalı cephe nedir?",[
  '''<p>Kaplama malzemesinin, yalıtımın önünde bir hava boşluğu bırakılarak taşıyıcı alt konstrüksiyona asıldığı sistemdir. Arkadaki hava akışı nemi uzaklaştırır, yaz aylarında cephenin ısınmasını azaltır. Seramik, taş, kompozit ve HPL kaplamalar bu şekilde uygulanabilir.</p>''']),
 ("secim","Seçerken nelere dikkat etmeli?",[
  '''<ul><li><b>İklim:</b> Yağış, don ve güneş alma durumu malzemenin ömrünü etkiler.</li><li><b>Yangın güvenliği:</b> Özellikle çok katlı binalarda kaplama ve yalıtımın yangın sınıfı yönetmeliğe uygun olmalı; panel seçerken çekirdek malzemesini sorun.</li><li><b>İmar ve plan notları:</b> Bazı bölgelerde cephe malzemesi ya da rengi sınırlandırılmış olabilir.</li><li><b>Bakım:</b> Ulaşılması zor yüksek cepheler için az bakım isteyen malzemeler tercih edin.</li><li><b>Detaylar:</b> Pencere çevresi, denizlik, parapet ve köşe birleşimleri cephenin hem görüntüsünü hem su geçirmezliğini belirler.</li></ul>
<p class="note">Cepheyi yalıtımla birlikte tasarlamak gerekir. Ayrıntılar için <a href="/rehber/isi-yalitimi-ve-enerji-verimliligi/">ısı yalıtımı rehberimize</a> bakabilirsiniz.</p>'''])],
 related_svc="mimari-tasarim"),
    ]
