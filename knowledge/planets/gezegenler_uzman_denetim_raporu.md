# Gezegenler Modülü — Uzman Seviyesi Denetim Raporu

**Denetim tarihi**: 2026-12-18
**Denetlenen dosyalar**: 10 gezegen Markdown dosyası (gunes.md → pluton.md) + planets_rules.json
**Yedek konumu**: `/knowledge-base/planets_backup_original_20261218/` (denetim öncesi orijinal dosyalar)

---

## 1. Tespit Edilen ve Düzeltilen Teknik Hatalar

### 1.1 Satürn'ün Sect Sınıflandırması — KRİTİK HATA, DÜZELTİLDİ

**Hata**: Önceki sürümde Satürn'ün sect'i (gündüz/gece kategorisi) hem Markdown dosyasında hem JSON'da **"nocturnal" (gece)** olarak işaretlenmişti.

**Doğru bilgi**: Satürn, Güneş ve Jüpiter ile birlikte **gündüz (diurnal)** üçlüsünün üyesidir. Bu, astroloji camiasında tartışmasız, çok sayıda bağımsız kaynakla doğrulanmıştır (Wikipedia "Astrology of Sect"; Kerykeion.net; Kepler College ders notları, Chris Brennan'a atıfla).

**Neden önemli**: Sect, Helenistik/geleneksel astrolojinin temel yapı taşlarından biridir ve bir gezegenin "hangi takımda" olduğunu belirler (Güneş'in liderliğindeki gündüz takımı: Güneş, Jüpiter, Satürn; Ay'ın liderliğindeki gece takımı: Ay, Venüs, Mars). Bu hata, sect'e dayalı her türlü ileri teknik (ör. hangi "zararlı" gezegenin daha az zararlı sayılacağı, gündüz/gece haritalarında farklı yorumlama kuralları) için yanlış sonuçlara yol açardı.

**Durum**: Düzeltildi — hem `gunes.md`'deki tabloda hem `planets_rules.json`'da `sect.category: "diurnal"` olarak güncellendi, ayrıca dosya içinde açık bir "düzeltme notu" eklendi.

### 1.2 Güneş'in Doğal Ev Tutarsızlığı — DÜZELTİLDİ

**Hata**: `gunes.md` dosyasında "Doğal ev: 5. ev" yazarken, `planets_rules.json` dosyasında `natural_house: 1` olarak kodlanmıştı. Bu iki değer birbiriyle çelişiyordu ve "1" değerinin hiçbir astrolojik sistemde (ne modern doğal ev sisteminde ne de Helenistik planetary joy sisteminde) bir dayanağı yoktu.

**Doğru bilgi**: Güneş'in modern doğal evi **5. ev**dir (Aslan burcunun yöneticiliği üzerinden). Güneş'in Helenistik "gezegen sevinci" (planetary joy) ise **9. ev**dir — bu tamamen ayrı bir sistemdir (bkz. §2).

**Durum**: Düzeltildi — JSON'daki `natural_house` alanı `[5]` olarak güncellendi ve ayrıca `planetary_joy: 9` alanı eklenerek iki sistem birbirinden ayrıştırıldı.

### 1.3 Diğer Gezegenlerin Doğal Ev / Joy Karışıklığı

Aynı kavramsal karışıklık (doğal ev vs. planetary joy) incelemede tüm 10 gezegen dosyasında potansiyel bir risk olarak tespit edildi, çünkü önceki sürüm bu iki sistemi hiç ayırt etmiyordu. Önlem olarak **tüm 10 dosyaya** ayrı bir "Geleneksel Gezegen Sevinci (Planetary Joy)" bölümü eklendi ve teknik tablolarda iki satır net biçimde ayrıştırıldı:

| Gezegen | Doğal Ev (modern) | Planetary Joy (geleneksel) |
|---|---|---|
| Güneş | 5 | 9 |
| Ay | 4 | 3 |
| Merkür | 3, 6 | 1 |
| Venüs | 2, 7 | 5 |
| Mars | 1 (gelenekselde 1, 8) | 6 |
| Jüpiter | 9 (gelenekselde 9, 12) | 11 |
| Satürn | 10 (gelenekselde 10, 11) | 12 |
| Uranüs | 11 | Atanmamış |
| Neptün | 12 | Atanmamış |
| Plüton | 8 | Atanmamış |

### 1.4 Merkür'ün Kova'da Yücelmesi İddiası — DOĞRULANAMADI, KALDIRILDI

**Hata**: Önceki sürüm "bazı modern kaynaklara göre Merkür'ün yücelmesi Kova'dır" ifadesini bir "ekoller arası farklılık" olarak sunuyordu.

**Araştırma sonucu**: Yapılan kapsamlı kaynak taramasında bu iddia için **hiçbir güvenilir, yaygın kabul gören veya klasik kaynak bulunamadı**. Ptolemaios'un *Tetrabiblos*'u (M.S. 2. yüzyıl) dahil olmak üzere incelenen tüm birincil ve ikincil kaynaklar Merkür'ün yücelmesinin **Başak** olduğunu tutarlı biçimde belirtir. Üstelik taranan bir kaynak, Kova'yı açıkça "Merkür için yücelmesi ve düşüşü **olmayan**" burçlardan biri olarak tanımlamaktadır — yani bu iddia yalnızca desteksiz değil, bulunabilen kanıtlarla **doğrudan çelişmektedir**.

**Durum**: İddia "ekoller arası farklılık" statüsünden çıkarılıp **"doğrulanamadı, kaldırıldı"** olarak işaretlendi. `merkur.md` dosyasına bu iddianın neden ve nasıl ortaya çıkmış olabileceğine dair şeffaf bir not eklendi (muhtemelen tek bir astrologun kişisel/özgün görüşü, kaynaksız biçimde genel bilgi havuzuna karışmış olabilir).

### 1.5 Uranüs, Neptün, Plüton'un Asalet İddiaları — "EKOLLER ARASI FARKLILIK"TAN "KONSENSÜS YOK"A GÜÇLENDİRİLDİ

**Önceki durum**: Bu üç gezegen için yücelme/düşüş iddiaları tek bir alternatifle ("bazı kaynaklara göre X") sunuluyor ve "evrensel kabul görmez" notuyla yetiniliyordu.

**Araştırma sonucu**: Gerçek durum daha da belirsiz: her üç gezegen için de **birden fazla, birbiriyle çelişen öneri** mevcut ve hiçbiri için net bir çoğunluk görüşü yok:

- **Uranüs yücelmesi**: Akrep (yaygın) veya İkizler (eski/nadir kaynak) önerilir.
- **Neptün yücelmesi**: Aslan, Kova, Yengeç, Akrep gibi **dört farklı** öneri bulundu — kaynaklar arasında Kova'nın hem yücelme hem düşüş olarak anıldığı doğrudan bir çelişki bile tespit edildi.
- **Plüton yücelmesi**: Yalnızca Koç önerisi bulundu (göreceli olarak en az dağınık olan, ama yine de resmî dayanağı olmayan iddia).

**Durum**: Her üç dosyada da teknik tablo "KONSENSÜS YOK" ifadesiyle güncellendi; `planets_rules.json`'da her öneri ayrı ayrı, kaynağıyla birlikte `modern_proposals` listesinde saklandı. Sistemin bu bilgiyi kullanıcıya/RAG sorgusuna sunarken **tek bir kesin cevap vermemesi**, bunun yerine "konsensüs yok, öneriler şunlardır" demesi gerektiği açıkça belirtildi.

---

## 2. JSON Veri Yapısı Standardizasyonu

`planets_rules.json` dosyası tamamen yeniden yapılandırıldı (şema sürümü 1.0 → 2.0):

- **Dignity alanları artık tüm gezegenlerde aynı nesne yapısını kullanıyor**: `dignity.domicile.{traditional, modern}`, `dignity.exaltation.{traditional, modern_consensus, disputed, modern_proposals}`, aynı şekilde `detriment` ve `fall`. Önceki sürümde bazı gezegenlerde bu alanlar düz metin, bazılarında liste, bazılarında iç içe nesne olarak tutarsız biçimde kodlanmıştı.
- **Modern ve geleneksel sistemler her alanda ayrı anahtarlarla tutuluyor** (`traditional` vs. `modern`), hiçbiri diğerinin üzerine yazmıyor.
- **Hesaplanabilir astronomik veriler** (`astronomical` nesnesi: hız, döngü süresi, retro sıklığı, orb) **yorumlama amaçlı astrolojik eşleştirmelerden** (`dignity`, `house_associations`) ayrı tutuldu.
- **Doğal ev, planetary joy, domicile, exaltation ve sect artık birbirinden bağımsız, ayrı alanlar** (`house_associations.natural_house_modern`, `house_associations.natural_house_traditional`, `house_associations.planetary_joy`, `dignity.domicile`, `dignity.exaltation`, `sect.category`).
- **Her iddiaya kaynak kimliği eklendi**: `source_ids` alanı, ilgili kaydın hangi kaynak(lar)a dayandığını `_meta.source_registry` içindeki S1–S15 kodlarıyla gösterir.
- JSON dosyası `python3 -I -c "import json; json.load(...)"` ile teknik olarak geçerli (valid) bulunmuştur.

Tam değişiklik listesi için bkz. **gezegenler_veri_kontrol_raporu.md**.

---

## 3. İçerik Derinliği Değerlendirmesi

Mevcut 10 dosya, istenen bütün boyutları (gezegenin doğası, burcun niteliği/elementi, asalet, ev, açılar, sect) içermektedir, ancak aşağıdaki sınırlamalar **açıkça işaretlenmiştir** (icat edilmemiştir):

- **Dispositor ilişkileri**: Bu modülde sistematik olarak işlenmemiştir (ör. "bir gezegen, yöneticisi olan başka bir gezegene nasıl bağlanır" zinciri). Bu, E. Natal Astroloji modülüne (harita sentezi, dispositor zincirleri) bırakılmıştır — orijinal proje planında da bu başlık ayrıca E modülünde listelenmişti.
- **Gezegen çifti başına tam açı yorumları** (225 kombinasyon): Önceki denetimde de belirtildiği gibi, her dosyada yalnızca genel ilkeler ve birkaç örnek verilmiştir; tam liste D. Açılar modülüne bırakılmıştır.
- **Uygulayan/ayrılan açı (applying/separating) ayrımı**: Transit yöntem bölümlerinde genel olarak değinilmiştir ancak her gezegen için sistematik, hesaplanabilir bir kural seti olarak JSON'a henüz işlenmemiştir — bu bir sonraki revizyon için not edilmiştir (bkz. §5).

**Önemli davranış kuralı**: Hiçbir dosyada tek bir yerleşime dayanarak kesin kişilik/yaşam olayı hükmü verilmemiştir; tüm yorumlar "eğilim", "tema", "olabilir" gibi ihtiyatlı dille ve çoklu faktör uyarısıyla (bkz. her dosyanın §9 "İstisnalar" bölümü) sunulmuştur.

---

## 4. Bütünsel Kontrol Özeti

| Kontrol | Sonuç |
|---|---|
| Markdown ↔ JSON tutarlılığı | Güneş'teki hata düzeltildi; diğer 9 gezegen için çapraz kontrol yapıldı, ek tutarsızlık bulunmadı |
| JSON teknik geçerliliği | `python3 -I` ile doğrulandı, geçerli |
| Satürn sect hatası | Düzeltildi |
| Merkür yücelme iddiası | Doğrulanamadı, kaldırıldı |
| Uranüs/Neptün/Plüton asalet iddiaları | "Konsensüs yok" olarak güçlendirildi, çoklu kaynakla belgelenmiş |
| Kaynak kimlikleri | Her teknik iddiaya `source_ids` eklendi (S1–S15 kayıt sistemi) |
| Tahmin/icat edilen bilgi | **Yoktur** — doğrulanamayan her iddia "doğrulanamadı" veya "konsensüs yok" olarak işaretlenmiştir, tahmini bir değerle doldurulmamıştır |

---

## 5. Sonraki Revizyon İçin Notlar (Henüz Yapılmadı)

- Dispositor zincirleri teknik kuralı (JSON'a eklenebilir bir kural seti olarak) — E. Natal Astroloji modülüne bırakıldı.
- Uygulayan/ayrılan açı hesaplama kuralının her gezegen için `astronomical` alanına eklenmesi — bu, gezegen hızına bağlı genel bir kural olduğundan ayrı bir teknik dosyada (`aspect_calculation_rules.json`) merkezi olarak tanımlanması önerilir, her gezegen dosyasında tekrarlanmamalıdır.
- Robert Hand, Liz Greene, Chris Brennan gibi telifli kaynaklara yapılan atıflar hâlâ **doğrudan sayfa numarası içermemektedir** çünkü bu kitaplar doğrudan okunmamış, yalnızca ikincil/üçüncül kaynaklarla genel tezleri doğrulanmıştır. Tam sayfa düzeyinde kaynak gösterimi, yalnızca bu kitaplara gerçek erişim sağlanırsa mümkündür — bu bilgi bankası bu sınırlamayı gizlememekte, açıkça belirtmektedir (bkz. gezegenler_duzeltilmis_kaynaklar.md §3).
