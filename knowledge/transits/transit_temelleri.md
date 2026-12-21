# Transit Astrolojisi — Temel İlkeler

## 1. Transit Nedir

Bir transit, gökyüzündeki bir gezegenin (veya Güneş/Ay'ın) o anki konumunun, bir kişinin natal haritasındaki bir gezegen/nokta ile açı oluşturmasıdır. Teknik olarak gezegenler her zaman "hareket halindedir", ancak astrolojide "transit" terimi özellikle bir gezegenin natal bir noktaya **açı yaptığı** zaman kullanılır.

Transitler, prediktif astrolojinin (natal haritayı zaman içinde ileriye taşıyan yöntemler) iki ana aracından biridir; diğeri "progression" (ilerletme) yöntemidir — bu modül yalnızca transitleri ele alır.

## 2. İki Katmanlı Transit Okuması

Her transit gezegeni ikili bir işlev görür:

### A. Ev Transiti (House Transit)

Transit eden gezegenin natal haritadaki hangi **ev**den geçtiği — bu, gezegenin etkisinin hangi yaşam alanına (iş, ilişki, sağlık vb.) odaklandığını gösterir. Örnek: Jüpiter'in natal 7. evden geçmesi, ortaklıklar/ilişkiler alanında genişleme getirir.

### B. Açı Transiti (Aspect Transit)

Transit eden gezegenin natal gezegenlere/noktalara hangi **açıyı** yaptığı — bu, hangi natal temanın aktive edildiğini gösterir. Örnek: Transit Plüton'un natal Ay'a kare açı yapması, duygusal/köklü bir dönüşüm sürecini tetikler.

**Tam bir transit yorumu her iki katmanı birlikte değerlendirir** — yalnızca birine bakmak eksik bir yorum üretir.

## 3. İç Gezegen vs. Dış Gezegen Transitleri

Bir kaynağa göre transit okumada pratik bir ayrım şudur:
- **İnsan-ölçekli (human-scale):** Merkür, Venüs, Mars + Jüpiter ve Satürn — kişisel, günlük yaşamla ilgili krizler ve içgörüler.
- **Kişi-ötesi (transpersonal):** Uranüs, Neptün, Plüton — bireysel yaşamın ötesinde kuşaksal/toplumsal temalar taşıyan, çok daha uzun süreli ve derin dönüşümsel etkiler.

⚠️ Bu ayrım tek bir kaynağa dayanmaktadır; yaygın bir sınıflandırma olmakla birlikte tek-kaynaklı olarak işaretlenmiştir.

## 4. Orb Metodolojisi

Transit orbları NATAL harita orblarından daha **dar** tutulur — çünkü transit yorumunda zamanlama kesinliği (ne zaman tam olacağı) daha kritik önem taşır.

**⚠️ Tek bir evrensel standart yoktur.** Örnek aralıklar:
- Bazı kaynaklara göre transit orbu 1° olarak kullanılır, ileriye dönük planlama için 2°'ye kadar genişletilebilir.
- Bir kaynağa göre dış gezegen transitlerinde 1-3° orb, iç gezegen transitlerinde 1° veya daha az orb kullanılır.
- Bazı yazılım/platform kaynakları 8° gibi çok daha geniş orblar da kullanır — kaynaklar arasında önemli tutarsızlık vardır.

**Uygulayan vs. ayrılan açı:** Bir kaynağa göre (ikincil/forum niteliğinde) uygulayan (applying) açı için daha geniş, ayrılan (separating) açı için daha dar orb kullanılabilir çünkü transit etkisi uygulanırken daha güçlü hissedilir.

**Orb gradyan ilkesi:** Orb sabit bir açık/kapalı eşik değildir — bir açı tam dereceye yaklaştıkça güçlenir, uzaklaştıkça zayıflar. 8°15'lik bir açı, orb sınırı 8° olsa bile aniden "durmaz", yalnızca daha zayıftır.

> **İkinci denetim notu (2026-12-21) — kesinleşme tarihinin hesaplanması**: Bir açının "tam olarak ne zaman kesinleşeceği" (exact date), gezegenin SABİT bir ortalama hızla hareket ettiği varsayılarak düz lineer enterpolasyonla hesaplanamaz — gezegenler (özellikle Merkür, Venüs, Mars ve dış gezegenler) değişken hızla hareket eder, retrograde dönemlerde yön değiştirir ve bu nedenle aynı natal dereceye birden fazla kez (bkz. §5) farklı tarihlerde kesin açı yapabilir. Doğru yöntem, gezegenin **gerçek (ephemeris tabanlı) konum fonksiyonu üzerinde sayısal kök bulma** (ör. bisection/Newton-Raphson, hedef açı değerine karşı) kullanmaktır; bu yöntem `ASTROLOGY_CALCULATION_TESTS.md`'de (ikinci denetim) 5 majör açı, 0°/360° sınırını aşan durumlar ve değişken hızlı/retrograde içeren sentetik bir model üzerinde test edilmiştir — ancak bu testler gerçek bir ephemeris motoruna karşı DEĞİL, yapısal olarak gerçekçi sentetik modellere karşı yapılmıştır (bkz. `transits/README.md` kapsam notu — gerçek hesaplama motoru bu projenin kapsamı dışındadır).

Yavaş hareket eden gezegenler (Satürn, Uranüs, Neptün, Plüton) bir orb aralığında aylarca/yıllarca kalabilir — bu nedenle dar orb kullanımı önemlidir.

## 5. Retrograde Üçleme (Triple Pass)

> **Düzeltme notu (uzman denetimi, 2026-12-20)**: Önceki sürümde bu bölüm "bir gezegen retro harekete geçtiğinde, zodyak üzerinde belirli bir bölgeyi en az 3 kez geçer — **bu nedenle o bölgedeki bir natal nokta aynı transit açısını üç kez alır**" şeklinde, yani **koşulsuz/evrensel bir kural** olarak ifade ediliyordu. Bu **yanlıştır**: üçleme yalnızca natal hedef derece, transit gezegenin **retro döngüsü sırasında fiilen geri gittiği (ve sonra tekrar ileri giderek geçtiği) dar boylam aralığının İÇİNDE** kalıyorsa gerçekleşir. Bu aralığın dışında kalan bir natal nokta için geçiş yalnızca **bir kez** (tek, düz/direkt geçiş) gerçekleşir — hiç retro "üçleme" oluşmaz.

**Doğru mekanizma — koşullu üçleme**:

1. Transit gezegen **ileri (direkt)** hareketle bir natal noktaya ilk kez kesin açı yapar.
2. Gezegen bir süre sonra **retrograde istasyona** (R) girer ve geri gitmeye başlar. Retro hareket sırasında zodyak üzerinde, (1)'deki geçiş noktasından **durağan (stationary retrograde) noktaya kadar olan** bir yay baştan geriye doğru kat edilir.
3. **Yalnızca eğer** natal hedef derece bu geri gidilen yayın içinde kalıyorsa, gezegen geri giderken o dereceyi **ikinci kez** geçer.
4. Gezegen **direkt istasyona** (D) girip tekrar ileri harekete geçtiğinde, aynı dereceyi (eğer hâlâ önündeyse) **üçüncü kez** geçer.
5. Eğer natal hedef derece, gezegenin retro döngüsünün kapsadığı aralığın (retro başlangıç derecesi ile durağan-retro derecesi arası) **dışında kalıyorsa**, geçiş yalnızca bir kez (adım 1'deki gibi, tek seferlik) gerçekleşir; adım 3-4'teki ek geçişler hiç oluşmaz.

Bu nedenle "üçleme" bir **olasılık/koşullu durumdur**, her natal nokta için garanti bir sonuç değildir. Gerçekleşen kesin geçiş sayısını belirlemek için natal hedef derecenin, o transit döngüsünde gezegenin retro hareketle kat ettiği gerçek boylam aralığının içinde mi dışında mı olduğu matematiksel olarak hesaplanmalıdır (bkz. `ASTROLOGY_CALCULATION_TESTS.md` — retro geçiş testi).

**Neptün ve özellikle Plüton** için — bu gezegenler çok yavaş hareket ettiğinden ve retro dönemleri uzun sürdüğünden — bazı kaynaklara göre ek istasyon/yavaşlama etkileriyle görünür geçiş sayısı **5 kez**e kadar çıkabilir şeklinde bir iddia mevcuttur; ancak bu iddia **ikincil bir kaynağa (T12, kişisel blog) dayanır ve çapraz doğrulanmamıştır** — doğrulanmış bilgi olarak değil, tek-kaynaklı bir iddia olarak işaretlenmiştir.

⚠️ **Güneş ve Ay retrograde yapmaz**, ancak statik bir natal referans noktasına göre yine de bir tür "üçleme" (three-peat) oluşabilir — bu farklı bir mekanizmadır (Ay'ın yeni/dolunay fazlarının art arda geçişi) ve retrograde üçlemeyle karıştırılmamalıdır.

## 6. Kaynakça

Bkz. `transit_kaynakca.md` (T1-T14)
