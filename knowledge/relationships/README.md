# H. İlişki Astrolojisi Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin H. İlişki Astrolojisi (Relationship Astrology) modülünü içerir. İki kişi arasındaki ilişkiyi astrolojik olarak analiz etmek için kullanılan üç temel tekniği kapsar: **Sinastri** (Synastry), **Composite Chart** (Bileşik Harita) ve **Davison Relationship Chart**.

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `synastry.json` | Sinastri tanımı, interchart açılar, ev örtüşmeleri, öncelikli temaslar |
| `composite_chart.json` | Composite chart tanımı, hesaplama yöntemleri (midpoint vs. reference place), yorumlama ilkeleri |
| `davison_chart.json` | Davison chart tanımı, 4 varyant, composite ile karşılaştırma |
| `synastry.md` | Sinastri'nin anlatı biçiminde sunumu |
| `composite_chart.md` | Composite chart'ın anlatı biçiminde sunumu |
| `davison_chart.md` | Davison chart'ın anlatı biçiminde sunumu |
| `relationship_kaynakca.md` | Tam bibliyografya + tespit edilen anlaşmazlıklar + kaynak kalitesi hiyerarşisi |
| `relationship_kalite_kontrol.md` | 10 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_relationship.md` | Araştırılmamış konular, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **10/10 otomatik test** geçti: 3 JSON geçerlilik testi, 3 kaynak ataması tamlık testi, 3 kaynak referans tutarlılık testi, 1 matematiksel tutarlılık testi (composite midpoint hesaplama örneği).
- **Composite chart hesaplama yöntemi** (midpoint vs. reference place) farkı, Astrodienst'in (astro.com) resmi kurumsal dokümantasyonuna dayandırılarak şeffaf biçimde belgelendi.
- **Davison chart'ın 4 varyantı** (uncorrected, corrected, spherical midpoint, reference place) astro.com'dan doğrudan alındı.
- **En önemli sınırlılık**: Alanın klasik kitap kaynaklarına (Robert Hand - *Planets in Composite*, John Townley - *The Composite Chart*) doğrudan erişilemedi; bilgiler ikincil özetlerden aktarıldı. Bu açıkça belirtildi.
- **5 tek-kaynaklı/anlaşmazlık içeren iddia** işaretlendi (composite'in "kaderci" potansiyel iddiası, Düğüm ekseninin özel önemi, synastry ağırlıklandırma sistemleri, vb.) — detaylar `relationship_kalite_kontrol.md` ve `relationship_kaynakca.md`'de.

## Kullanıcının Belirttiği Hedeflerle Bağlantı

Bu modül, kullanıcının daha önce belirttiği **"Sinastri (Sinastri)"** ve **"İlişki/Composite haritası"** hedeflerini doğrudan karşılar. "Astrolojik Kader Haritası" ve "aile astrolojisi" hedefleri henüz netleştirilmemiştir ve ileride (J. İleri Teknikler modülünde) ele alınacaktır.

## Diğer Modüllerle Bağlantı

- **Natal modülü**: Chart ruler, dispositor ve element/modalite dengesi kavramları, synastry'de her iki bireyin natal temelini anlamak için gereklidir.
- **Aspektler modülü**: Synastry'deki interchart açılar, Aspektler modülünde tanımlanan orb ve açı türlerini temel alır.
- **Burçlar/Evler modülleri**: Composite ve Davison chart'ların ev yerleşimi yorumlanırken Evler modülündeki temel anlamlar kullanılır.
- **Prediktif Teknikler modülü**: Davison chart'a transit/progression uygulanabilirliği, Transit ve Prediktif Teknikler modülleriyle doğrudan bağlantılıdır.

## Not

Bu modülün denetimi tamamlanmadan **I. Geleneksel Batı Astrolojisi** modülüne geçilmeyecektir.
