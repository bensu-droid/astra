# Midpointler ve Kozmobiyoloji (Midpoints & Cosmobiology)

## Tanım

Midpoint (orta nokta), iki gezegen veya nokta arasındaki zodyak üzerindeki tam orta noktadır. Bir üçüncü gezegen veya nokta bu orta noktaya kavuşum yaptığında veya onunla sert açı (kare, karşıtlık) oluşturduğunda, üç faktör arasında sembolik bir "bağlantı resmi" (midpoint picture) oluştuğu kabul edilir [M3, M5, M8].

> **Düzeltme notu (uzman denetimi, 2026-12-20)**: Önceki sürümde formül basitçe **"(A+B)/2"** olarak veriliyordu. Bu, zodyak **dairesel (0°-360°, 360°'de kendine sarılan)** bir sistem olduğu için **eksik/hatalı** bir ifadedir — düz aritmetik ortalama yalnızca iki derece arasındaki farkın 180°'den küçük olduğu "sıradan" durumlarda doğru sonucu verir; 0°/360° sınırını aşan çiftlerde yanlış sonuç üretir.
>
> **Doğru dairesel (circular) formül**: İki nokta arasında zodyak çemberi üzerinde her zaman **iki olası orta nokta** vardır — biri "kısa yay" (near/short-arc midpoint) üzerinde, diğeri bunun tam 180° karşıtı ("uzak"/far-arc midpoint). Standart pratik, **kısa yaydaki** orta noktayı almaktır:
> 1. `fark = |A - B|` hesaplanır; `fark > 180°` ise `fark = 360° - fark` alınır (kısa yay uzunluğu).
> 2. Ham ortalama `m = (A + B) / 2` hesaplanır.
> 3. Eğer `|A - B| > 180°` ise (yani iki nokta 0°/360° sınırını "kısa yoldan" çevreliyorsa), `m`'ye 180° eklenip sonuç 360'a göre mod alınır (`m = (m + 180) mod 360`); aksi halde `m` olduğu gibi kullanılır.
> - **Örnek (denetim raporunda verilen örnek)**: 350° ile 10° arasındaki orta nokta, düz ortalamayla yanlışlıkla (350+10)/2 = 180° çıkar; oysa doğru kısa-yay orta noktası **0° (Koç 0°)**'dir — çünkü 350° ile 10° arasındaki gerçek/kısa mesafe 20°'dir (350°→360°→10°) ve bu yayın tam ortası 0°'dir.
> - **Antipodal (tam karşıt, 180° arayla duran) özel durum**: İki nokta tam olarak 180° arayla duruyorsa (ör. 0° ve 180°), "kısa yay" tanımsızdır — iki orta nokta (90° ve 270°) matematiksel olarak eşit derecede geçerlidir; bu durumda hangisinin seçileceği yazılım/astroloğa bağlı bir kuraldır ve sabit bir evrensel standart yoktur. Composite chart modülünde (`relationships/composite_chart.md`, Co9) belirtilen aynı belirsizlik burada da geçerlidir — her iki konu da aynı matematiksel sorunu paylaşır ve bu dosyada daha önce birbirinden bağımsız/tutarsız şekilde ele alınmıştı; artık tek, ortak formülasyona bağlanmıştır.
>
> Kaynak: Dairesel açı/orta nokta matematiği standart küresel/dairesel istatistik kuralıdır (bkz. `ASTROLOGY_CALCULATION_TESTS.md` — dairesel açı ve midpoint testleri); M3/M5/M8 kaynakları midpoint kavramını tanımlar ancak dairesel hesaplamanın matematiksel detayını açıkça vermez — bu nedenle hesaplama yöntemi genel dairesel istatistik ilkesinden türetilmiştir, M3/M5/M8'den doğrudan alıntılanmamıştır.

**Örnek**: Güneş/Ay orta noktası 15° Aslan'daysa ve natal Satürn de 15° Aslan'da (veya 90-derece dial'da aynı eksende) ise, bu "Güneş/Ay = Satürn" bağlantı resmini oluşturur — kimliğin ve duygusal örüntünün (Güneş/Ay) Satürn tarafından yapılandırılması/disipline edilmesi olarak yorumlanır.

## Tarihsel Köken

### Hamburg Okulu

**Kurucu**: Alfred Witte (1878-1941), bir Alman harita mühendisi ve astrologdu. Ludwig Rudolph ve Hermann Lefeldt ile birlikte Hamburg Astroloji Okulu'nu kurdu ve midpoint araştırmalarını 1928'de *Regelwerk für Planetenbilder* adlı eserinde yayınladı.

**Trans-Neptünyen noktalar**: Hamburg Okulu, gözlemlenebilir gezegenlere ek olarak, varsayımsal/kurgusal "Trans-Neptünyen noktalar" (Cupido, Hades, Zeus, Kronos, Apollon, Admetos, Vulkanus, Poseidon gibi gerçek gök cisimlerine karşılık gelmeyen semboller) kullanır. Bu yaklaşım "Uranian Astroloji" olarak da bilinir [M1, M4, M10].

### Ebertin ve Kozmobiyoloji

**Kurucu**: Reinhold Ebertin (1901-1988), Witte'nin Hamburg Okulu geleneğinde yetişmiş bir öğrencisiydi, ancak bazı konularda okulla keskin görüş ayrılıkları yaşayıp kendi hareketini — **Kozmobiyoloji** (Cosmobiology) — kurdu.

**Temel ayrılık noktası**: Kozmobiyoloji, Hamburg Okulu'nun kullandığı varsayımsal Trans-Neptünyen noktaları **reddeder**; yalnızca gerçek, gözlemlenebilir gök cisimlerini kullanır. Bu, iki okul arasındaki temel ayrım noktasıdır.

**Temel eser**: Ebertin'in 1940'ta Almanya'da yayınlanan temel eseri (*The Combination of Stellar Influences*, ilk başlığıyla "The 90° Dial in Practice"), kozmobiyolojinin temel ders kitabı olarak kabul edilir.

**Terminoloji notu**: "Kozmobiyoloji" terimi aslında Ebertin'den önce, Avusturyalı astrolog/teosofist Friedrich Wehofer (Friedrich Feerhow takma adıyla) tarafından 1914 tarihli *Medical Astrology* adlı eserinde kullanılmıştır; Ebertin terimi benimseyip kendi sistemine uyarlamıştır [M1, M2, M6, M7, M9, M11].

**Tarihsel bağlam notu (tek kaynaklı, ihtiyatla değerlendirilmeli)**: Hamburg Okulu'nun rejim karşıtı astrologları Üçüncü Reich döneminde enterne edilmiş, kitapları ve yayınları yasaklanmıştır; bu dönemde Ebertin araştırmalarına devam edebilmiştir. Bu bilgi doğrulanmamış bir Wikipedia notuna dayanmaktadır.

## 90 Derece Dial

360 derecelik zodyağı 90 derecelik bir çembere "katlayarak" sıkıştıran özel bir görsel araçtır. Bu sıkıştırma sayesinde kavuşum, kare ve karşıtlık gibi "sert açılar" dial üzerinde aynı noktada görünür hale gelir, bu da orta nokta temaslarını görsel olarak anında fark edilir kılar.

Ebertin, sert açıların (kavuşum, kare, karşıtlık) yorumlama açısından en güvenilir/belirgin açı türleri olduğunu bulmuş ve dial sistemini bu nedenle tercih etmiştir; yumuşak açılar (sextile, trine) kozmobiyolojide çok daha az vurgulanır.

**Uranian astroloji ile karşılaştırma**: Uranian astroloji hem 90 derece dial'ı hem tam zodyağı gösteren 360 derece dial'ı hem de yarı-kare ilişkileri ortaya çıkaran 45 derece dial'ı kullanır; Kozmobiyoloji esas olarak yalnızca 90 derece dial'a odaklanır [M5, M6, M7].

## Geleneksel Astrolojiden Metodolojik Ayrılma

Kozmobiyoloji, geleneksel/modern astrolojinin temel yorumlama araçları olan burçlar, evler, açılar ve dignity sistemini büyük ölçüde bir kenara bırakır; bunun yerine orta noktalar, 90 derece dial ve Solar Arc Directions (bkz. `solar_arc_directions.md`) üzerine odaklanan farklı bir metodolojik yaklaşım benimser [M6].

## Pratik Araçlar

- **Midpoint tree sort**: Modern astroloji yazılımlarının çoğu, bir gezegenin hangi orta nokta kombinasyonlarına değdiğini sıralı bir liste olarak gösterebilir; bu 90 derece dial'a bir alternatiftir.
- **Önerilen orb**: Orta nokta temasları için 1° ile 1.5° arasında dar bir orb standart olarak önerilir — Açılar modülünde belirtilen ana gezegen açılarına göre çok daha dar [M8].

## Kaynakça

M1–M11 — bkz. `advanced_kaynakca.md` için tam bibliyografya.
