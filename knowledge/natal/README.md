# E. Natal Astrolojisi Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin E. Natal Astrolojisi modülünü içerir. Planets, Signs, Houses ve Aspects modüllerini sentezleyerek bir natal haritanın BÜTÜNSEL nasıl okunacağını kapsar; tekil gezegen/burç/ev/açı yorumlarını değil, bunları bir araya getiren teknikleri (chart ruler, element/modalite dengesi, dispositor zinciri, harita şekli) içerir.

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `natal_reading_methods.json` | Chart ruler, element/modalite dengesi, dispositor zinciri — standardize veri |
| `chart_shapes.json` | Marc Edmund Jones'un 7 harita şekli (Bundle, Bowl, Bucket, Splash, Splay, Locomotive, Seesaw) |
| `chart_ruler.md` | Yükselen yöneticisi: bulma yöntemi, geleneksel/modern öncelik, yorum adımları |
| `element_modalite_dengesi.md` | Element/modalite sayma yöntemleri, eksik element yorumu, hakim element/modalite |
| `dispositor_zinciri.md` | Dispositor zinciri, final dispositor, mutual reception, kritik terminoloji ayrımı |
| `harita_sekilleri.md` | 7 Jones şeklinin anlatı biçiminde sunumu + alternatif isimlendirme sistemleri |
| `natal_kaynakca.md` | Tam bibliyografya + tespit edilen metodolojik anlaşmazlıklar |
| `natal_kalite_kontrol.md` | 4 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_natal.md` | Araştırılmamış konular, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **7/7 harita şekli** benzersiz ve kaynaklı olarak doğrulandı.
- **Chart ruler politikası**, Burçlar/Evler modüllerindeki geleneksel/modern ikili yöneticilik yaklaşımıyla tutarlı tutuldu.
- **Kritik terminoloji ayrımı korundu:** Mutual reception (yalnızca 2 gezegen) ile 3+ gezegenli kapalı döngü birbirine karıştırılmadı — bu, kaynaklarda özellikle vurgulanan yaygın bir hata noktasıydı.
- **1 metodolojik anlaşmazlık** açıkça belgelendi: Dane Rudhyar'ın "Splash" şeklini geçersiz sayması, diğer kaynakların ise standart kabul etmesi.
- **1 zayıf/tek-kaynaklı iddia** işaretlendi: modalite analizinde "karşıtlıkların sayısal çoğunluktan önce geldiği" kuralı yalnızca bir blog kaynağına dayanıyor, çapraz doğrulanmadı.

## Diğer Modüllerle Bağlantı

- Burçlar modülü: chart ruler ve dispositor zinciri, domicile verileriyle doğrudan bağlantılı.
- Evler modülü: chart ruler'ın bulunduğu ev, yorumun en açıklayıcı katmanı olarak kullanılıyor.
- Açılar modülü: dispositor zinciri ve element/modalite dengesi, açı deseni analiziyle birlikte (ileride G/J modüllerinde) kullanılacak.
- G. Prediktif Teknikler, H. İlişki Astrolojisi, J. İleri Teknikler: Solar return, sinastri, composite harita, Kader Haritası, aile astrolojisi gibi kullanıcının nihai hedefindeki teknikler bu modüllere ertelenmiştir.

## Not

Bu modülün denetimi tamamlanmadan F. Transit Astrolojisi modülüne geçilmeyecektir.
