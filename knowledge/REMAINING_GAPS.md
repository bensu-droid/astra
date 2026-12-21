# REMAINING_GAPS.md — Kalan Eksiklikler ve Belirsizlikler

Uzman denetimi, 2026-12-20. Her modülün kendi `eksikler_ve_belirsizlikler_*.md` dosyası zaten o modüle özgü boşlukları listeler (bkz. aşağıdaki "Modül bazlı eksiklikler" bölümü, yalnızca başlık düzeyinde özetlenmiştir — ayrıntı için ilgili dosyaya bakınız). Bu rapor özellikle **bu denetimde yeni ortaya çıkan veya vurgulanan** eksiklikleri öne çıkarır.

## A. Bu Denetimde Yeni Tespit Edilen / Vurgulanan Eksiklikler

1. **Kaynak kalitesi — birincil kaynak yoksunluğu (4 modül)**: `aspects`, `predictive`, `transits`, `natal` modüllerinin kaynakçalarında **hiçbir birincil kaynağa (Ptolemy, Kepler, Vettius Valens, Ebu Mashar, Lilly, Marc Edmund Jones orijinalleri) doğrudan erişilmemiştir** — tamamı ikincil/internet kaynaklarına (podcast transkriptleri, yazılım dokümantasyonu, blog) dayanır. Bu denetimde her birine 5-kategorili (birincil/uzman kitap/akademik/eğitim-kurumu/ikincil) sınıflandırma eklenmiş ve bu açık **görünür hale getirilmiştir** (bkz. ilgili `*_kaynakca.md` §F/G). Eksikliğin kendisi **giderilmemiştir** — bu, gelecekteki bir çalışmada birincil metinlerin (ör. Project Hindsight çevirileri, Brennan'ın *Hellenistic Astrology* kitabı) satın alınıp doğrudan taranmasını gerektirir.
2. **Transit modülü — gerçek hesaplama motoru yok**: Modülün yalnızca bir yorumlama bilgi bankası olduğu, Swiss Ephemeris tabanlı gerçek hesaplama motorunun (hassas konum, kesinleşme tarihi, istasyon tarihleri, applying/separating, saat dilimi dönüşümü) **henüz hiç kodlanmadığı** bu denetimde `transits/README.md`'ye açıkça eklenmiştir. Bu, ayrı bir yazılım geliştirme projesidir (Astra'nın Solar Return özelliğinde olduğu gibi).
3. **Mars/Satürn sect bulmacası çözülmemiş**: Mars'ın neden gece, Satürn'ün neden gündüz takımında olduğuna dair tam tarihsel/kozmolojik gerekçe tek bir öğretim kaynağında (S5) bile derinlemesine açıklanmamış — `sect.json`'da `is_gap: true` olarak zaten işaretli, bu denetim bunu doğrulamış ve değiştirmemiştir.
4. **Antipodal midpoint belirsizliği çözümsüz (yapısal)**: İki nokta tam 180° arayla durduğunda (ör. 0° ve 180°) iki orta nokta (90°/270°) matematiksel olarak eşit derecede geçerlidir; bu durum için **evrensel bir standart yoktur** ve olamaz — bu bir "eksiklik" değil, astrolojinin kendi matematiksel yapısından kaynaklanan kalıcı bir belirsizliktir (hem `midpoints_cosmobiology.md` hem `composite_chart.md`'de artık tutarlı biçimde not edilmiştir).
5. **Solar Return — relocation desteklenmiyor (Astra uygulaması)**: Daha önceki oturumda kodlanan Solar Return özelliği yalnızca doğum yerinde hesaplama yapar; coğrafi yer değiştirme (relocation) desteklenmemektedir — bu `predictive/solar_return.md`'de tartışılan relocation tekniğinin uygulamaya henüz **hiç yansıtılmadığı** anlamına gelir. Gelecekteki bir geliştirme maddesidir.

## B. Modül Bazlı Eksiklikler (önceden belgelenmiş, bu denetimde değiştirilmemiştir)

| Modül | Dosya | Başlıca eksiklik(ler) |
|---|---|---|
| A. Gezegenler | `planets/eksikler_ve_belirsizlikler.md` | (modül kendi dosyasına bakınız) |
| B. Burçlar | `signs/eksikler_ve_belirsizlikler.md` | (modül kendi dosyasına bakınız) |
| C. Evler | `houses/eksikler_ve_belirsizlikler_evler.md` | (modül kendi dosyasına bakınız) |
| D. Açılar | `aspects/eksikler_ve_belirsizlikler_acilar.md` | Septile/novile/undecile'ın neden göz ardı edildiği net değil; birincil kaynak erişimi yok (bkz. §A.1) |
| E. Natal | `natal/eksikler_ve_belirsizlikler_natal.md` | (modül kendi dosyasına bakınız); birincil kaynak erişimi yok (bkz. §A.1) |
| F. Transit | `transits/eksikler_ve_belirsizlikler_transit.md` | Hesaplama motoru eksikliği (bkz. §A.2); birincil kaynak erişimi yok |
| G. Prediktif | `predictive/eksikler_ve_belirsizlikler_predictive.md` | Firdaria düğüm sıralaması anlaşmazlığı; birincil kaynak erişimi yok |
| H. İlişki | `relationships/eksikler_ve_belirsizlikler_relationship.md` | (modül kendi dosyasına bakınız) |
| I. Geleneksel | `traditional/eksikler_ve_belirsizlikler_traditional.md` | Mars/Satürn sect bulmacası (bkz. §A.3) |
| J. İleri Teknikler | `advanced/eksikler_ve_belirsizlikler_advanced.md` | Lot of Eros Releasing, Primary Directions, Uranian hipotetik gezegenler, parans, tam sabit yıldız kataloğu kapsam dışı |

## C. Henüz Araştırılmamış / Kullanıcının Uzun Vadeli Yol Haritasında Kalan Konular

- Family astrology (aile astrolojisi) — bu modüllerle doğrudan bağlantı kurulmamıştır (daha önce `advanced/eksikler_ve_belirsizlikler_advanced.md`'de de not edilmiştir).
- "Astrolojik Kader Haritası" ve "yaşanmış zamanlar astrolojisi" — kapsamı henüz netleştirilmemiştir; Zodiacal Releasing/Solar Arc ile olası (ama doğrulanmamış) bir yapısal benzerlik öne sürülmüştür.

## D. İkinci Denetim Güncellemesi (2026-12-21)

6. **Gerçek ephemeris doğrulaması yapılamıyor (altyapı kısıtlaması)**: Bu sandbox ortamında JPL/Swiss Ephemeris dosya sunucularına (ör. `ssd.jpl.nasa.gov`) ağ erişimi agent-proxy tarafından 403 ile reddedilmektedir. Bu nedenle hiçbir test, Swiss Ephemeris/JPL DE44x düzeyinde "mutlak" astronomik hassasiyete karşı doğrulanamamıştır; bunun yerine bağımsız ama düşük-hassasiyetli (Meeus, ~0.01°) bir algoritma kullanılmıştır. Gerçek bir ephemeris karşılaştırması için ya bu ortama bir .bsp dosyasının elle yüklenmesi ya da ağ erişiminin genişletilmesi gerekir — bu, bir sonraki adımda ele alınabilecek somut bir altyapı ihtiyacıdır.
7. **Transit kesinleşme/retro testleri hâlâ sentetik modellere dayanır**: İkinci denetimde testler çok daha gerçekçi (değişken hızlı, retrograde içeren) modellere taşınmıştır, ama bunlar yine de gerçek bir gezegenin ephemeris verisi DEĞİLDİR. Gerçek bir Astra transit motoru yazılacaksa, bu testler yalnızca algoritmanın (kök bulma, çoklu geçiş tarama) doğruluğu için bir başlangıç noktasıdır — gerçek ephemeris entegrasyonunun yerini tutmaz.
