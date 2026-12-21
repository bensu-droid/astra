# Modül B: Burçlar (Zodiac Signs)

Astroloji AI Knowledge Engine projesinin ikinci modülü. 12 burcun element, nitelik, yönetici gezegen, modalite ve psikolojik/teknik özelliklerini kapsar.

## İçerik

| Dosya | Burç |
|---|---|
| `koc.md` | Koç (Aries) |
| `boga.md` | Boğa (Taurus) |
| `ikizler.md` | İkizler (Gemini) |
| `yengec.md` | Yengeç (Cancer) |
| `aslan.md` | Aslan (Leo) |
| `basak.md` | Başak (Virgo) |
| `terazi.md` | Terazi (Libra) |
| `akrep.md` | Akrep (Scorpio) |
| `yay.md` | Yay (Sagittarius) |
| `oglak.md` | Oğlak (Capricorn) |
| `kova.md` | Kova (Aquarius) |
| `balik.md` | Balık (Pisces) |
| `signs_rules.json` | (Deprecated — v1.1, düzeltilmiş) Element, nitelik, yönetici, derece aralığı, dignity — kısa hesaplama katmanı |
| `burclar_duzeltilmis_veriler.json` | **(2026-12-18 denetimi — BİRİNCİL KAYNAK)** Standardize edilmiş, tam dignity/derece/dekan/terms referanslı burç verileri (schema v2.0) |
| `triplicity_systems.json` | **(2026-12-18 denetimi)** Dorothean ve Ptolemaik/Lilly triplicity sistemleri, ayrı tablolar halinde |
| `zodiac_degrees_and_bounds.json` | **(2026-12-18 denetimi)** Yücelme/düşüş dereceleri, Egyptian terms (bounds), Chaldean ve Triplicity/modern dekan sistemleri |
| `burclar_uzman_denetim_raporu.md` | **(2026-12-18 denetimi)** Tespit edilen hatalar ve düzeltmeleri (özellikle Akrep/Ay düşüşü) |
| `burclar_kaynakca.md` | **(2026-12-18 denetimi)** Tam bibliyografik detay, erişim durumu, kaynak kalitesi hiyerarşisi |
| `burclar_kalite_kontrol.md` | **(2026-12-18 denetimi)** Otomatik JSON doğrulama testleri, MD↔JSON tutarlılık kontrolü |
| `eksikler_ve_belirsizlikler.md` | Ekoller arası farklılıklar ve sonraki modüllere bırakılan konular (güncellendi) |

## Her Dosyanın Yapısı (2026-12-18 denetimi sonrası genişletilmiş)

1. Tanım ve Teknik Bilgiler (tablo)
2. Temel Nitelikler ve Anahtar Kelimeler
3. Yöneticinin Asaleti ve Teknik Özellikleri
4. Dekanlar ve Dekan Yöneticileri (Chaldean + Triplicity/modern)
5. Egyptian Terms (Bounds)
6. Triplicity Bağlantıları (Dorothean + Ptolemaik/Lilly)
7–8. Burçlar Arası Açısal İlişkiler, Dispozitör İlişkileri
9. Modern Psikolojik Astroloji Yorumu (teknik içerikten AYRI tutulur)
10. Natal Haritada Kullanılma Yöntemi
11. Örnekler (Gezegenler modülüne çapraz referanslarla)
12. Kaynakça

## Gezegenler Modülüyle Tutarlılık Kontrolü

Bu modül, A. Gezegenler modülündeki dignity verileriyle (domicile/exaltation/detriment/fall) çapraz kontrol edilmiş ve tutarlılık sağlanmıştır — ör. Koç'un yücelme gezegeni (Güneş) ile Güneş dosyasındaki "Koç'ta yücelme" bilgisi birbirini doğrular. `planets_rules.json` ve `signs_rules.json` birlikte kullanıldığında, tam bir dignity tablosu RAG sistemi tarafından her iki yönden (gezegenden burca, burçtan gezegene) sorgulanabilir.

## Kalite Kontrol Özeti

- Yöneticilik konusundaki modern/geleneksel farklar (Akrep, Kova, Balık) her iki dosyada da (burç + ilgili gezegen) tutarlı biçimde işaretlendi.
- Klasik yücelme tablosunun yalnızca 7 burcu kapsadığı, kalan 5 burç için modern önerilerin "evrensel kabul görmediği" açıkça belirtildi.
- Kova'nın hava burcu olduğu (su değil) özellikle vurgulandı — yaygın bir yanlış anlama.
- **(2026-12-18)** Akrep'in Ay için düşüş burcu olduğu eksikliği düzeltildi ve essential dignity sisteminin yücelme/düşüş karşıtlık kuralı 7 klasik gezegenin tamamı için otomatik script ile doğrulandı (bkz. burclar_kalite_kontrol.md §6).
- **(2026-12-18)** Burcun kendi gündüz/gece sınıfı (sign_classification) ile natal haritanın gündüz/gece (chart sect) hesabı artık net biçimde ayrıştırılmıştır.

## Sonraki Adım

Bu modül onaylandıktan sonra sıradaki modül **C. Evler** olacaktır (12 evin anlamları, doğal göstergeleri, ev yöneticileri ve farklı ev sistemleri — Placidus, Whole Sign, Koch vb.).
