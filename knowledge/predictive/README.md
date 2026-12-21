# G. Prediktif Teknikler Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin G. Prediktif Teknikler modülünü içerir. Transit ve Natal modüllerinin ötesinde, gelecek zamanlamayı öngörmek için kullanılan üç temel tekniği kapsar: **Solar Return** (Güneş Dönüşü), **Secondary Progression** (İkincil İlerletme) ve Hellenistik **zaman-efendisi** teknikleri (Annual Profections ve Firdaria).

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `solar_return.json` | Solar return tanımı, hesaplama, relocation tartışması, yorumlama ilkeleri |
| `secondary_progression.json` | Gün-yıl formülü, progressed Güneş/Ay, progressed lunation cycle |
| `hellenistic_timelords.json` | Annual Profections + Firdaria — tanım, hesaplama, dönem süreleri |
| `solar_return.md` | Solar return'ün anlatı biçiminde sunumu |
| `secondary_progression.md` | Secondary progression'ın anlatı biçiminde sunumu |
| `annual_profections.md` | Yıllık burç devri detayları |
| `firdaria.md` | Gezegensel dönemler detayları (gün/gece tabloları dahil) |
| `predictive_kaynakca.md` | Tam bibliyografya + tespit edilen anlaşmazlıklar |
| `predictive_kalite_kontrol.md` | 8 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_predictive.md` | Araştırılmamış konular, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **8/8 otomatik test** geçti: 3 JSON geçerlilik testi, 3 kaynak ataması testi, 2 matematiksel tutarlılık testi (Firdaria'nın 75 yıla tam toplanması, gün/gece dizilerinin 9'ar öğe ile tam örtüşmesi).
- **Solar return relocation'ın tartışmalı statüsü** şeffaf biçimde belirtildi, taraf tutulmadı.
- **Firdaria'daki Ay Düğümü yerleşim anlaşmazlığı** ("merkezi metodolojik çatallanma") açıkça belgelendi — ana akım (Bonatti/Dykes) görüş birincil referans, alternatif görüş de kaydedildi.
- **1 tek-kaynaklı/ikincil iddia** işaretlendi: profection'da 360 günlük "yıl" kullanımı tartışması.

## Kullanıcının Belirttiği Hedeflerle Bağlantı

Bu modül, kullanıcının daha önce belirttiği "Solar Return (Güneş dönüşü)" hedefini doğrudan karşılar. Sinastri, ilişki haritası (composite) ve "Astrolojik Kader Haritası" gibi diğer hedefler H. İlişki Astrolojisi ve J. İleri Teknikler modüllerine ertelenmiştir.

## Diğer Modüllerle Bağlantı

- Burçlar modülü: Profections'ın "lord of the year" hesaplaması, domicile (ev sahipliği) verileriyle doğrudan bağlantılı.
- Gezegenler modülü: Firdaria'nın gün/gece doğum sırası, sect verileriyle birlikte kullanılır.
- Natal modülü: Solar return'ün natal ile birlikte okunması, chart ruler ve dispositor kavramlarıyla ileride sentezlenebilir.
- Transit modülü: Solar return, progressions ve transitler birlikte katmanlanarak kullanılan tamamlayıcı tekniklerdir.

## Not

Bu modülün denetimi tamamlanmadan H. İlişki Astrolojisi modülüne geçilmeyecektir.
