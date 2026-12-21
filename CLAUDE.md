# Astra — Proje Talimatları

Astra, Türkçe bir Batı astrolojisi uygulaması. Kullanıcısı ve sahibi Bensu. Bu dosya her oturumda yüklenir; uzmanlık bilgisi burada değil, `.claude/skills/` altındaki skill'lerdedir.

## Proje yapısı

- Uygulamanın tamamı tek dosyada: `index.html` (~900 KB). Derleme adımı yok; GitHub Pages'ten yayınlanır (bensu-droid.github.io/astra). `main` dalına push edilen her şey canlıya çıkar.
- `index.html` içinde üç `<script>` bloğu var:
  1. Gömülü üçüncü taraf kütüphane (MIT lisanslı, küçültülmüş). Dokunma.
  2. `const LIB=` — yorum metinleri: natal (`ps`, `ph`, `hs`, `asp`), transit (`tx`), elementler (`el`).
  3. Uygulama mantığı: hesaplama (`planets`, `houses`, `moonLon`, `sunRet`, `srCalc`), transit motoru (`evAt`, `startsOn`, `winOf`, `moonWin`, `dayScore`), sinastri metinleri (`LIB.sa`, `LIB.sh`), Solar Return yorumları (`SRH`, `SRHR`) ve ekranlar (`render*`).
- Kullanıcı verisi tarayıcının `localStorage` alanında durur; sunucu yok.

## Hesaplama gerçekleri

- Tropikal zodyak, **Placidus** ev sistemi, ortalama Ay Düğümü.
- Gezegen konumları uygulamanın kendi yaklaşık formülleriyle hesaplanır (Kepler elemanları, kısaltılmış Ay serisi). Swiss Ephemeris ya da JPL değil. Hassasiyeti bağımsız bir efemerise karşı doğrulanmadı; dakika düzeyinde kesinlik iddia etme.
- Transit günü, yerel saatle 20:00 örneğine göre belirlenir. Ay çok hızlı hareket ettiği için ayrıca yoğun örneklemeyle (`moonWin`) taranır.
- Solar Return doğum yerinde hesaplanır; relocation (yer değiştirme) desteği yok.

## Astroloji ilkeleri (her işte geçerli)

- Hesaplama ile yorumu ayır. Bir derece, açı ya da tarih koddan ya da hesaplamadan gelmeli; yorum yazarken uydurulmamalı. Sayı gerekiyorsa hesapla ya da `hesap-denetcisi` ajanına doğrulat.
- Geleneksel ve modern teknikleri etiketlemeden karıştırma. Örnekler: geleneksel yöneticiler ile Uranüs/Neptün/Plüton yöneticiliği; Whole Sign ile Placidus.
- Kaynağı doğrulanmamış bir kuralı kesin bilgi gibi sunma. Kaynaklar çelişiyorsa ikisini de söyle, kendiliğinden birleştirme.
- Eksik doğum bilgisini (saat, yer) uydurma. Saat bilinmiyorsa Yükselen, evler ve açılar hakkında yorum yapılamayacağını açıkça söyle.
- Çelişen göstergeleri gizleme; her analizde hangi tekniğin kullanıldığını yaz.
- Rektifiye edilmiş bir saati asla kesin doğum saati gibi gösterme.

## Çalışma kuralları

- Çalışan özellikleri bozma. Bir değişiklik mevcut bir davranışı değiştirecekse önce sor.
- Büyük ya da köklü değişikliklerden (tasarımı baştan kurmak, çok sayıda metni toplu değiştirmek) önce plan sun ve onay al.
- Tasarım işlerinde Bensu'nun eklediği tasarım skill'lerini kullan.
- Kullanıcıya görünen metin Türkçe, "siz" hitabıyla. Ayrıntılar `yorum-yazimi` skill'inde.
- `index.html`'i her düzenlemeden sonra bir hook JavaScript sözdizimini otomatik kontrol eder. Hata çıkarsa düzelt, sonra devam et.
- Elle kontrol etmek için: `node .claude/hooks/sozdizimi-kontrol.mjs index.html`
- Commit mesajları Türkçe; neyin neden değiştiğini anlatır.

## Uzmanlık skill'leri ve bilgi bankası

- Natal, transit, Solar Return, rektifikasyon, sinastri, prediktif teknikler ve yorum yazımı için ayrı skill'ler var. İş bunlardan birine giriyorsa ilgili skill'i kullan.
- Ayrıntılı bilgi `knowledge/` klasöründeki bilgi bankasında (A–J modülleri, rektifikasyon, araştırma yöntemi). Otomatik yüklenmez; skill'deki özet yetmediğinde önce `knowledge/INDEX.md` dosyasını, sonra yalnızca ilgili dosyayı oku. Bütün klasörü okuma.
