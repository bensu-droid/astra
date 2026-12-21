# Burçlar Modülü — Eksikler, Belirsizlikler ve Ekoller Arası Farklılıklar

> **2026-12-18 güncellemesi**: Bu dosyanın altındaki maddeler orijinal pilot teslimattan kalmadır. 2026-12-18 tarihli uzman denetiminde §2 (yücelmesiz burçlar), §3 (triplicity) ve "decan sistemi işlenmedi" notu büyük ölçüde ele alınmıştır — bkz. burclar_uzman_denetim_raporu.md, triplicity_systems.json, zodiac_degrees_and_bounds.json. Aşağıdaki liste, hâlâ güncel olan ve bu denetimde de çözülmemiş maddeleri + yeni tespit edilen eksiklikleri yansıtacak şekilde güncellenmiştir.

## 1. Yöneticilik — Geleneksel vs. Modern (ekol farkı, her ikisi de JSON'da ayrı alanlarla tutuldu)

| Burç | Geleneksel Yönetici | Modern Yönetici |
|---|---|---|
| Akrep | Mars | Plüton |
| Kova | Satürn | Uranüs |
| Balık | Jüpiter | Neptün |

## 2. Yücelme Gezegeni Atanmamış Burçlar (klasik 7 gezegenlik tabloda)

Klasik Ptolemaios yücelme tablosu yalnızca 7 geleneksel gezegeni kapsar ve bu nedenle 12 burcun yalnızca 7'sine (Koç, Boğa, Yengeç, Başak, Terazi, Oğlak, Balık) yücelme ataması yapar. Aşağıdaki 5 burç için **klasik kaynaklarda atama yoktur**:

- **İkizler**, **Aslan**, **Akrep**, **Yay**, **Kova**

Bazı modern astrologlar bu burçlara modern gezegenleri (Neptün, Uranüs, Plüton, Merkür vb.) yücelme olarak önermiştir, ancak bu öneriler **evrensel kabul görmez** ve her ilgili dosyada "evrensel kabul yok" notuyla işaretlenmiştir. Sistem bu durumu kesin bir tablo gibi sunmamalıdır.

## 3. Triplicity Yöneticileri — ÇÖZÜLDÜ (2026-12-18)

~~Toprak ve su üçlülerinin gece yöneticisi konusunda kaynaklar arasında küçük farklar vardır~~ — **Bu madde 2026-12-18 denetiminde tam olarak ele alındı.** Dorothean (3 yöneticili) ve Ptolemaik/Lilly (2 yöneticili) sistemleri artık `triplicity_systems.json` dosyasında ayrı, kaynaklı tablolar halinde kayıtlıdır ve her burç dosyasının ilgili bölümünde referans verilmektedir.

## 4. Henüz Araştırılmamış / Sonraki Aşamaya Bırakılan Konular

- **Burçlar arası tam sinastri/uyum matrisi** (12×12 = 66 benzersiz çift): Bu modülde yalnızca temel açısal ilişkiler (karşıtlık/kare/üçgen/altmışlık) özetlendi. Tam uyum analizi **H. İlişki Astrolojisi** modülüne bırakıldı.
- **Decan (dekan) sistemi** — ~~Bu modülde işlenmedi~~ **ÇÖZÜLDÜ (2026-12-18)**: Chaldean ve Triplicity/modern dekan sistemleri artık `zodiac_degrees_and_bounds.json` dosyasında ayrı tablolar halinde kayıtlıdır.
- **Egyptian Terms (Bounds)** — ~~işlenmedi~~ **KISMEN ÇÖZÜLDÜ (2026-12-18)**: 7 burç için doğrudan kaynaktan doğrulandı (Koç, Boğa, İkizler, Yengeç, Aslan, Akrep, Yay); 5 burç için (Başak kısmen, Terazi, Oğlak, Kova, Balık) standart literatür tablosu kullanıldı ama bu oturumda yeniden doğrulanmadı — bkz. burclar_kaynakca.md §E.
- **Ptolemy'nin kendi "düzeltilmiş" Egyptian terms varyantı** (YENİ, 2026-12-18 denetiminde tespit edildi): Ptolemy *Tetrabiblos*'ta standart Egyptian terms tablosunu eleştirip kendi düzenlemesini önerir; bu üçüncü varyant henüz ayrı bir tablo olarak işlenmemiştir.
- **Sabit yıldızlar ve burç sınırlarındaki özel dereceler**: J. İleri Teknikler modülüne bırakıldı.
- **Burçların "anahtar cümle" (keynote) formülasyonları** (Dane Rudhyar kaynaklı): Bu modülde bazı burçlarda ima edildi ancak tüm 12 burç için sistematik olarak derlenmedi; isteğe bağlı bir ek olarak düşünülebilir.
- **Dispositör zincir analizi** (bir burcun yöneticisinin kendisinin hangi burçta olduğu ve bunun anlamı): Her burç dosyasında temel tanım verildi ancak tam zincir çözümleme tekniği E. Natal Astroloji modülüne bırakıldı.

## 5. Kaynak Erişim Notları

- Açık erişimli/ücretsiz web kaynaklarından (cafeastrology, astrostyle vb.) doğrudan alıntı yapılmadı, yalnızca genel bilgi özetlendi.
- William Lilly'nin *Christian Astrology* (1647) kamu malıdır; element/nitelik/dignity sınıflandırması bu kaynağa dayanır.
- Telifli kitaplara (Liz Greene, Robert Hand, Chris Brennan, Dane Rudhyar) yapılan atıflar, bu yazarların astroloji camiasında yaygın bilinen temel tezlerine dayanır; tam metin alıntısı yapılmamıştır.
