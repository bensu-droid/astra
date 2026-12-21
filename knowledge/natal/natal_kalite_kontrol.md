# Natal Astrolojisi Modülü — Kalite Kontrol Raporu

**Tarih:** 2026-12-18

## 1. JSON Geçerliliği

`python3 -I -c` ile `natal_reading_methods.json` ve `chart_shapes.json` ayrı ayrı yüklendi — **PASS**.

## 2. Kaynak Ataması Tamlığı

`natal_reading_methods.json`'daki 3 ana blok (`chart_ruler`, `element_modality_balance`, `dispositors`) her birinde en az 1 `source_ids` alanı bulunduğu doğrulandı. **PASS**

## 3. Harita Şekli Tamlığı ve Benzersizliği

7 Jones şeklinin (bundle, bowl, bucket, splash, splay, locomotive, seesaw) tam ve benzersiz olarak mevcut olduğu doğrulandı. **PASS (7/7)**

## 4. Her Harita Şeklinde Kaynak Ataması

7 şeklin her birinde en az 1 `source_id` bulunduğu doğrulandı. **PASS**

## 5. İnter-Modül Tutarlılık

- Chart ruler bölümü, Burçlar modülündeki ikili (geleneksel/modern) yöneticilik politikasıyla tutarlı biçimde "geleneksel öncelikli, modern alternatif" ilkesini uygular.
- Dispositor zinciri örnekleri (Merkür-Mars, Merkür-Satürn, Güneş-Satürn mutual reception örnekleri), Burçlar modülündeki domicile verileriyle çapraz kontrol edilmiştir — tutarlı.

## 6. Kaynak Şeffaflığı ve Hata Önleme

- Her teknik iddia bir kaynak koduna (N1-N13, S1-S8) bağlanmıştır.
- Tek kaynağa dayanan/ikincil-blog nitelikli iddialar (modalite önceliği kuralı — N8) açıkça "çapraz doğrulanmamış" olarak işaretlenmiştir.
- Metodolojik anlaşmazlıklar (Splash şeklinin geçerliliği) çözülmüş gibi sunulmamıştır.
- Mutual reception ile 3+ gezegenli kapalı döngü arasındaki kritik terminoloji ayrımı net biçimde korunmuştur — bu, yaygın bir hata kaynağı olarak kaynakta (N12) özellikle vurgulanmıştı ve bu bilgi bankası bu hataya düşmemiştir.
- Birincil kaynaklara (Marc Edmund Jones'un 1941 kitabı, Chris Brennan'ın Astrology Dictionary'si) doğrudan erişilmediği açıkça belirtilmiştir.

## 7. Açık Kalan Boşluklar

Bkz. `eksikler_ve_belirsizlikler_natal.md` — özetle: (a) triplicity/terms/face üzerinden reception'ın detaylı uygulama kuralları işlenmedi; (b) Jones'un orijinal kitabına doğrudan erişilmedi; (c) harita şekillerinin kesin derece eşikleri (örn. Locomotive'in "1/2 ile 2/3 arası" tanımındaki belirsizlik) kaynaklar arasında küçük farklılıklar gösteriyor, tek bir kesin eşik dayatılmadı.

## Sonuç

Natal Astrolojisi modülü için planlanan tüm otomatik tutarlılık testleri (4/4) başarıyla geçmiştir. Modül, önceki dört modülle (Planets, Signs, Houses, Aspects) aynı titizlik standardında tamamlanmıştır.
