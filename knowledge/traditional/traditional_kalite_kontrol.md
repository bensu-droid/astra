# I. Geleneksel Batı Astrolojisi — Kalite Kontrol Raporu

## Yapılan Otomatik Testler (13/13 başarıyla geçti)

1. **JSON geçerliliği** (4 test): `whole_sign_houses.json`, `sect.json`, `hellenistic_lots.json`, `traditional_vs_modern_rulership.json` dosyalarının her biri `python3 -I` ile ayrıştırılarak sözdizimsel geçerliliği doğrulandı.
2. **Kaynak ataması tamlığı** (4 test): Her dosyada `source_ids` alanı içeren tüm bilgi bloklarının boş olmadığı programatik olarak doğrulandı.
3. **Kaynak referans tutarlılığı** (4 test): Her dosyada kullanılan tüm `source_ids` değerlerinin, ilgili dosyanın `_meta.source_registry` bölümünde tanımlı olduğu doğrulandı; sarkan (tanımsız) referans bulunmadı.
4. **Matematiksel tutarlılık** (1 test): Lot of Fortune ve Lot of Spirit formüllerinin birbirinin tam tersi olduğu ve Yükselen'den eşit açısal mesafede, zıt yönlerde yer aldığı (ayna simetrisi) programatik olarak doğrulandı (örnek değerlerle: Yükselen=100°, Güneş=50°, Ay=200° için Fortune ve Spirit'in Yükselen'e olan açısal mesafelerinin eşit olduğu teyit edildi).

## Manuel Çapraz Kontrol Notları

- **Whole Sign Houses'ın tarihsel önceliği**, birbirinden bağımsız üç kaynakta (The Astrology Podcast transkriptleri, Fifth House Astrology, Scribd derlemesi) tutarlı biçimde doğrulandı.
- **Sect doktrininin gezegen ataması** (gündüz: Güneş-Jüpiter-Satürn; gece: Ay-Venüs-Mars), kontrol edilen 7 farklı kaynakta (Wikipedia, 2 Astrology Podcast kaynağı, Kepler College, 2 pratisyen blogu, Kerykeion.net) birebir tutarlı çıktı — bu modülün en güçlü doğrulanmış bulgusudur.
- **Lot of Fortune/Spirit formülleri**, matematiksel olarak (ayna simetrisi testi ile) doğrulandı; ancak gece doğumlarında hangi formülün "doğru" olduğu konusunda tarihsel bir anlaşmazlık (Ptolemy vs. diğer Helenistik kaynaklar) tespit edildi ve şeffaf biçimde belgelendi.
- **Geleneksel/modern yönetim tartışması**, Astro.com'un (Astrodienst) resmi "Uranus-Pluto off" seçeneği üzerinden kurumsal düzeyde doğrulandı — her iki sistemin de profesyonel yazılımlarda eşit meşruiyetle sunulduğu teyit edildi.

## Şeffaf Biçimde İşaretlenen Belirsizlikler / Tek-Kaynaklı İddialar

1. Whole Sign Houses'tan kuadrant ev sistemlerine geçişin (MS ~850) nedeni bilinmiyor — spekülatif teoriler kesin açıklama olarak sunulmadı.
2. Mars'ın gece, Satürn'ün gündüz sect takımında olmasının tam gerekçesi derinlemesine detaylandırılmamıştır.
3. Lot of Fortune'un gece doğumlarındaki formülü konusunda Ptolemy/Lilly ile diğer Helenistik kaynaklar arasında çözülmemiş bir anlaşmazlık vardır; bazı modern web hesaplayıcılarının sect ayrımını hiç yapmadığı bir hata kaynağı olarak not edildi.
4. Geleneksel prediktif tekniklerin yalnızca geleneksel yönetim sistemiyle uyumlu olduğu iddiası tek bir ikincil/pratisyen kaynağına dayanır.
5. Geleneksel vs modern yönetim sisteminden hangisinin "doğru" olduğu konusunda genel konsensüs yoktur; modül taraf tutmaz.

## Sonuç

Modülün temel yapıları (Whole Sign Houses'ın tarihsel önceliği, sect'in gezegen ataması, Lot hesaplama formülleri, geleneksel yönetim tablosu) çoklu kaynaklarla tutarlı biçimde doğrulanmıştır. Bu modülün diğer modüllere kıyasla en belirgin özelliği, **"bilinmiyor"** olarak açıkça işaretlenen bir tarihsel soru (whole sign → kuadrant geçişinin nedeni) içermesidir — bu, projenin "kaynaksız bilgi doğrulanmış gibi sunulmayacak" ilkesinin doğrudan bir uygulamasıdır.

**Genel değerlendirme: 13/13 otomatik test geçti; tüm bilinen belirsizlikler ve tek-kaynaklı iddialar şeffaf biçimde işaretlendi.**
