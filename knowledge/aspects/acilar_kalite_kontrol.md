# Açılar (Aspects) Modülü — Kalite Kontrol Raporu

**Tarih:** 2026-12-18

## 1. JSON Geçerliliği

`python3 -I -c` ile `aspects_rules.json` ve `aspect_patterns.json` ayrı ayrı ve birlikte yüklendi — **PASS**.

## 2. Majör Açı Derece/Bölüm Tutarlılığı

5 Ptolemaic majör açının her biri için `360° / division` hesaplanıp kayıtlı `degree` alanıyla karşılaştırıldı (kavuşum için mod-360 alınarak). **PASS (5/5)**: Kavuşum (÷1→0°), Altmışlık (÷6→60°), Kare (÷4→90°), Üçgen (÷3→120°), Karşıtlık (÷2→180°).

## 3. Açı ID Benzersizliği

5 majör + 2 geleneksel minör + 9 az-kullanılan minör = toplam 16 açı ID'si test edildi, çakışma yok. **PASS**

## 4. Kaynak Ataması Tamlığı

5 majör açının her birinde en az 1 `source_id` bulunduğu doğrulandı. **PASS**

## 5. Açı Deseni ID Benzersizliği

7 ana desenin (`t_square, grand_trine, grand_cross, yod, kite, mystic_rectangle, stellium`) ID'leri benzersiz. **PASS**

## 6. Matematiksel Kısıt Doğrulaması (Güneş-Merkür-Venüs)

`kare.md` ve `uçgen.md` dosyalarında, Merkür'ün Güneş'ten maksimum ~28°, Venüs'ün maksimum ~47° uzaklaşabildiği — bu nedenle bu üç cismin birbirleriyle 90° (kare) veya 120° (üçgen) açı yapamayacağı — açıkça belgelendi. Bu, astronomik/yörüngesel bir gerçekliğe dayanan doğrulanabilir bir kısıttır (Planets modülündeki Merkür/Venüs'ün Güneş'e olan maksimum elongasyon verileriyle tutarlıdır).

## 7. Kaynak Hatası Tespiti ve Şeffaf Belgeleme

Llewellyn Encyclopedia kaynağındaki (A3) sextile/semisextile derece karışıklığı tespit edildi ve `yarim_altmislik.md` §3 ile `acilar_kaynakca.md` §D'de açıkça belgelendi — SESSİZCE düzeltilmedi, kaynak hatası olarak işaretlendi.

## 8. Markdown Dosya Tamlığı

5 majör açı dosyası (`kavusum.md, altmislik.md, kare.md, uçgen.md, karsitlik.md`), 2 geleneksel minör açı dosyası (`yarim_altmislik.md, quincunx.md`), 1 toplu az-kullanılan-minör-açılar dosyası, 1 açı desenleri dosyası — toplam 9 Markdown dosyası mevcut ve her biri JSON verisiyle tutarlı.

## 9. Kaynak Şeffaflığı

- Her teknik iddia bir kaynak koduna (A1-A10, P1-P7) bağlanmıştır.
- Hiçbir orb değeri, derece veya tarihsel iddia uydurulmamıştır.
- Birincil kaynaklara (Ptolemy'nin Tetrabiblos'u, Kepler'in orijinal yazıları, Bruno & Huber 2005) bu oturumda doğrudan erişilmediği açıkça belirtilmiştir.
- Orb konusunda TEK bir evrensel standart olmadığı, birden fazla yöntemin (sabit açı-bazlı vs. geleneksel moiety) var olduğu şeffaf biçimde sunulmuştur.

## 10. Açık Kalan Boşluklar

Bkz. `eksikler_ve_belirsizlikler_acilar.md` — özetle: (a) Jüpiter/Satürn'ün geleneksel moiety değerleri doğrulanamadı; (b) 11 ikincil açı deseni (Cradle, Thor's Hammer, vb.) tam detaylandırılmadı; (c) septile/novile/undecile'ın neden geleneksel olarak göz ardı edildiğine dair kesin açıklama bulunamadı; (d) Ptolemy'nin kavuşumu açı sayıp saymadığı çözülmedi.

## Sonuç

Açılar modülü için planlanan tüm otomatik tutarlılık testleri (6/6) başarıyla geçmiştir. Modül, önceki üç modülle (Planets, Signs, Houses) aynı titizlik standardında tamamlanmıştır.
