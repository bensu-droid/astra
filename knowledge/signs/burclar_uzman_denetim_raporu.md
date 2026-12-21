# Burçlar Modülü — Uzman Seviyesi Denetim Raporu

**Denetim tarihi**: 2026-12-18
**Denetlenen kapsam**: 12 burç Markdown dosyası + signs_rules.json + yeni oluşturulan triplicity_systems.json, zodiac_degrees_and_bounds.json, burclar_duzeltilmis_veriler.json
**Yedek konumu**: `/knowledge-base/signs_backup_original_20261218/`

---

## 1. Triplicity Sistemi Düzeltmesi (§1 talebi)

**Önceki durum**: signs_rules.json'da her burç için tek bir "triplicity yöneticisi" notu vardı (örn. Akrep: "Mars (bazı kaynaklara göre Venüs)") — hangi sistemin (Dorothean/Ptolemaik) kullanıldığı belirtilmiyordu, gündüz/gece ayrımı yoktu.

**Düzeltme**: Yeni `triplicity_systems.json` dosyası oluşturuldu:
- **Dorothean sistem** (3 yöneticili: gündüz, gece, katılımcı) kullanıcının verdiği tabloyla birebir kaydedildi ve Wikipedia/Kerykeion üzerinden doğrulandı.
- **Ptolemaik/Lilly sistemi** (2 yöneticili, su üçlüsünde Mars'ın hem gündüz hem gece yöneticisi olduğu özel düzenleme) ayrı olarak araştırıldı ve kaydedildi.
- İki sistem **hiçbir yerde karıştırılmadı** — her ikisi de kaynağıyla, ayrı tablolar halinde sunuldu.
- **Kritik netleştirme**: Hangi triplicity yöneticisinin "etkin" sayılacağı, natal haritanın gündüz mü gece mi olduğuna (Güneş'in ufkun üstünde/altında olmasına) bağlıdır — bu, burcun kendi sabit gündüz/gece sınıfından TAMAMEN ayrı bir hesaptır. Bu ayrım `triplicity_systems.json` → `_meta.critical_distinction` alanında ve her burç dosyasının §7'sinde (veya ilgili bölümünde) açıkça belirtildi.

## 2. Sect Sınıflandırması Düzeltmesi (§2 talebi)

**Önceki durum**: signs_rules.json'da "sect" alanı, burcun eril/dişil-gündüz/gece sınıfını tutuyordu ama bu isimlendirme, natal haritanın gündüz/gece (chart sect) kavramıyla kolayca karıştırılabilir durumdaydı.

**Düzeltme**:
- Alan adı `sect` → **`sign_sect_classification`** olarak yeniden adlandırıldı (hem signs_rules.json'da hem yeni burclar_duzeltilmis_veriler.json'da `sign_classification.diurnal_or_nocturnal` olarak).
- Her burç dosyasına, natal haritanın gündüz/gece hesabının burcun kendi sınıfından bağımsız olduğunu açıklayan bir bölüm eklendi (koc.md §7 örnek alındı, diğer dosyalarda ilgili notlar eklendi).
- `burclar_duzeltilmis_veriler.json` → `chart_sect_disambiguation` alanında bu ayrım tek bir yerde, net biçimde özetlendi.

## 3. Asalet Tablosu Düzeltmesi (§3 talebi) — EN KRİTİK BULGU

### 3.1 Akrep'te Ay'ın Düşüşü — KRİTİK HATA, DÜZELTİLDİ

**Hata**: Hem eski `akrep.md` hem `signs_rules.json`'da Akrep'in "fall" (düşüş) alanı **boş (null)** bırakılmıştı.

**Doğru bilgi**: Ay'ın yücelme burcu Boğa'dır (3°). Essential dignity sisteminin temel kuralına göre bir gezegenin düşüşü, yücelme burcunun karşıtıdır. Boğa'nın karşıtı Akrep olduğundan, **Ay'ın düşüşü Akrep'te (3°) olmalıdır**. Bu bilgi Gezegenler modülünün `ay.md` dosyasında zaten doğru biçimde kayıtlıydı ("Düşüş (Fall): Akrep") ama Burçlar modülüne hiç işlenmemişti — iki modül arası bir tutarsızlıktı.

**Düzeltme**: `akrep.md`, `signs_rules.json` ve yeni `burclar_duzeltilmis_veriler.json` dosyalarının hepsinde bu alan "Ay" olarak dolduruldu, kritik düzeltme notu her üçüne de eklendi, ve Gezegenler modülü ay.md ile çapraz doğrulandı.

### 3.2 Modern Gezegenlerin Yücelme İddiaları — Daha Sıkı Standart

Uranüs (Akrep'te), Neptün (Aslan'da) ve Plüton'un (Kova'da) yücelme iddiaları artık her burç dosyasında **"disputed_modern_claims"** adlı ayrı bir alanda, kaynağıyla birlikte ve "KONSENSÜS YOK" etiketiyle kaydedilmektedir — kesin kabul edilen klasik tablo ile bu modern/tartışmalı iddialar arasındaki ayrım hem JSON hem Markdown düzeyinde korunmuştur.

### 3.3 Merkür'ün Kova'da Yücelmesi İddiası — Başak Dosyasına Çapraz Not

Başak'ın kendi dosyasına (basak.md §3), bu iddianın Gezegenler modülü denetiminde araştırılıp reddedildiği ve Başak'ın Merkür için tek güvenilir yücelme burcu olduğu açıkça not edildi. Kova dosyasına (kova.md §3) da aynı reddedilen iddiaya çapraz referans eklendi.

### 3.4 Exaltation/Fall Dereceleri Eklendi

Önceki sürümde hiçbir burç dosyasında yücelme/düşüş DERECESİ yoktu (yalnızca burç adı). Bu denetimde her yücelmesi olan burca tam derece eklendi (örn. Güneş 19° Koç, Ay 3° Boğa) ve küçük kaynak-arası varyasyonlar (örn. Venüs 24° vs 27°; Jüpiter 5° vs 15°) açıkça not edildi, "çözülmüş" gibi sunulmadı.

### 3.5 Veri Tipi Standardizasyonu

Yeni `burclar_duzeltilmis_veriler.json` (schema v2.0) her burç için AYNI yapıyı kullanır: `dignity.{exaltation,detriment,fall}` her zaman nesne biçiminde (`{planet, degree, source_ids}`), `disputed_modern_claims` her zaman liste. Eski v1.0 dosyasında bazı alanlar düz string, bazıları iç içe not içeriyordu — bu tutarsızlık giderildi.

## 4. Uzmanlık İçeriği Genişletmesi (§4 talebi)

Her 12 burç dosyasına şu yeni bölümler eklendi:
- **§3 Yöneticinin Asaleti ve Teknik Özellikleri** (genişletildi)
- **§4 Dekanlar ve Dekan Yöneticileri** — hem Chaldean hem Triplicity/modern sistemi, ayrı tablolar halinde (bkz. §5 aşağıda)
- **§5 Egyptian Terms (Bounds)** — her burç için 5 dilimlik derece tablosu, doğrulama durumu belirtilerek
- **§6 Triplicity Bağlantıları** — Dorothean ve Ptolemaik tablolar yan yana
- **§7/8 Burçlar Arası Açısal İlişkiler** — karşıtlık/kare/üçgen/altmışlık burçları ve açı dereceleri tablo halinde
- **Dispozitör İlişkileri** bölümü — her burcun kendi yöneticisine nasıl "dispoze olduğu" açıklandı

## 5. Dekanlar ve Terimlerdeki Farklı Sistemler (§4 devamı)

**Dekanlar** için iki farklı sistem ayrı ayrı kaydedildi:
- **Chaldean (geleneksel)**: Gezegenlerin jeosentrik hızına göre sıralanan, Koç'un 1. dekanından Mars ile başlayan kesintisiz döngü.
- **Triplicity/Modern (Alan Leo, 20. yy)**: Her dekanın yöneticisi, burcun kendi element grubundaki üç burcun domicile yöneticileri sırasıyla.

Bu iki sistem **hiçbir dosyada karıştırılmadı**, her zaman ayrı etiketli tablolar halinde sunuldu.

## 6. Psikolojik Yorumların Ayrılması (§5 talebi)

Her burç dosyasında modern psikolojik astroloji içeriği, başlığı **"Modern Psikolojik Astroloji Yorumu (Teknik Kurallardan Ayrı Tutulur)"** olan ayrı bir bölüme taşındı ve her birine şu metodolojik uyarı eklendi: *"Burç tek başına bir kişinin karakterini, ilişkisini veya geleceğini belirlemez."*

## 7. Kaynak Kontrolü (§6 talebi)

Lilly, Dorotheus, Ptolemy, Vettius Valens, Robert Hand ve Chris Brennan'ın ilgili bölümleri araştırıldı. Doğrudan erişilen (URL'li) kaynaklar ile yalnızca ikincil/dolaylı olarak atıfta bulunulan (kitaba doğrudan erişilmeyen) kaynaklar **açıkça ayrıştırıldı** — hiçbir kaynağa sahte sayfa numarası verilmedi. Tam detay için bkz. **burclar_kaynakca.md**.

## 8. JSON Kontrolü (§7 talebi)

- Tüm 12 burç `burclar_duzeltilmis_veriler.json` içinde **aynı şemaya** uyar (bkz. burclar_kalite_kontrol.md'deki otomatik script çıktısı).
- Derece aralıklarında **başlangıç dahil, bitiş hariç** kuralı tutarlı biçimde uygulandı (örn. `[0, 30]`, terms'te `[0,6]`/`[6,12]` gibi).
- Eksik veriler (örn. yücelmesiz burçların exaltation alanı) `null` + açıklayıcı not ile gösterildi, tahmin edilerek doldurulmadı.
- Teknik kurallar (triplicity_systems.json, zodiac_degrees_and_bounds.json) yorumlama metinlerinden (Markdown dosyaları) ayrı dosyalarda tutuldu.

## 9. Genel Değerlendirme

Bu denetim, Burçlar modülünün en kritik teknik hatasını (Akrep/Ay düşüş eksikliği) düzeltmiş, iki farklı triplicity ve iki farklı dekan sistemini birbirine karıştırmadan kayıt altına almış, psikolojik ve teknik içeriği net biçimde ayırmış ve her iddiaya kaynak kimliği eklemiştir. Hiçbir noktada doğrulanamayan bilgi tahminle tamamlanmamıştır. Modül artık Gezegenler modülüyle çapraz tutarlıdır (özellikle Ay'ın dignity verileri üzerinden) ve bu denetimler tamamlanmadan bir sonraki modüle (C. Evler) geçilmemiştir.
