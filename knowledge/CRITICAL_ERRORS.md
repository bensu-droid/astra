# CRITICAL_ERRORS.md — Tespit Edilen Kritik Hatalar ve Düzeltmeleri

Uzman denetimi, 2026-12-20. Bu rapor, denetim talebinde ("ASTROLOGY AI KNOWLEDGE ENGINE – Uzman Denetim Geri Bildirimi") listelenen 5 kritik hata adayının **her biri gerçek dosya içeriği okunarak tek tek doğrulanmış**, gerçekten hatalı bulunanlar **düzeltilmiş**, daha önce (2026-12-18 tarihli ayrı bir denetimde) zaten düzeltilmiş olanlar ise **"zaten düzeltilmiş" olarak işaretlenmiştir**. Hiçbir hata, kaynak dosyalar okunmadan "doğru" varsayılıp körlemesine düzeltilmemiştir.

---

## 1. Sect hesaplaması — ✅ GERÇEK HATA BULUNDU VE DÜZELTİLDİ

**Dosyalar**: `traditional/sect.md`, `traditional/sect.json`

**Önceki (hatalı) durum**: Harita sect'i (gündüz/gece) "Güneş'in **Whole Sign ev numarasına** (7-12 → gündüz, 1-6 → gece) bakılarak" belirleniyordu.

**Sorun**: Bu bir yaklaşıklıktır, kesin yöntem değildir. Whole Sign sisteminde bir ev, Yükselen'in **tam derecesi** değil, **tüm burcu** esas alınarak tanımlanır. Bu nedenle Yükselen'in veya Alçalan'ın bulunduğu burcun başındaki/sonundaki derecelerde, gerçek ufuk çizgisi (Yükselen'in tam derecesi) ile burç sınırı çakışmaz ve yanlış sect ataması oluşabilir.

**Sayısal kanıt** (bkz. `ASTROLOGY_CALCULATION_TESTS.md`, Test 3): Yükselen 2° Koç iken, Güneş 1° Terazi'de (181°) olan bir harita — Whole Sign'a göre Güneş 7. evde ("gündüz" sayılır), ama gerçek Alçalan derecesi (182°) henüz geçilmediği için Güneş **aslında hâlâ ufkun altındadır (gece)**. İki yöntem bu örnekte **farklı sonuç verir** — hata doğrulanmıştır.

**Düzeltme**: Doğru yöntem olarak "Güneş'in gerçek astronomik ufka göre irtifası (veya eşdeğer olarak, Yükselen'in TAM DERECESİ esas alınarak üst/alt yarı)" tanımlanmış, Whole Sign ev numarasının yalnızca pratik bir **kısayol/yaklaşıklık** olduğu ve kesin yöntem olarak sunulmaması gerektiği açıkça not edilmiştir. Eski bilgi, yeni bilgi, düzeltme nedeni ve kaynak `sect.json`'da `correction_log` alanında ayrı ayrı kayıt altına alınmıştır (silinmemiş, üzerine yazılmamıştır).

---

## 2. Retro geçişleri (üçleme kuralı) — ✅ GERÇEK HATA BULUNDU VE DÜZELTİLDİ

**Dosyalar**: `transits/transit_temelleri.md`, `transits/transit_fundamentals.json`

**Önceki (hatalı) durum**: "Bir gezegen retro harekete geçtiğinde, zodyak üzerinde belirli bir bölgeyi en az 3 kez geçer — **bu nedenle o bölgedeki bir natal nokta aynı transit açısını üç kez alır**" — bu, **koşulsuz/evrensel bir kural** olarak sunuluyordu.

**Sorun**: Üçleme yalnızca natal hedef derece, gezegenin retro hareketle fiilen geri gittiği dar boylam aralığının **içinde** kalıyorsa gerçekleşir. Bu aralığın dışındaki bir natal nokta için geçiş yalnızca **bir kez** (tek, direkt) olur — hiçbir zaman "her natal nokta otomatik olarak 3 kez" değildir.

**Sayısal kanıt** (bkz. `ASTROLOGY_CALCULATION_TESTS.md`, Test 4): Retro aralığı [1°, 15°] olan bir gezegen için natal hedef 8° ise → 3 geçiş; natal hedef 20° ise (aralık dışı) → yalnızca 1 geçiş.

**Düzeltme**: Bölüm "koşullu üçleme" mantığıyla yeniden yazıldı — natal hedef derecenin retro döngüsünün kapsadığı aralığın içinde mi dışında mı olduğunun **matematiksel olarak hesaplanması gerektiği** eklendi. Gerçekleşen kesin geçiş sayısının hesaplanmasının gerekliliği not edildi. Eski/yeni bilgi ve düzeltme nedeni hem `.md` hem `.json` dosyasında (`correction_log` alanı) ayrı ayrı kayıt altına alınmıştır.

---

## 3. Midpoint hesaplaması — ✅ GERÇEK HATA BULUNDU VE DÜZELTİLDİ

**Dosya**: `advanced/midpoints_cosmobiology.md`, `advanced/midpoints_cosmobiology.json`

**Önceki (hatalı) durum**: Formül yalnızca **"A ve B'nin orta noktası = (A+B)/2"** (düz aritmetik ortalama) olarak veriliyordu — dairesel (0°-360°) sarma durumu ele alınmıyordu.

**Not**: Aynı proje içindeki `relationships/composite_chart.md` dosyası bu sorunu **zaten doğru** biçimde ele alıyordu (kısa yay/uzun yay belirsizliği açıkça belgelenmişti) — yani proje içinde **iki farklı dosya aynı matematiksel konuyu tutarsız biçimde** ele alıyordu. Bu da denetim talebinin 2. maddesindeki ("aynı bilgi farklı dosyalarda farklı yazılmamalı") ilkesine aykırıydı.

**Sayısal kanıt** (bkz. `ASTROLOGY_CALCULATION_TESTS.md`, Test 2): 350° ve 10° için düz ortalama yanlışlıkla **180°** verir; doğru (kısa yay) orta nokta **0°**'dir.

**Düzeltme**: Dairesel formül (`fark=|A-B|; fark>180 ise fark=360-fark; m=(A+B)/2; |A-B|>180 ise m=(m+180) mod 360`) eklendi, 350°/10° örneği gösterildi, antipodal (180° arayla duran) özel durumun matematiksel olarak tanımsız/çift-çözümlü olduğu belirtildi ve `composite_chart.md` ile **çapraz referanslandı** (iki dosya artık aynı ortak formülasyona bağlı). Eski/yeni bilgi `midpoints_cosmobiology.json`'da `correction_log` alanında kayıtlıdır.

---

## 4. Merkür dignity bilgisi — ☑️ ZATEN DÜZELTİLMİŞ (önceki denetim, 2026-12-18)

**Dosyalar**: `planets/merkur.md`, `signs/kova.md`, `signs/akrep.md`, `signs/basak.md`, `signs/balik.md`

**Bulgu**: Bu projede 2026-12-18 tarihinde ayrı bir uzman denetimi (`planets/gezegenler_uzman_denetim_raporu.md`, `signs/burclar_uzman_denetim_raporu.md`) zaten yapılmış ve bu konuyu ele almıştır:
- Merkür'ün yücelmesi **Başak**'tır (doğru, Ptolemy *Tetrabiblos* I.19 kaynaklı), düşüşü **Balık**'tır — mevcut dosyalarda bu şekilde doğru yazılıdır.
- "Merkür Kova'da yücelmede" iddiası araştırılmış, **doğrulanamamış** bulunmuş ve dosyadan **açık bir düzeltme notuyla** (eski iddia, red gerekçesi, kaynak) kaldırılmıştır (`merkur.md` §5).
- Domicile (İkizler/Başak) / exaltation (Başak) / detriment (Yay/Balık) / fall (Balık) açıkça ayrı ayrı tanımlanmıştır; triplicity/term/face ile essential dignity (domicile/exalt/detri/fall) karıştırılmamıştır.
- "Merkür Akrep'te düşüşte" gibi bir iddiaya mevcut dosyalarda **rastlanmamıştır** — bu denetim talebinde örnek olarak verilen hata, bu bilgi bankasının güncel sürümünde mevcut değildir.

**Sonuç**: Bu madde için ek bir düzeltme **yapılmamıştır** çünkü dosyalar zaten doğru ve kaynaklıdır. Doğrulama `ASTROLOGY_CALCULATION_TESTS.md` Test 10'da ayrıca otomatik test edilmiştir (12/12 geçti).

---

## 5. Modern ve geleneksel sistemlerin (doğal ev vs. formal dignity) karıştırılması — ☑️ ZATEN AYRIŞTIRILMIŞ

**Dosya**: `houses/houses_rules.json`, `houses/1_ev.md`

**Bulgu**: `houses_rules.json` içinde her ev kaydı üç ayrı alanla modellenmiştir: `natural_ruler_traditional/modern` (doğal burç/yönetici — essential dignity DEĞİL), `hellenistic_name.joy_planet` (Planetary Joys — ayrı, Helenistik bir doktrin) ve `dispositor_note` (gerçek natal ev yöneticiliği — Yükselen burcuna bağlı, haritaya özgü). `houses_rules.json` §126'da bu doğal-ev/burç çerçevesinin **"essential dignity veya angularity gibi hesaplamaya dayalı bir sistem DEĞİL, popüler/pedagojik bir basitleştirme"** olduğu zaten açıkça yazılıdır. `1_ev.md` §(dispositor) ayrıca doğal ev yöneticisi ile natal harita yöneticisinin karıştırılmaması gerektiğini vurgular.

**Sonuç**: Bu madde için de ek bir düzeltme **yapılmamıştır** çünkü ayrım zaten net biçimde yapılmış ve kaynaklanmıştır.

---

## Özet Tablo

| # | Konu | Durum | Dosya(lar) |
|---|---|---|---|
| 1 | Sect hesaplaması (whole-sign yaklaşıklığı) | ✅ Gerçek hata — düzeltildi | `traditional/sect.md`, `sect.json` |
| 2 | Retro üçleme (koşulsuz kural) | ✅ Gerçek hata — düzeltildi | `transits/transit_temelleri.md`, `transit_fundamentals.json` |
| 3 | Midpoint formülü (dairesel sarma) | ✅ Gerçek hata — düzeltildi | `advanced/midpoints_cosmobiology.md/json`, çapraz referans: `relationships/composite_chart.md` |
| 4 | Merkür dignity | ☑️ Zaten düzeltilmiş (2026-12-18) | `planets/merkur.md`, `signs/*` |
| 5 | Doğal ev / formal dignity karışıklığı | ☑️ Zaten ayrıştırılmış | `houses/houses_rules.json`, `1_ev.md` |

---

## Ek: İkinci Denetim Güncellemesi (2026-12-21) — Test Metodolojisinin Derinleştirilmesi

Kullanıcı, ilk test paketinin (`calc_tests.py`) 3 konuda yetersiz kaldığını belirtti; her biri incelendi ve **haklı bulundu**:

1. **Sect testi** (`sect_by_true_horizon` fonksiyonu) gerçek bir ufuk/irtifa hesabı DEĞİLDİ — yalnızca "Yükselen boylamından itibaren 180°" gibi kaba bir bölme yapıyordu. **Düzeltildi**: Tam küresel astronomi (UTC → GMST → LST, ekliptik→ekvatoral dönüşüm, saat açısı, standart irtifa formülü) `calc_tests_v2.py`'ye eklendi; `sect.md`/`sect.json`'a da aynı formül ve refraksiyon/sınır-durum kararı (geometrik ufuk tercihi, ~5 dakikalık görünür-ufuk farkı) belgelendi.
2. **Transit testleri** yalnızca kavuşum (0°) için düz lineer enterpolasyon kullanıyordu. **Düzeltildi**: 5 majör açı ayrı ayrı, 0°/360° sınırını aşan durumlar, değişken hızlı (sinüzoidal + retrograde içeren) bir pozisyon modeli ve applying/separating ayrımı artık tarama+bisection tabanlı kök bulmayla test ediliyor.
3. **Retro testleri** yalnızca "natal derece aralık içinde mi" statik kontrolü yapıyordu. **Düzeltildi**: Gerçek (ileri→retro istasyon→retro→direkt istasyon→ileri) bir hareket eğrisi üzerinde TÜM sıfır geçişleri taranarak bulunuyor; 360°/0° sınırını aşan döngü de ayrıca test edildi.
4. **Solar Return testi** yalnızca sabit hızlı bir "toy" (kendi kendini doğrulayan) fonksiyona karşı test ediliyordu — bu astronomik doğrulama sayılmazdı. **Kısmen düzeltildi**: Artık bağımsız, yayınlanmış bir algoritmaya (Meeus düşük-hassasiyet Güneş konumu) karşı test ediliyor — ancak bu ortamda JPL/Swiss Ephemeris dosyalarına ağ erişimi mümkün olmadığından (agent-proxy 403), **tam astronomik hassasiyette bir doğrulama hâlâ yapılamamaktadır**. Bu açıkça belirtilmiştir, gizlenmemiştir (bkz. `KNOWLEDGE_BASE_READINESS.md`, Soru B eki).
5. **Test raporu** artık 4 kategoriye (matematiksel birim / astrolojik kural / astronomik doğrulama / yazılım entegrasyon) ayrılmıştır; bir kategoride geçmek diğerinde geçmek anlamına gelmez. Bu ayrım ilk turda yoktu.

Ayrıntılı sonuçlar: `ASTROLOGY_CALCULATION_TESTS.md` (ikinci denetim bölümü).
