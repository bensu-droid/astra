# F. Transit Astrolojisi Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin F. Transit Astrolojisi modülünü içerir. Natal haritanın zaman içinde nasıl "aktive edildiğini" — transit gezegenlerin natal noktalara yaptığı açılar ve geçtiği evler üzerinden — kapsar.

> **⚠️ ÖNEMLİ KAPSAM NOTU (uzman denetimi, 2026-12-20)**: Bu modül bir **YORUMLAMA bilgi bankasıdır** (transit kavramları, orb mantığı, retro üçleme kuralı, dönüş yaşları gibi astrolojik ANLAMLARI içerir) — **gerçek bir astronomik hesaplama motoru DEĞİLDİR**. Bu dosyalarda hiçbir yerde şu hesaplamaları gerçekten yapan kod/algoritma YOKTUR ve "tamamlanmış" olarak sunulmamaktadır:
> - Gezegenlerin hassas (ephemeris tabanlı) konumlarının hesaplanması
> - Natal-transit açılarının gerçek sayısal olarak tespiti
> - Bir açının **kesinleşeceği tam tarih ve saatin** hesaplanması
> - Retro/direkt istasyon tarihlerinin hesaplanması
> - Applying/separating açı durumunun sayısal olarak belirlenmesi
> - Bir retro döngüsünde natal hedefin gerçekten kaç kez geçildiğinin hesaplanması (bkz. `transit_temelleri.md` §5 — yöntem/kural burada anlatılmıştır ama kod olarak uygulanmamıştır)
> - Natal ev geçişlerinin tarih bazlı tespiti
> - Doğum yeri/saatiyle ilgili tarihsel saat dilimi (UTC offset, DST) dönüşümleri
>
> Bu tür gerçek sayısal hesaplamalar **Swiss Ephemeris (veya eşdeğer bir ephemeris kütüphanesi) entegrasyonu** gerektirir ve bu, bu bilgi bankası projesinden **ayrı, bağımsız bir teknik geliştirme (yazılım mühendisliği) işidir** — Astra uygulamasının Solar Return özelliğinde olduğu gibi, gerçek kodla (ör. JavaScript/Python + ephemeris kütüphanesi) ayrıca yazılmalı ve test edilmelidir. Bu modülün "hazır" olması, hesaplama motorunun hazır olduğu anlamına GELMEZ (bkz. proje kök dizini `KNOWLEDGE_BASE_READINESS.md`, Soru B).

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `transit_fundamentals.json` | Transit tanımı, ev/açı transiti ayrımı, orb metodolojisi, retrograde üçleme |
| `transit_cycles.json` | Satürn dönüşü + kare/karşıtlık dizisi, Jüpiter dönüşü, orta yaş kümesi, Chiron dönüşü |
| `transit_temelleri.md` | Temel ilkelerin anlatı biçiminde sunumu |
| `saturn_donusu.md` | Satürn dönüşü ve kare/karşıtlık dizisi detayları |
| `jupiter_donusu.md` | Jüpiter dönüşü (12 yıllık döngü) |
| `orta_yas_kumesi.md` | Plüton karesi, Neptün karesi, Uranüs karşıtlığı |
| `chiron_donusu.md` | Chiron dönüşü (~50 yaş) |
| `transit_kaynakca.md` | Tam bibliyografya + tespit edilen anlaşmazlıklar |
| `transit_kalite_kontrol.md` | 7 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_transit.md` | Araştırılmamış konular, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **7/7 otomatik test** geçti (JSON geçerliliği + kaynak ataması tamlığı tüm ana ve alt bloklarda).
- **Dış gezegenlerin eliptik yörüngeleri** nedeniyle kuşaktan kuşağa değişen yaşlar açıkça belirtildi, tek bir kesin yaş dayatılmadı.
- **Transit orb standardının olmadığı** şeffaf biçimde sunuldu (kaynaklar 0.5°-8° arasında değişiyor).
- **5 tek-kaynaklı/doğrulanmamış iddia** açıkça işaretlendi: Satürn kare/karşıtlık ara yaşları, iç/dış gezegen terminolojisi, Plüton/Neptün'ün 5 kata kadar üçlemesi, Chiron-menopoz çakışması, applying/separating orb farkı.

## Diğer Modüllerle Bağlantı

- Evler modülü: ev transiti kavramı, 12 evin natal temalarıyla birlikte okunur.
- Açılar modülü: açı transiti kavramı, 5 majör açının tanımlarıyla birlikte kullanılır; orb metodolojisi applying/separating ilkesiyle tutarlı.
- Natal modülü: chart ruler ve element/modalite dengesi, hangi transitlerin kişi için daha belirleyici olacağını saptamada kullanılabilir (örn. chart ruler'a gelen bir transit, haritanın geneline göre daha güçlü hissedilir).
- G. Prediktif Teknikler, H. İlişki Astrolojisi: Solar return, sinastri gibi ileri teknikler bu modüllere ertelenmiştir.

## Not

Bu modülün denetimi tamamlanmadan G. Prediktif Teknikler modülüne geçilmeyecektir.
