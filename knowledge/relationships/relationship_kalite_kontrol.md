# H. İlişki Astrolojisi — Kalite Kontrol Raporu

## Yapılan Otomatik Testler (10/10 başarıyla geçti)

1. **JSON geçerliliği** (3 test): `synastry.json`, `composite_chart.json`, `davison_chart.json` dosyalarının her biri `python3 -I` ile ayrıştırılarak sözdizimsel geçerliliği doğrulandı.
2. **Kaynak ataması tamlığı** (3 test): Her dosyada `source_ids` alanı içeren tüm bilgi bloklarının boş olmadığı (yani her iddianın en az bir kaynağa bağlandığı) programatik olarak doğrulandı.
3. **Kaynak referans tutarlılığı** (3 test): Her dosyada kullanılan tüm `source_ids` değerlerinin, ilgili dosyanın `_meta.source_registry` bölümünde tanımlı olduğu ve "sarkan" (tanımsız) bir referans olmadığı doğrulandı.
4. **Matematiksel tutarlılık** (1 test): Composite chart midpoint hesaplama örneğinin (10° Koç + 20° Koç) / 2 = 15° Koç doğruluğu programatik olarak teyit edildi.

Prediktif Teknikler modülünden (G) farklı olarak, bu modülde Satürn/Jüpiter döngüsü gibi sabit sayısal diziler bulunmadığından (ilişki astrolojisi teknikleri büyük ölçüde niteliksel yorumlama ilkeleridir), test sayısı daha azdır; bu durum şeffaf biçimde belirtilir.

## Manuel Çapraz Kontrol Notları

- **Composite chart hesaplama yöntemi** (midpoint vs. reference place), yalnızca tek bir ikincil kaynağa değil, Astrodienst'in (astro.com) resmi kurumsal dokümantasyonuna dayandırılarak doğrulandı — bu modülün en güvenilir bulgularından biridir.
- **Davison chart'ın dört varyantı** (uncorrected, corrected, spherical midpoint, reference place) yine astro.com'un resmi FAQ sayfasından doğrudan alınmıştır.
- **Robert Hand'in "Planets in Composite" kitabı** ve **John Townley'nin "The Composite Chart" kitabı** bu modülde sıkça atıfta bulunulan temel kaynaklardır, ancak **doğrudan erişilememiştir** — bu, projenin standart şeffaflık ilkesi gereği `relationship_kaynakca.md` bölüm D'de ve bu raporda açıkça belirtilmiştir.
- Üçüncül/geliştirici blog kaynakları (RoxyAPI, Review42 vb.) yalnızca teknik netlik (örn. sayısal derece farkı örneği) veya genel bağlam için kullanılmış, tek başına yorumlama otoritesi olarak kullanılmamıştır.

## Şeffaf Biçimde İşaretlenen Belirsizlikler / Tek-Kaynaklı İddialar

1. Composite chart Ascendant/ev hesaplamasında "midpoint method" ile "reference place method" arasındaki fark — farklı sonuçlar üretebilir, hangisinin "doğru" olduğuna dair astrologlar arasında görüş birliği yoktur.
2. Composite orta nokta hesaplamasındaki "kısa yay/uzun yay" belirsizliği — yazılımdan yazılıma farklı sonuç verebilir.
3. Composite chart'ın synastry'den daha "kaderci" potansiyeller gösterdiği iddiası — tek ikincil kaynağa (Cafe Astrology) dayanır.
4. Composite ve synastry'de Ay Düğümü eksenine atfedilen özel önem — tüm astroloji okullarınca paylaşılmayan, karma/evrimsel ekole özgü bir yorum.
5. Synastry'nin sayısal ağırlıklandırma sistemleri (Cafe Astrology) — evrensel standart değil, editoryal bir sentezdir.

## Sonuç

Modülün temel teknik iskeleti (synastry'nin iki bileşeni, composite'in midpoint matematiği, Davison'ın zaman-mekan ortalaması) çoklu ve çoğunlukla birincil/kurumsal kaynaklarla (astro.com) doğrulanmıştır. Modülün en önemli sınırlılığı, alanın klasik kitap kaynaklarına (Hand, Townley, Blaschke, McCullough) doğrudan erişilememiş olmasıdır — bu durum ilgili tüm bölümlerde açıkça belirtilmiştir.

**Genel değerlendirme: 10/10 otomatik test geçti; tüm bilinen belirsizlikler ve tek-kaynaklı iddialar şeffaf biçimde işaretlendi.**
