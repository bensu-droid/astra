# Araştırma Yöntemi — Bu Bilgi Bankası İçin Nasıl Araştırma Yapılır

> Amaç: Bilgi bankasına giren her bilginin nereden geldiği, ne kadar güvenilir olduğu ve başka kaynaklarla çelişip çelişmediği belli olsun. Bu dosya Rektifikasyon modülü (2026-12-21) ile birlikte yazıldı ve sonraki modüllerde de uygulanır.

## 1. Temel çerçeve: SIFT ve yanal okuma

**SIFT** (Mike Caulfield, Washington Üniversitesi Center for an Informed Public) dört adımdan oluşur [M1]:

1. **Stop (Dur):** Kaynağı okumadan ya da kullanmadan önce ne olduğunu bil.
2. **Investigate the source (Kaynağı araştır):** Kaynağın kim olduğunu, ne amaçla yazdığını kaynağın kendisi dışında ara.
3. **Find better coverage (Daha iyi kaynak bul):** İddiayı tek kaynağa bırakma; aynı iddiayı başka, daha güvenilir kaynaklarda doğrula.
4. **Trace claims (İddiayı kökenine kadar izle):** Alıntıyı, sayıyı ya da kuralı ilk ortaya çıktığı yere kadar takip et.

**Yanal okuma (lateral reading)**, Stanford'da Sam Wineburg'ün profesyonel doğrulayıcılar üzerine yaptığı araştırmadan çıkan bir yöntemdir. Bir sayfayı uzun uzun okumak yerine sayfadan çıkıp yeni sekmelerde kaynağın kim olduğunu araştırmayı önerir [M2].

Astrolojiye uyarlaması: Bir astroloji sitesi kendini her zaman en iyi şekilde tanıtır. Bir kuralın "geleneksel" olduğunu iddia ediyorsa, o kuralın hangi tarihsel metne dayandığı ayrıca aranır.

## 2. Kaynak katmanları (bu bilgi bankasında kullanılan etiketler)

| Etiket | Ne demek | Örnek |
|---|---|---|
| **T1 – Birincil tarihsel metin** | Tekniğin ilk yazıldığı eser ya da onun çevirisi | Ptolemaios, *Tetrabiblos*; Lilly, *Christian Astrology* |
| **T2 – Uygulayıcı uzman** | Tanınmış, eser vermiş astrologların açık konuşmaları ve yazıları | The Astrology Podcast; Anthony Louis |
| **T3 – Eğitim / yazılım sitesi** | Öğretici özetler; genellikle kaynaksız | kerykeion.net, cafeastrology.com |
| **T4 – Ampirik çalışma** | Veriyle test edilmiş iddia. Hakemli olup olmadığı ayrıca belirtilir | stellium rektifikasyon raporu (2026, hakemsiz) |
| **T5 – Ansiklopedi / sözlük** | Genel tanım; kendi kaynak uyarılarıyla birlikte | Wikipedia, Astro*Dictionary |
| **T6 – İkincil / pazarlama** | Yorum blogları, kurs sayfaları | selfgazer.com, Udemy |

Bir iddia yalnızca T3 ya da T6 kaynağa dayanıyorsa metinde **"doğrulanmadı"** diye işaretlenir.

## 3. Uygulama kuralları

1. **Her teknik ayrı aranır.** Birleşik aramalar yüzeysel sonuç verir; "primer direksiyon" ile "prenatal epoch" ayrı ayrı araştırılır.
2. **Karşı kanıt aranır.** Yalnızca destekleyen kaynak değil, iddiayı test eden ya da eleştiren kaynak da bilerek aranır (ör. "rectification criticism", "empirical study").
3. **Sayılar bağımsız kontrol edilir.** Bir kaynağın verdiği kural başka bir kaynakla karşılaştırılır (aşağıdaki örneğe bakın).
4. **Çelişkiler birleştirilmez.** İki kaynak farklı şey söylüyorsa ikisi de kaynağıyla birlikte yazılır, hangisinin hangi kanıta dayandığı belirtilir.
5. **Erişim kaydı tutulur.** Her kaynak için erişim tarihi ve neyi desteklediği kaynakçaya yazılır.
6. **Uydurma yok.** Kaynak bulunamayan bilgi "kaynak bulunamadı" diye işaretlenir ya da hiç yazılmaz.
7. **Telif:** Kaynaklardan uzun alıntı yapılmaz; içerik kendi cümlelerimizle özetlenir.

## 4. Bu araştırmada nasıl uygulandı (örnekler)

- **Sayı kontrolü:** Bir eğitim sitesi "doğum saatindeki 4 dakikalık fark Yükseleni yaklaşık 1 derece kaydırır" diyor [R1]. Wikipedia'daki yükselim süresi tabloları ise burçların enleme göre 35 dakika ile 3 saatin üzeri arasında yükseldiğini gösteriyor [R8]. Sonuç: "4 dk ≈ 1°" kuralı MC (gökyüzünün dönüşü) için yaklaşık olarak doğru, Yükselen için ise yalnızca ortalama bir değer. Modülde bu ayrım açıkça yazıldı.
- **Karşı kanıt:** "Rectification empirical study" araması, 2026 tarihli ve dakika düzeyinde rektifikasyonun başarılamadığını bildiren bir ampirik rapor buldu [R6]. Bu rapor uygulayıcıların "teknikler buluşunca güven artar" görüşüyle çelişiyor. İkisi ayrı başlıklarda yazıldı.
- **Kaynak niteliği:** Söz konusu rapor bir yazılım projesinin kendi dokümantasyonu, hakemli bir dergi makalesi değil. Bu yüzden T4 (hakemsiz) etiketiyle verildi ve rapordaki sınırlılıklar (küçük örneklem, ünlü kişilerden oluşan veri) da aktarıldı.
- **Köken izleme:** Prenatal epoch'un modern sürümünün Sepharial'e (19. yüzyıl sonu) dayandığı bilgisi yalnızca ikincil bir belgede bulundu [R16]. Tarih bu yüzden "doğrulanmadı" diye işaretlendi.

## 5. Kaynaklar

- [M1] University of Washington, Center for an Informed Public — "SIFT" (Mike Caulfield). depts.washington.edu/learncip/sift — erişim 2026-12-21
- [M2] UNC Greensboro University Libraries — "Evaluating Sources: Lateral Reading and SIFT" (Wineburg'ün araştırmasına atıf). libapps4.uncg.edu — erişim 2026-12-21
- R1, R6, R8, R16: bkz. `rectification/rektifikasyon_kaynakca.md`
