# I. Geleneksel Batı Astrolojisi Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin I. Geleneksel Batı Astrolojisi (Traditional Western Astrology) modülünü içerir. Helenistik ve Ortaçağ astrolojisinden gelen, modern astrolojide de yeniden canlanan dört temel konuyu kapsar: **Whole Sign Houses**, **Sect**, **Helenistik Lot'lar** ve **Geleneksel vs Modern Yönetim**.

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `whole_sign_houses.json` | Tam burç evleri tanımı, tarihsel köken, kuadrant evlere geçiş |
| `sect.json` | Gündüz/gece doktrini, gezegensel takım ataması, yorumlama işlevi |
| `hellenistic_lots.json` | Lot of Fortune, Lot of Spirit formülleri, gündüz/gece tartışması |
| `traditional_vs_modern_rulership.json` | Geleneksel yönetim tablosu, modern eklemeler, tartışma |
| `whole_sign_houses.md` | Whole Sign Houses'ın anlatı biçiminde sunumu |
| `sect.md` | Sect'in anlatı biçiminde sunumu |
| `hellenistic_lots.md` | Lot'ların anlatı biçiminde sunumu |
| `traditional_vs_modern_rulership.md` | Yönetim tartışmasının anlatı biçiminde sunumu |
| `traditional_kaynakca.md` | Tam bibliyografya + tespit edilen anlaşmazlıklar + kaynak kalitesi hiyerarşisi |
| `traditional_kalite_kontrol.md` | 13 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_traditional.md` | Araştırılmamış konular, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **13/13 otomatik test** geçti: 4 JSON geçerlilik testi, 4 kaynak ataması tamlık testi, 4 kaynak referans tutarlılık testi, 1 matematiksel tutarlılık testi (Lot of Fortune/Spirit ayna simetrisi).
- **Sect'in gezegen ataması** (gündüz: Güneş-Jüpiter-Satürn; gece: Ay-Venüs-Mars), 7 farklı bağımsız kaynakta tutarlı biçimde doğrulandı — modülün en güçlü bulgusu.
- **Whole Sign Houses → kuadrant ev geçişinin nedeni bilinmiyor** — bu açıkça "bilinmiyor" olarak işaretlendi, spekülatif teoriler kesin açıklama olarak sunulmadı.
- **Lot of Fortune'un gece formülü tartışması** (Ptolemy vs. diğer Helenistik kaynaklar) şeffaf biçimde belgelendi; bazı web hesaplayıcılarının sect ayrımı yapmaması bir hata kaynağı olarak not edildi.
- **En önemli sınırlılık**: Klasik birincil metinlere (Vettius Valens, Ptolemy, William Lilly, James Holden) doğrudan erişilemedi; bilgiler profesyonel pratisyen kaynaklarından (özellikle Chris Brennan / The Astrology Podcast) ikincil olarak aktarıldı.

## Diğer Modüllerle Bağlantı

- **Evler modülü (C)**: Whole Sign Houses, kuadrant ev sistemleriyle (Placidus, Koch vb.) doğrudan karşılaştırılır.
- **Gezegenler/Burçlar modülleri (A, B)**: Sect doktrini, bu modüllerde zaten işlenen essential dignity ve triplicity sistemleriyle bağlantılıdır.
- **Prediktif Teknikler modülü (G)**: Annual Profections ve Firdaria, sect ve geleneksel yönetim sistemine doğrudan dayanır; bu modül o bağlantıyı derinleştirir.
- **Natal Astrolojisi modülü (E)**: Chart ruler kavramı, geleneksel vs modern yönetim tartışmasıyla doğrudan ilişkilidir.

## Not

Bu modülün denetimi tamamlanmadan **J. İleri Teknikler** modülüne geçilmeyecektir.
