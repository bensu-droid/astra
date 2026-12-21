# Sect (Gündüz/Gece Doktrini)

## Tanım

Sect (Latince "secta", "yol/fraksiyon" kökünden), Helenistik astrolojiden (MÖ 2. yüzyıl) gelen, yedi klasik gezegeni (Güneş, Ay ve 5 görünür gezegen) iki "takıma" — gündüz (diurnal) ve gece (nocturnal) — ayıran temel bir doktrindir [S1, S6, S7].

## Harita Sect'inin Belirlenmesi

Bir doğum haritasının gündüz mü gece mi olduğu, doğum anında Güneş'in **gerçek astronomik ufkun üzerinde mi altında mı** olduğuna bakılarak belirlenir [S7].

> **Düzeltme notu (uzman denetimi, 2026-12-20)**: Bu dosyanın önceki sürümünde kural "Güneş ufkun üzerindeyse (whole sign mantığıyla 7-12. evler arasında) gündüz; Güneş ufkun altındaysa (1-6. evler arasında) gece" şeklinde, yani **Whole Sign ev numarasına indirgenmiş** olarak veriliyordu. Bu bir **yaklaşıklıktır, kesin kural değildir**: Whole Sign sisteminde bir gezegen, Yükselen burcunun **hangi derecesinde** olduğuna bakılmaksızın o burcun tamamı 1. ev sayıldığı için, Güneş Yükselen ile aynı burçtaysa ama Yükselen'in derecesinin altındaysa (henüz doğmamışsa) aslında ufkun altındadır — gece haritasıdır — oysa Whole Sign'a göre "1. ev" (gündüz/gece ayrımında normalde "ufkun altı" sayılan bölge) içinde görünür ve yanlışlıkla gece olarak etiketlenebilir; tersi durum (Güneş Alçalan burcundaysa ama Alçalan derecesinin üzerindeyse) 7. ev sınırında aynı şekilde yanlış sınıflamaya yol açabilir. Hata payı özellikle Güneş, Yükselen/Alçalan derecesine yakınken (aynı burç, farklı derece) ortaya çıkar.
>
> **Doğru/kesin yöntem**: Sect, Güneş'in **gerçek ekliptik boylamının**, doğum anı ve doğum yerine (enlem/boylam, yerel yıldız zamanı) göre hesaplanan **gerçek Yükselen–Alçalan ekseninin üst (gündüz) yayında mı yoksa alt (gece) yayında mı** kaldığına bakılarak, ya da eşdeğer olarak Güneş'in ufka göre **gerçek irtifasının (altitude)** pozitif (ufkun üstü → gündüz) veya negatif (ufkun altı → gece) olmasına bakılarak belirlenir. Whole Sign ev numarası (7-12 vs. 1-6) yalnızca bir **kısayol/yaklaşık gösterge**dir ve Yükselen'in tam derecesi dikkate alınmadan "kesin" bir belirleme yöntemi olarak sunulmamalıdır. Kaynak: S7 (Kerykeion, yazılım dokümantasyonu — teknik hesaplama gerçek ufuk/irtifa temellidir, ev numarası yalnızca pratik bir kısayoldur).
>
> **İkinci denetim notu (2026-12-21) — tam küresel astronomi formülü ve sınır-durum/refraksiyon kararı**: Güneş'in gerçek irtifasını hesaplamak için tek başına Yükselen ve Güneş ekliptik boylamı YETERLİ DEĞİLDİR (bu, önceki düzeltmenin fazla basitleştirilmiş bir özetiydi). Tam hesap şu adımları gerektirir: (1) doğum anının UTC'ye çevrilmesi, (2) o andaki Greenwich Ortalama Yıldız Zamanı'nın (GMST) hesaplanması ve doğum yerinin coğrafi boylamıyla toplanarak Yerel Yıldız Zamanı'nın (LST) bulunması, (3) Güneş'in ekliptik boylamının, o anki eğiklik açısı (obliquity) kullanılarak ekvatoral koordinatlara (Rektasansiyon/RA, Deklinasyon/Dec) çevrilmesi, (4) Saat Açısı'nın (HA = LST − RA) bulunması, (5) standart irtifa formülünün uygulanması: `sin(irtifa) = sin(enlem)·sin(Dec) + cos(enlem)·cos(Dec)·cos(HA)`. İrtifa > 0 ise gündüz, < 0 ise gece. Bu formül `ASTROLOGY_CALCULATION_TESTS.md`'de (İkinci denetim, 2026-12-21) gerçek sayısal bir örnekle (İstanbul, 21 Haziran 2026) test edilmiştir.
>
> **Refraksiyon/sınır-durum kararı**: Bu bilgi bankası sect belirlemede **geometrik (refraksiyonsuz) gerçek ufku** esas alır — yani Güneş'in merkezinin matematiksel ufuk düzlemini (irtifa=0°) geçtiği an sect değişir. Bazı astroloji yazılımları bunun yerine **"görünür" doğuş/batışı** (atmosferik refraksiyon + Güneş'in görünür yarıçapı için toplam ~0°50′ = 0.8333° düzeltmesiyle, sivil gün doğumu/batışı tanımına benzer biçimde) kullanabilir. İki tanım arasındaki fark test edilmiş ve (örnek konum/tarihte) **yaklaşık 5 dakikalık** bir zaman farkına denk geldiği gösterilmiştir (bkz. `ASTROLOGY_CALCULATION_TESTS.md`) — bu, Güneş doğum anında ufka çok yakınsa (|irtifa| birkaç derecenin altındaysa) **farklı yazılımların farklı sect sonucu verebileceği** anlamına gelir. Bu bilgi bankası **hangi tanımın "doğru" olduğuna dair evrensel bir otorite iddia etmez**; yalnızca kendi tercihini (geometrik ufuk) açıkça beyan eder ve bu tercihin bir sonucu olduğunu, evrensel bir standart olmadığını not eder.

## Gezegensel Takım Ataması

| Takım | Üyeler | Lider |
|---|---|---|
| **Gündüz (Diurnal)** | Güneş, Jüpiter, Satürn | Güneş |
| **Gece (Nocturnal)** | Ay, Venüs, Mars | Ay |

[S1, S3, S6]

**Merkür'ün özel durumu**: Merkür her iki takıma da kesin olarak ait değildir; durumu Güneş'e göre konumuna bağlıdır. Merkür Güneş'ten önce doğuyorsa (sabah yıldızı/oriental) gündüz takımına, Güneş'ten sonra doğuyorsa (akşam yıldızı/occidental) gece takımına geçici olarak dahil olur [S1, S5, S7].

**Simetri notu**: Merkür hariç her takımda bir "ışık" (Güneş veya Ay), bir "hayırlı/benefik" gezegen (Jüpiter veya Venüs) ve bir "zararlı/malefik" gezegen (Satürn veya Mars) bulunur; bu simetri doktrinin yapısal temelidir [S3, S4].

**Eksik/belirsiz nokta**: Mars'ın neden gece takımında, Satürn'ün neden gündüz takımında olduğu (ilk bakışta sezgisel görünmeyen bir eşleştirme) bazı öğretim kaynaklarında ayrı bir açıklama konusu olarak ele alınır; bu konudaki tam tarihsel/kozmolojik gerekçe kaynaklar arasında derinlemesine detaylandırılmamıştır [S5].

## Yorumlama İşlevi

Sect doktrini temel olarak gezegenlerin hayırlı (benefik) veya zararlı (malefik) etkilerinin gücünü/niteliğini değerlendirmek için kullanılır:

- **Sect'e uygun (in sect)**: Bir gezegen kendi takımının "iktidarda" olduğu bir haritada bulunduğunda sect'e uygun kabul edilir. Bu durumda hayırlı gezegenler daha hayırlı, zararlı gezegenler daha az zararlı hale gelir.
- **Sect dışı (out of sect)**: Bir gezegen kendi takımının karşıt olduğu bir haritada bulunduğunda sect dışı kabul edilir. Bu durumda hayırlı gezegenler daha az hayırlı, zararlı gezegenler daha zararlı hale gelir.

**Örnek**: Gündüz doğan biri için Jüpiter (gündüz takımının hayırlısı) normalden daha olumlu etki gösterirken; Mars (gece takımının zararlısı, dolayısıyla bu grafikte sect dışı) normalden daha zorlayıcı/sert etki gösterebilir [S3, S4, S6].

## Sect Işığı (Sect Light)

Haritanın "ışığı", gündüz haritalarında Güneş, gece haritalarında Ay'dır. Bu, sect takımının "lideri" olarak kabul edilir [S1].

## Modern Geçerlilik Tartışması

Sect doktrininin modern (psikolojik/Rudhyarcı) astrolojide ne ölçüde geçerli veya anlamlı olduğu tartışma konusudur; bazı modern yazarlar bu doktrinin gereksiz veya fazla katı olduğunu düşünürken, geleneksel/Helenistik astrolojiye dönüş hareketi sect'i merkezi bir yorumlama aracı olarak yeniden canlandırmıştır. Her iki görüş de bu belgede taraf tutulmadan not edilmiştir [S1].

## Kaynakça

S1, S2, S3, S4, S5, S6, S7, S8 — bkz. `traditional_kaynakca.md` için tam bibliyografya.
