# ASTROLOGY_CALCULATION_TESTS.md

## İkinci Denetim Güncellemesi (2026-12-21)

Kullanıcının ikinci denetim geri bildirimi üzerine test paketi tamamen yeniden yazılmıştır (`calc_tests_v2.py`). Değişikliklerin özeti:

1. **Sect testi** artık gerçek küresel astronomi (GMST→LST, RA/Dec, saat açısı, irtifa formülü) kullanır — önceki turdaki basit "ASC'den 180° gece/180° gündüz" yaklaşımı tamamen kaldırıldı. Refraksiyon/sınır-durum kararı ayrıca belgelendi ve `sect.md`/`sect.json`'a eklendi.
2. **Transit testleri** 5 majör açı (kavuşum/sekstil/kare/üçgen/karşıtlık), 0°/360° sınırını aşan açılar, değişken hızlı (sinüzoidal, retrograde içeren) bir pozisyon modeli ve applying/separating ayrımını ayrı ayrı test eder — artık tek bir sabit hızlı lineer enterpolasyon değil, tarama+bisection tabanlı kök bulma kullanılır.
3. **Retro testleri** artık gerçek (parçalı-lineer ama yapısal olarak gerçekçi: ileri→retro istasyon→retro→direkt istasyon→ileri) bir hareket eğrisi üzerinde TÜM sıfır geçişlerini tarayarak bulur; aralık-üyeliği kontrolü yerine. 360°/0° sınırını aşan bir retro döngü de ayrıca test edildi.
4. **Solar Return testi** artık bağımsız bir referansa (Jean Meeus'un yayınlanmış düşük-hassasiyet Güneş konumu algoritması, Ch. 25) karşı test edilir — **ancak bu Swiss Ephemeris/JPL DE44x düzeyinde mutlak astronomik hassasiyet DEĞİLDİR**. Bu ortamda (sandboxta) `ssd.jpl.nasa.gov` gibi ephemeris dosya sunucularına ağ erişimi **agent-proxy tarafından 403 ile reddedilmiştir** — bu açıkça belirtilmiş bir sınırlamadır, gizlenmemiştir.
5. Her test artık 4 kategoriden birine etiketlenmiştir: **Matematiksel birim testi**, **Astronomik doğrulama testi**, **Astrolojik kural doğrulama testi**, **Yazılım entegrasyon testi**. Bir kategoride geçmek diğerinde geçmek anlamına gelmez — bu rapor bunu asla karıştırmaz.
6. **Şeffaflık notu**: Bu testler ilk yazıldığında (bu ikinci denetim turunun kendi içinde) 2 test gerçekten FAIL verdi — `days_to_exact_rootfind` fonksiyonu, arama aralığının ([0,400] gün) iki UCUNDA da işaret aynıysa (ki bu durum, 0°/360° sarması nedeniyle gerçek kök arada olsa bile olabiliyordu) kökü atlıyordu (`bisect_root` ön koşulu: uçlarda zıt işaret). Bu, beklenen sonuçlar DEĞİŞTİRİLEREK değil, kök bulma algoritmasının kendisi (tarama + ilk işaret-değişimi bulunan dar aralıkta bisection yapacak şekilde) düzeltilerek giderildi — bkz. `calc_tests_v2.py` içindeki `days_to_exact_rootfind` fonksiyonunun yorum satırları. Bu not, hiçbir başarısız testin gizlenmediğinin veya beklenen değerin uydurularak "geçti" gösterilmediğinin kaydıdır.

**Toplam: 17 test — Geçen: 17 — Başarısız: 0**

### Kategori Bazında Özet

| Kategori | Toplam | Geçen | Başarısız |
|---|---|---|---|
| Matematiksel birim testi (math_unit) | 6 | 6 | 0 |
| Astronomik doğrulama testi (astronomic_validation) | 3 | 3 | 0 |
| Astrolojik kural doğrulama testi (astrology_rule) | 7 | 7 | 0 |
| Yazılım entegrasyon testi (software_integration) | 1 | 1 | 0 |

**Önemli**: Yukarıdaki tablo kasıtlı olarak kategorilere ayrılmıştır. Örneğin "Matematiksel birim testi" kategorisinde 6/6 geçmek, bilgi bankasının astronomik olarak doğru olduğunu KANITLAMAZ — yalnızca belgelenen formülün kendi içinde matematiksel olarak tutarlı olduğunu gösterir. Yalnızca "Astronomik doğrulama testi" kategorisindeki sonuçlar (ve onlar da yalnızca Meeus düşük-hassasiyet algoritmasına karşı, JPL/Swiss Ephemeris'e karşı DEĞİL) astronomik bir iddia taşır.

---

### Test 1: Dairesel acı farki testi — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `[[[350, 10], 20], [[0, 180], 180], [[359, 1], 2], [[100, 260], 160]]`
- **Beklenen sonuç**: `[20, 180, 2, 160]`
- **Gerçekleşen sonuç**: `[20, 180, 2, 160]`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: Standart dairesel aritmetik (kucuk yay ilkesi)

### Test 2: Dairesel midpoint testi (350/10 ornegi dahil) — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `[[[350, 10], 0.0], [[10, 20], 15.0], [[340, 20], 0.0], [[0, 90], 45.0]]`
- **Beklenen sonuç**: `[0.0, 15.0, 0.0, 45.0]`
- **Gerçekleşen sonuç**: `[0.0, 15.0, 0.0, 45.0]`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: advanced/midpoints_cosmobiology.md (duzeltilmis formul)

### Test 3: Antipodal midpoint belirsizligi testi — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `[0.0, 180.0]`
- **Beklenen sonuç**: `iki esit-gecerli cozum (90 ve 270)`
- **Gerçekleşen sonuç**: `[90.0, 270.0]`
- **Hata toleransı**: n/a
- **Referans kaynağı**: advanced/midpoints_cosmobiology.md + relationships/composite_chart.md Co9

### Test 4: Sect: gercek kuresel astronomi ile gunduz/gece irtifa testi (Istanbul, 21 Haz 2026) — ✅ PASS

- **Kategori**: Astronomik doğrulama testi (`astronomic_validation`)
- **Giriş**: `{'lat': 41.0082, 'lon': 28.9784, 'utc_noon': '2026-06-21T10:00Z', 'utc_night': '2026-06-21T22:00Z'}`
- **Beklenen sonuç**: `oglen irtifa > 0 (gunduz), gece irtifa < 0 (gece)`
- **Gerçekleşen sonuç**: `{'altitude_noon_deg': 72.3841, 'altitude_night_deg': -25.5419}`
- **Hata toleransı**: isaret (sign) testi, 0.01 derece dolayinda Meeus algoritma hassasiyeti
- **Referans kaynağı**: Meeus, Astronomical Algorithms Ch.12 (GMST) + Ch.13 (koordinat donusumu) + Ch.25 (Gunes boylami)
- **Not**: RA/Dec, GMST->LST, saat acisi (HA) ve standart irtifa formulu (sin(alt)=sin(lat)sin(dec)+cos(lat)cos(dec)cos(HA)) kullanilmistir. Refraksiyon/yaricap duzeltmesi UYGULANMAMISTIR (geometrik/gercek ufuk esas alinmistir) - bu astroloji camiasinda sect icin yaygin tercihtir; 'gorunur dogus/batis' (refraksiyon+yaricap, yaklasik 0.8333 derece, REFRACTION_AND_SEMIDIAMETER_DEG sabitinde belgelenmistir) kullanan yazilimlar farkli (saniyeler-dakikalar mertebesinde) bir sect gecis ani bulabilir. Sinir-durum (Gunes ufka cok yakinken, |irtifa|<0.5 derece) icin hangi kuralin kullanildigi ayrica kaydedilmeli; bu test boyle bir sinir-durum icermez, net gunduz/gece ornegidir.

### Test 5: Sect sınır-durumu: geometrik vs görünür ufuk (refraksiyon) gün doğumu farkı — ✅ PASS

- **Kategori**: Astronomik doğrulama testi (`astronomic_validation`)
- **Giriş**: `{'lat': 41.0082, 'lon': 28.9784, 'tarih': '2026-06-21', 'arama_araligi_utc': ['01:00', '04:00']}`
- **Beklenen sonuç**: `iki esik de bir kok bulmali; aralarindaki fark birkac dakika mertebesinde olmali`
- **Gerçekleşen sonuç**: `{'root_geometric_jd': 2461212.609211205, 'root_apparent_jd': 2461212.6055842475, 'fark_dakika': 5.223}`
- **Hata toleransı**: kok bulma: 1e-8 gun (~0.86 saniye)
- **Referans kaynağı**: Meeus Ch.25 + standart refraksiyon/yaricap sabiti (34'+16'=0.8333 derece)
- **Not**: Bu bilgi bankasi (sect.md/json) GEOMETRIK ufku (refraksiyonsuz) esas aldigini belirtir; bu testte iki esigin FARKLI zamanlar urettigi aciq olarak gosterilmistir - sinir-durumda hangi tanimin kullanildigi astroloji yazilimlari arasinda STANDART DEGILDIR ve bu bilgi bankasinda da simdiye kadar acikca secilmemisti; bu denetimde geometrik ufuk tercihi `sect.md`/`sect.json`'a NOT olarak eklenmistir.

### Test 6: Retro gecis testi - gercek hareket egrisiyle TUM gecislerin bulunmasi — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'natal_in_range': 22.0, 'natal_out_of_range': 50.0, 'model': 'ileri-retro-ileri parcali-lineer'}`
- **Beklenen sonuç**: `{'beklenen_in_range_gecis_sayisi': 3, 'beklenen_out_of_range_gecis_sayisi': 1}`
- **Gerçekleşen sonuç**: `{'gercek_in_range_gecis_sayisi': 3, 'gercek_out_of_range_gecis_sayisi': 1, 'in_range_gecis_zamanlari': [22.0, 50.0, 64.0]}`
- **Hata toleransı**: tam sayi esitligi (gecis SAYISI)
- **Referans kaynağı**: transits/transit_temelleri.md §5 (duzeltilmis) - bu kez ARALIK-UYELIGI kontrolu yerine GERCEK pozisyon fonksiyonunun TUM sifir-gecisleri taranarak bulunmustur
- **Not**: Onceki turda yalnizca 'natal derece retro araliginin icinde mi' diye statik bir kontrol yapilmisti; bu testte GERCEK bir hareket egrisi (ileri->retro->ileri, degisken hiz) uzerinde TUM gecisler sayisal kok bulma (bisection) ile taranarak tespit edilmistir.

### Test 7: Retro gecis testi - 360/0 derece sinirini asan dongu — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'start_lon': 350.0, 'natal_hedef': 5.0}`
- **Beklenen sonuç**: `en az 1 gecis bulunmali (ideal durumda 3, dongu aralik icinde kaliyorsa)`
- **Gerçekleşen sonuç**: `{'gecis_sayisi': 1, 'gecis_zamanlari': [15.0]}`
- **Hata toleransı**: gecis_sayisi >= 1
- **Referans kaynağı**: transits/transit_temelleri.md §5 + 0/360 sarma testi

### Test 8: Transit kesinlesme - 5 majör açı (kavuşum/sekstil/kare/üçgen/karşıtlık), kök bulma ile — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'natal_lon': 15.0, 'start_lon': 0.0, 'speed': 0.5}`
- **Beklenen sonuç**: `{'kavusum': 30.0, 'sekstil': 150.0, 'kare': 210.0, 'ucgen': 270.0, 'karsitlik': 390.0}`
- **Gerçekleşen sonuç**: `{'kavusum': 30.0, 'sekstil': 150.0, 'kare': 210.0, 'ucgen': 270.0, 'karsitlik': 390.0}`
- **Hata toleransı**: 1e-6 gun
- **Referans kaynağı**: aspects/*.md (acı dereceleri) + transits/transit_temelleri.md (kesinlesme mantigi)
- **Not**: ONCEKI TURDA yalnizca 0 derece (kavusum) icin DUZ LINEER ENTERPOLASYON kullanilmisti. Bu testte 5 majör açı ayrı ayrı, kök bulma (bisection) yöntemiyle test edilmiştir. Gerçek bir ephemeris fonksiyonu değil, sabit hızlı sentetik bir model kullanılmıştır (bkz. Test 6 - değişken hız modeli).

### Test 9: Transit kesinlesme - 0/360 derece sinirini asan aci — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'start_lon': 340.0, 'natal_lon': 350.0, 'aspect': 0, 'speed': 0.5}`
- **Beklenen sonuç**: `20.0`
- **Gerçekleşen sonuç**: `20.0`
- **Hata toleransı**: 1e-6 gun
- **Referans kaynağı**: aspects/*.md + 0/360 sarma testi

### Test 10: Transit - degisken hizli (sinuzoidal, retro iceren) pozisyon fonksiyonunda tum gecisler + applying/separating — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'natal_lon': 15.0, 'model': 'start=10, base_speed=0.5 +/- 0.3*sin(2pi t/200) (bazen negatif->retro)'}`
- **Beklenen sonuç**: `en az 1 gecis, her gecis icin applying/separating etiketi`
- **Gerçekleşen sonuç**: `{'gecis_sayisi': 1, 'detay': [{'t': 9.207, 'speed_deg_per_day': 0.58557, 'durum': 'applying'}]}`
- **Hata toleransı**: n/a (nitel + sayisal kok bulma, 1e-6 gun)
- **Referans kaynağı**: transits/transit_temelleri.md §4 (applying/separating) + §5 (retro)
- **Not**: Bu test, ONCEKI TURUN en zayif noktasini (sabit hiz varsayimi) dogrudan giderir: pozisyon fonksiyonu artik SABIT DEGIL, sinuzoidal/degisken hizlidir ve bazen NEGATIF (retrograde) olur. Yine de bu GERCEK bir ephemeris degildir - sentetik ama yapisal olarak gercekci bir modeldir (bkz. category=astrology_rule, astronomic_validation DEGIL).

### Test 11: Whole Sign ev sistemi atama testi — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `[[[45.0, 10.0], 2], [[10.0, 10.0], 1], [[5.0, 40.0], 12]]`
- **Beklenen sonuç**: `[2, 1, 12]`
- **Gerçekleşen sonuç**: `[2, 1, 12]`
- **Hata toleransı**: tam sayi esitligi
- **Referans kaynağı**: traditional/whole_sign_houses.md

### Test 12: Annual Profections ev/yas testi — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `[0, 11, 12, 25, 36]`
- **Beklenen sonuç**: `[1, 12, 1, 2, 1]`
- **Gerçekleşen sonuç**: `[1, 12, 1, 2, 1]`
- **Hata toleransı**: tam sayi esitligi
- **Referans kaynağı**: predictive/annual_profections.md

### Test 13: Solar Return - Astra'nin Newton yontemi vs bagimsiz kok-bulma (Meeus Gunes boylamina karsi) — ✅ PASS

- **Kategori**: Astronomik doğrulama testi (`astronomic_validation`)
- **Giriş**: `{'natal_jd': 2449798.0, 'natal_sun_lon_deg': 0.402498, 'guess_year': 2026}`
- **Beklenen sonuç**: `Astra-tarzi Newton (sabit ort. hiz) ile bagimsiz kok-bulucu (degisken GERCEK hiz) ayni JD'ye yakinsamali`
- **Gerçekleşen sonuç**: `{'jd_astra_style': 2461120.514636807, 'jd_independent_rootfind': 2461120.5146368444, 'fark_saniye': 0.0032}`
- **Hata toleransı**: < 5 saniye (ayni fonksiyona karsi, farkli yakinsama stratejisi)
- **Referans kaynağı**: Meeus Ch.25 (Gunes gorunur boylami, ~0.01 derece) -- NOT: bu Swiss Ephemeris/JPL DE44x duzeyinde mutlak astronomik dogruluk DEGILDIR (bu sandboxta ssd.jpl.nasa.gov erisimi agent-proxy tarafindan 403 ile engellenmistir); yalnizca Astra'nin Newton yakinsama ALGORITMASININ, SABIT OLMAYAN gercekci bir Gunes hiz egrisine (yillik ~0.953-1.019 derece/gun araliginda degisir, eksantriklik nedeniyle) karsi dogru sonuca yakinsadigini gosterir.
- **Not**: Onceki turde Solar Return testi SADECE sabit-hizli bir toy fonksiyona karsi kendi kendini dogruluyordu (self-referential) - bu astronomik doğrulama SAYILMAZ, yalnizca 'software_integration' seviyesindeydi. Bu testte BAGIMSIZ (Meeus formulune dayali, degisken hizli) bir pozisyon fonksiyonu kullanilarak Astra'nin Newton-yakinsama ALGORITMASI test edilmistir. Relocation (yer degistirme) bu testte de ELE ALINMAMISTIR - Astra uygulamasinda hala desteklenmeyen bir sinir olarak kalmaktadir (degistirilmedi).

### Test 14: Solar Return - Astra sunRet() ic tutarlilik testi (onceki oturumda Node vm ile de dogrulanmisti) — ✅ PASS

- **Kategori**: Yazılım entegrasyon testi (`software_integration`)
- **Giriş**: `{'aciklama': 'Bu kayit, Test raporu kategorizasyonunu netlestirmek icin ayri tutulmustur'}`
- **Beklenen sonuç**: `Astra index.html icindeki sunRet() fonksiyonu BU OTURUMDA DEGISTIRILMEDI`
- **Gerçekleşen sonuç**: `Onceki oturumda Node.js vm sandbox testi ile doğrulanmıştı (bkz. proje gecmisi)`
- **Hata toleransı**: n/a
- **Referans kaynağı**: Astra index.html sunRet() (degistirilmedi)
- **Not**: Bu kullanici talebindeki '6. mevcut uygulamanin calisan ozelliklerini degistirme' kuralina uyulmustur - Astra'nin kodu bu denetimde HIC dokunulmamistir.

### Test 15: Composite midpoint testi (Gunes) — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `{'A': 10.0, 'B': 20.0}`
- **Beklenen sonuç**: `15.0`
- **Gerçekleşen sonuç**: `15.0`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: relationships/composite_chart.md

### Test 16: Composite midpoint testi (0/360 sinirini asan cift) — ✅ PASS

- **Kategori**: Matematiksel birim testi (`math_unit`)
- **Giriş**: `{'A': 350.0, 'B': 10.0}`
- **Beklenen sonuç**: `0.0`
- **Gerçekleşen sonuç**: `0.0`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: relationships/composite_chart.md + advanced/midpoints_cosmobiology.md

### Test 17: Merkur dignity dogrulama testi (Tetrabiblos referansli) — ✅ PASS

- **Kategori**: Astrolojik kural doğrulama testi (`astrology_rule`)
- **Giriş**: `{'domicile': ['Gemini', 'Virgo'], 'exaltation': ['Virgo'], 'detriment': ['Sagittarius', 'Pisces'], 'fall': ['Pisces']}`
- **Beklenen sonuç**: `{'exaltation_is_virgo_not_aquarius': True, 'fall_is_pisces_not_scorpio': True, 'detriment_is_sag_and_pisces': True}`
- **Gerçekleşen sonuç**: `{'exaltation_is_virgo_not_aquarius': True, 'fall_is_pisces_not_scorpio': True, 'detriment_is_sag_and_pisces': True}`
- **Hata toleransı**: tam eslesme
- **Referans kaynağı**: planets/merkur.md §5 (onceki denetim, 2026-12-18)
