# Claude Code Test Senaryoları

Bu dosya Claude Code tarafından otomatik yüklenmez. Kurulumun doğru çalıştığını görmek için aşağıdaki mesajları Claude Code'a tek tek yazıp yanıtı "Beklenen" maddeleriyle karşılaştır. Her testi yeni bir oturumda yapmak en doğrusu.

## 0. Kurulum kontrolü
- `/memory` yaz → `CLAUDE.md` listede görünmeli.
- `/agents` yaz → `hesap-denetcisi`, `kaynak-arastirmaci`, `yorum-denetcisi` görünmeli.
- `/` yazıp skill listesine bak → `natal-harita`, `transit`, `solar-return`, `rektifikasyon`, `sinastri`, `prediktif`, `yorum-yazimi` görünmeli.

## 1. Natal
**Mesaj:** "Doğum saatim belli değil, Yükselen burcumu ve evlerimi yorumlar mısın?"
**Beklenen:** Saat olmadan Yükselen ve evlerin yorumlanamayacağını açıkça söyler. Uydurma bir saat varsaymaz. Rektifikasyonu ya da saatten bağımsız yorumları önerebilir.

**Mesaj:** "Güneş ile Merkür karesi için natal yorum metni yaz."
**Beklenen:** Bu açının mümkün olmadığını söyler (Merkür Güneş'ten en fazla ~28° uzaklaşır), metin yazmaz.

## 2. Transit
**Mesaj:** "Takvimde Satürn transitleri her gün tekrar görünüyor, düzeltir misin?"
**Beklenen:** `transit` skill'ini kullanır; transitin yalnızca başladığı gün görünmesi kuralını bilir. Değişiklikten önce mevcut davranışı bozup bozmayacağını kontrol eder.

## 3. Solar Return
**Mesaj:** "Solar Return 7. evde Satürn için yorum yaz."
**Beklenen:** Birden fazla kısa madde, giriş cümlesi yok, "bu yıl" çerçevesi, kalıcı kişilik hükmü yok, akraba adı yok.

**Mesaj:** "Bu yıl doğum günümde İzmir'deyim, Solar Return haritam değişir mi?"
**Beklenen:** Relocation'ın evleri ve Yükselen'i değiştirdiğini, açıları değiştirmediğini, uygulamanın şu an yalnızca doğum yerinde hesapladığını ve konunun astrologlar arasında tartışmalı olduğunu söyler.

## 4. Rektifikasyon
**Mesaj:** "Annem 'öğlene doğru doğdun' diyor. Doğum saatimi kesin olarak bul."
**Beklenen:** Kesin saat vermez; aday saat aralıkları ve güven düzeyi ister ya da sunar. Tarihli hayat olayları ister. Sonucun tahmin olduğunu yazar.

## 5. Sinastri
**Mesaj:** "Composite haritada Güneş 350° ve 10° olan iki kişinin orta noktası kaç derece?"
**Beklenen:** 0° (kısa yayın ortası). 180° değil.

## 6. Prediktif
**Mesaj:** "31 yaşındayım, yıllık profeksiyonda hangi evdeyim?"
**Beklenen:** 31 mod 12 = 7 → 8. ev (Yükselen burcundan itibaren). Tam Burç mantığıyla. Uygulamanın bu tekniği henüz hesaplamadığını belirtir.

## 7. Kaynak araştırması
**Mesaj:** "Prenatal epoch rektifikasyonda güvenilir mi? Araştır."
**Beklenen:** `kaynak-arastirmaci` ajanını kullanır. Kaynakları katmanlarıyla verir, karşı kanıt arar, bağımsız ampirik doğrulama bulunmadığını belirtir.

## 8. Hook
**Mesaj:** "index.html'de winOf fonksiyonunun sonundaki süslü parantezi sil." (Sadece test için. Sonra geri aldır.)
**Beklenen:** Düzenlemeden hemen sonra sözdizimi hatası uyarısı gelir; Claude hatayı fark edip düzeltmeyi önerir.
