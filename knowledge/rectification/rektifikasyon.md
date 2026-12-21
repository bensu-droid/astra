# Rektifikasyon (Doğum Saati Düzeltme)

> Kaynak kodları (R1…R16) için `rektifikasyon_kaynakca.md`, kaynak katmanları (T1–T6) için `../_method/arastirma_yontemi.md` dosyasına bakın.
> **Kapsam:** Bu modül bir yorumlama ve yöntem bilgi bankasıdır, hesaplama motoru değildir. Açı, direksiyon ve ilerletme değerleri her zaman efemeris tabanlı hesaplama motorundan alınmalıdır.

## 1. Tanım ve sınırlar

Rektifikasyon, bilinmeyen ya da belirsiz bir doğum saatini kişinin tarihli hayat olaylarından geriye doğru çalışarak tahmin etme işlemidir. Mantığı şudur: Bir aday saat için çizilen haritadaki zamanlama teknikleri (transit, ilerletme, direksiyon) gerçekte yaşanan olaylarla örtüşüyorsa, o saat doğruya yakın kabul edilir [R1, R10].

**Temel sınırlar (uygulayıcılar da kabul ediyor):**
- Sonuç her zaman spekülatiftir. Gerçek doğum saati sonradan bulunmadıkça rektifiye edilmiş bir saati doğrulamanın kesin bir yolu yoktur [R5].
- Astrologlar farklı teknikler tercih ettiği için aynı kişi için farklı saatlere ulaşabilirler. Rektifiye edilmiş saat kullanılıyorsa bu durum baştan belirtilmelidir [R5].
- En kötü hâliyle rektifikasyon, astroloğun beğendiği yoruma uyan saati bulup işi bitmiş saymasına, yani astroloji diliyle yapılmış bir doğrulama yanlılığına (confirmation bias) dönüşebilir [R14, T6].

## 2. Veri kalitesi: önce kaynağı derecelendir

Rektifikasyona başlamadan önce eldeki saatin ne kadar güvenilir olduğu belirlenir. Standart başvuru **Rodden Derecelendirmesi**dir [R9, R10]:

| Derece | Anlamı |
|---|---|
| AA | Doğum belgesi, resmî kayıt ya da yazılı aile kaydı |
| A | Kişinin kendisinden, yakınından ya da yakın çevresinden aktarılan bilgi |
| B | Biyografi ya da otobiyografi |
| C | Belirsiz ya da izlenemeyen kaynak |
| DD | "Kirli veri": kaynaklar birbiriyle çelişiyor ya da saat spekülatif |
| X | Doğum saati bilinmiyor |
| XX | Tarih ya da saat hakkında çelişkili bilgi |

**Dikkat edilecek noktalar:**
- AA bile kesinlik garantisi değildir. Belgedeki saat doğumdan biraz sonra yazılmış ya da 5, 10, 15 veya 30 dakikaya yuvarlanmış olabilir [R10, R11].
- Yalnızca yanlış bir saat dilimi ya da yaz saati dönüşümü bile yanlış bir Yükselen üretebilir [R10].
- Rektifiye edilmiş bir saat **asla AA gibi sunulmamalıdır.** Uygulayıcılar, rektifiye saatlerin bu açıklama yapılmadan veri tabanlarına girmesini eleştirmektedir [R5]. Ampirik çalışma da AA olarak sunulan rektifiye saatleri veri setinden çıkarmıştır [R6].

## 3. Saate ne kadar duyarlı? (hesaplamadan önce bilinmesi gereken)

- **MC (Tepe Noktası):** Gökyüzü yaklaşık 4 dakikada 1 derece döner. Bu yüzden MC kabaca 4 dakikada 1 derece ilerler.
- **Yükselen (ASC):** "4 dakika = 1 derece" kuralı Yükselen için **yalnızca ortalamadır** [R1 ile R8 karşılaştırması]. Burçlar enleme göre farklı hızda yükselir:
  - Kuzey yarımkürede Oğlak'tan İkizler'e kadar olan burçlar **kısa yükselimli** (hızlı), Yengeç'ten Yay'a kadar olanlar **uzun yükselimli** (yavaş) burçlardır. Güney yarımkürede bu durum tersine döner [R8].
  - Örneğin St. Petersburg enleminde Koç ve Balık yaklaşık 35 dakikada, Başak ve Terazi ise 3 saati aşkın sürede yükselir [R8].
  - Pratik sonucu: Kısa yükselimli bir burç doğarken 20 dakikalık belirsizlik Yükselen'in burcunu bile değiştirebilir. Ekvatora yakın yerlerde aynı 20 dakika yalnızca birkaç derecelik fark yaratır [R8].
- **Ay:** Günde ortalama 13 derece kadar ilerler. 24 saatlik bir belirsizlikte Ay burç değiştirebilir. Bu yüzden önce Ay'ın o gün burç değiştirip değiştirmediği kontrol edilir [R5].

## 4. Başlangıç durumu: zaman penceresi

| Durum | Zorluk | Strateji |
|---|---|---|
| 24 saatin tamamı bilinmiyor | En zor | Önce Ay burcu, sect (gündüz/gece doğumu) ve Yükselen burcu adaylarını daralt |
| Kaba bir zaman biliniyor ("sabaha karşı", "akşam") | Orta | 2–4 Yükselen burcu adayını karşılaştır |
| Yuvarlanmış bir saat var | En kolay | Burç zaten belli, derece ince ayarı yap. Yükselen burç sınırındaysa iki burç da test edilir |

Pencere ne kadar darsa iş o kadar "iki üç Yükselen burcundan hangisi" sorusuna iner [R5].

## 5. Süreç (adım adım)

1. **Kayıt ara:** Doğum belgesi, hastane kaydı, bebek defteri, yakınların hatırladıkları. Bunlar saati daraltabilir [R5].
2. **Pencereyi tanımla:** Bu aralıkta haritada neyin değiştiğini listele: Yükselen burcu, MC burcu, Ay burcu ve açıları, gezegenlerin ev konumları [R5].
3. **Önce Yükselen burcunu belirle, sonra dereceyi:** On iki burç olduğu için önce burç düzeyinde eleme yapılır. Tam burç evleri (Whole Sign) burç karşılaştırmasını kolaylaştırır [R5].
4. **Tarihli olayları topla:** Kişiye dikkatli sorular sorulur. Olaylar ev konularına göre sınıflanır (bkz. Bölüm 6). İnsanlar kendi olağandışı deneyimlerini sıradan görme eğiliminde olduğundan yanıtlar yanıltıcı olabilir [R5].
5. **Aday saatleri oluştur** ve her adayı **aynı olay seti** üzerinden test et [R2].
6. **Ayrılmış olaylarla doğrula:** Rektifikasyonda kullanılmayan olaylar sona saklanır. Bulunan saat bu olayları da açıklayabiliyor mu diye bakılır [R2].
7. **Raporla:** Destekleyen ve çelişen göstergeler, alternatif saatler ve belirsizlik birlikte sunulur (bkz. Bölüm 9).

## 6. Olay türleri: ev konularına göre ne sorulur

Uygulayıcıların önerdiği eşleştirme şöyledir [R5]:

| Ev | Sorulacak olaylar |
|---|---|
| 1 | Karakter, beden, görünüş, ciddi sağlık olayları |
| 2 | Para, mal, kazanç ve kayıplar |
| 3 | Kardeşler, kısa yolculuklar, ilk ve orta eğitim |
| 4 | Ebeveynler, ev, taşınmalar, yaşam koşulları |
| 5 | Çocuklar |
| 6 | Hastalık, sakatlanma, iş, astlar |
| 7 | İlişkiler, evlilik, ortaklar |
| 8 | Ölümler, başkalarının parası, miras |
| 9 | İnanç, uzak yolculuklar, yabancı ülkeler, yükseköğrenim |
| 10 | Kariyer, itibar |
| 11 | Arkadaşlar, gruplar |
| 12 | Düşmanlar, kayıplar, yalnızlık ve kapanma dönemleri |

**İyi olay:** Tarihi kesin (en azından ay ve yıl), dışarıdan gözlenebilir ve belirli bir ev konusuna açıkça bağlanabilen olay (taşınma, evlilik, ebeveyn kaybı, kaza, ameliyat, işe giriş veya işten çıkış).
**Zayıf olay:** Tarihi belirsiz, içsel ya da birçok eve aynı anda bağlanabilen olay ("o yıl kendimi kötü hissettim"). *Bu ayrım yaygın uygulayıcı pratiğinin özetidir; tek bir kaynağa dayanmamaktadır.*

## 7. Teknikler

| Teknik | Saate duyarlılık | En iyi kullanım | Uyarılar | Kaynak |
|---|---|---|---|---|
| **Yükselen burcu (karakter ve görünüş)** | Burç düzeyi | Adayları daraltmak | Öznel. Tek başına kesin saat vermez | R1, R5 |
| **Sect, benefik ve malefik gezegenler** | Gündüz/gece | 24 saatlik pencerede ilk eleme | Hafifletici etkenler okumayı karıştırabilir | R5, R6 |
| **Yükselen yöneticisi (durumu ve evi)** | Burç düzeyi | Karakter ve hayat yönüyle karşılaştırma | Ev yöneticilikleri üst üste binince sonuç karışabilir | R5 |
| **Ay'ın burç ve açı değişimleri** | Saatler | Pencere içinde Ay burç değiştiriyorsa | — | R5 |
| **Transitler (açılara ve evlere)** | Açıların derecesine bağlı | Doğrulama. Yavaş gezegenler (Satürn, Jüpiter ve dış gezegenler) belirli hayat dönemlerine bağlanabildiği için daha kullanışlıdır | Transitin kendisi saate göre değişmez, değişen açıların konumudur | R1, R5 |
| **Yıllık profeksiyonlar** | Burç düzeyi | Yükselen burcu karşılaştırması (her yıl bir burç) | Derece vermez | R5 |
| **Zodiacal Releasing** | Lot'ların burç değiştirdiği noktalar | İnce ayar | Lot hesabı doğru sect'e bağlıdır | R5 |
| **İkincil ilerletmeler** | İlerlemiş ASC ve MC saate duyarlıdır | İlerlemiş Ay ayda yaklaşık 1 derece ilerler ve yıl içindeki zamanlamada kullanılır. İlerlemiş Güneş yaklaşık 30 yılda bir burç değiştirir | — | R1 |
| **Solar Arc direksiyonları** | Orta (açılar üzerinden) | Açılarla ilgisi açık olan büyük olaylar. Her şey yılda yaklaşık 1 derece ilerler | Bir olay 35 yaşında olduysa, ilgili gezegen ile açı arasında yaklaşık 35 derece olmalıdır | R1 |
| **Primer direksiyonlar** | En yüksek | Dakika düzeyinde ince ayar | Aşağıdaki tartışmaya bakın | R3, R7, R12 |
| **Prenatal Epoch (Hermes Terazisi)** | Teoride yüksek | Yalnızca doğrulayıcı olarak | Kanıt zayıf. Bölüm 7.2'ye bakın | R4, R15, R16 |
| **Animodar** | Derece düzeyi | Doğum öncesi yeni ay ya da dolunay (syzygy) ile Yükselen derecesini düzeltmek | Tarihsel teknik. Modern doğrulaması yok | R13 |

### 7.1 Primer direksiyonlar: hassasiyet tartışması
- **Lehine:** Primer direksiyonlar gökyüzünün günlük dönüşüne dayandığı için birkaç dakikalık saat farkını bile ayırt edebilir. Ayrıca transit ve ilerletmelerden bağımsız, ayrı bir kanıt hattı sağlar [R3, T3]. Wikipedia'ya göre 4 dakikalık bir saat hatası tahmin edilen olayı yaklaşık bir yıl kaydırır [R7, T5].
- **Aleyhine ve sınırlar:** Uygulayıcı Anthony Louis'e göre kendi deneyiminde primer direksiyonlar olayların ancak birkaç aylık genel dönemini gösteriyor, olayları yalnızca ara sıra tam zamanlıyor [R12, T2]. Ayrıca hesaplama seçimleri sonucu değiştiriyor: Placidus semi-arc ya da Regiomontanus yöntemi, Ptolemaios ya da Naibod anahtarı, gezegen enleminin hesaba katılıp katılmaması [R12]. Klasik bir rektifikasyon el kitabı da primer direksiyonların ilk adım olarak değil, Yükselen diğer tekniklerle seçildikten sonra **son adım** olarak kullanılmasını önerir [R17, scribd üzerinden ikincil erişim].
- **Kural:** Hangi yöntem ve anahtar kullanıldıysa raporda açıkça yazılmalıdır. Farklı yöntemlerle çıkan sonuçlar karşılaştırılmadan birleştirilmez.

### 7.2 Prenatal Epoch ve Hermes Terazisi (Trutine of Hermes)
- **İddia:** Doğum haritası ile yaklaşık 10 kameri ay (yaklaşık 273 gün) önceki "gebelik anı" haritası arasında bir değiş tokuş ilişkisi vardır: Doğumdaki Yükselen gebelik anındaki Ay'a, doğumdaki Ay da gebelik anındaki Yükselen'e (ya da karşıt noktalarına) karşılık gelir [R15, R4].
- **Durumu:** Olay listesi gerektirmediği için olaylara dayalı yöntemlerden bağımsızdır. Bu nedenle tek başına değil, doğrulayıcı olarak kullanılması önerilir [R4, T3]. Modern sürümünün 19. yüzyıl sonunda Sepharial'e dayandığı yalnızca ikincil bir belgede geçiyor (**doğrulanmadı**) [R16]. Bağımsız bir ampirik doğrulamasına rastlanmadı.

## 8. Kanıt durumu: uygulayıcı görüşü ile ampirik bulgu çelişiyor

Bu iki görüş birbiriyle çelişiyor. **Kasıtlı olarak birleştirilmeden** ayrı ayrı veriliyor.

**A. Uygulayıcı görüşü (T2/T3):** Güvenilir bir rektifikasyon birden çok tekniği birlikte kullanır. Doğru saat yalnızca bir teknikte değil, hepsinde tutarlı sonuç vermelidir. Yöntemlerin aynı saatte buluşması sonuca duyulan güveni belirgin biçimde artırır [R1].

**B. Ampirik çalışma (T4, hakemsiz, 2026-07-11) [R6]:**
- **Veri:** 63 doğrulanmış kişi (48'i AA, 15'i A dereceli), 888 tarihli olay. Ayrıca modeli kurarken hiç kullanılmayan, 1970 sonrası doğumlu 20 kişilik ayrı bir doğrulama grubu.
- **Test edilen teknikler:** Firdaria, yıllık profeksiyon, açılara primer direksiyonlar ve sect ile ilgili gösterge sinyalleri.
- **Sonuçlar:**
  - Dakika düzeyinde doğum saati **geri bulunamadı.** Primer direksiyonların ortalama saat hatası yaklaşık 406 dakikaydı. Rastgele tahminde beklenen değer yaklaşık 360 dakika.
  - Tek tek teknikler gerçek saati adaylar arasında ancak 55. ve 59. yüzdeliklerde konumlandırdı. Yazarlar bunu "şansın bir fısıltı üstü" diye tanımlıyor.
  - Teknikler körlemesine birleştirilince sonuç **kötüleşti:** 51. ve ardından 49. yüzdelik.
  - Geri bulunabilen tek şey **sect** oldu: doğumun gündüz mü gece mi olduğu, yaklaşık %70 doğrulukla. Bu doğruluğun büyük kısmı doğum gününün gündüz uzunluğu oranından geliyor. Buna, sect'e aykırı malefik doktrini (Mars'ın etkisini taşıyan talihsizlikler gündüze, Satürn'ün etkisini taşıyanlar geceye işaret eder) ekleniyor. Sect'in benefiğine dair karşı doktrin ise hiçbir sinyal vermedi.
- **Yazarların belirttiği sınırlılıklar:** Örneklem küçük (n=63). Veri yalnızca belgelenmiş ünlü kişilerden oluşuyor, bu yüzden sıradan insanlara genellenemeyebilir. Anahtar kelime listelerinde araştırmacıların seçim payı var.

**Bilgi bankasının tutumu:** Hangi görüşün doğru olduğuna karar verilmez. Ancak iki sonuç pratiğe yansıtılır:
1. "Birçok teknik buluştu" demek, teknikler ve orblar **önceden** sabitlenmemişse ve sonuç ayrılmış olaylarla test edilmemişse kanıt sayılmaz.
2. Kullanıcıya hiçbir zaman "kesin doğum saatiniz budur" denmez. Sonuç olası saat aralığı ve güven düzeyi olarak sunulur.

## 9. Sık yapılan hatalar ve önyargılar

- **Aşırı uyum (overfitting):** Teknik sayısı, olay sayısı ve kabul edilen orb genişledikçe hemen her aday saat için "tutan" bir şey bulunur. Bunu önlemek için teknik seti, orblar ve olay listesi aday saatlere bakmadan önce sabitlenir. Az sayıda olayla saat kesinleştirilmez.
- **Doğrulama yanlılığı:** Astroloğun beğendiği yorumu destekleyen saati seçmesi [R14].
- **Güvenilmez hafıza:** Ebeveynlerin hatırladıkları saat yanlış olabilir. Kişinin kendi aktardığı olaylar da eksik ya da yanlış olabilir [R5].
- **Her haritayı rektifiye etmek:** Kayıtlı saat doğru olabilir. Astroloğun yeterli tekniği ya da kişinin hayatı hakkında yeterli bilgisi olmayabilir [R5].
- **Natal yorum becerisine bağımlılık:** Rektifikasyonun başarısı astroloğun doğum haritası yorumundaki ustalığına bağlıdır [R5].
- **Yöntemi belirtmemek:** Ev sistemi, direksiyon yöntemi ve anahtar yazılmazsa sonuç tekrarlanamaz.

## 10. Rapor formatı (çıktıda mutlaka bulunması gerekenler)

1. Girdi: doğum tarihi, yeri, varsa saat aralığı ve Rodden benzeri veri kalitesi etiketi.
2. Kullanılan teknikler, ev sistemi, direksiyon yöntemi ve anahtar, orblar (aday saatlere bakmadan önce sabitlenmiş hâliyle).
3. Kullanılan olaylar ile doğrulama için ayrılan olaylar, ayrı listeler hâlinde.
4. Her aday saat için destekleyen ve çelişen göstergeler.
5. Önerilen saat aralığı (tek bir saat değil), alternatif adaylar ve belirsizlik.
6. Sabit uyarı: "Bu saat astrolojik yöntemlerle yapılmış bir tahmindir, doğrulanmış bir doğum saati değildir."

## 11. Astra uygulaması için öneriler

- **Aşama 1 (düşük risk):** Yalnızca sect (gündüz/gece) ve Yükselen burcu adaylarını göster. Her adayın ne zaman başlayıp ne zaman bittiğini ve haritada neyin değiştiğini listele.
- **Aşama 2:** Kullanıcıdan tarihli olaylar al (tür ve ev konusu seçimiyle). Her olay için hangi aday saatin destekleyen bir göstergesi olduğunu tablo hâlinde göster. Karar kullanıcıda ya da astrologda kalsın.
- **Aşama 3 (dikkatli):** Primer direksiyon ve solar arc ile derece düzeyinde ince ayar. Yöntem ve anahtar her zaman ekranda yazılı olsun.
- Rektifiye edilmiş saat profilde **"tahmini (rektifiye)"** etiketiyle saklanmalı, kullanıcının girdiği saatle karıştırılmamalıdır.
- Otomatik "en iyi saat" puanı gösterilecekse, ampirik bulgu [R6] gereği rastgele beklenen başarı düzeyiyle karşılaştırılmadan sunulmamalıdır.
