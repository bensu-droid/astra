---
name: sinastri
description: Sinastri (iki kişinin haritalarının karşılaştırılması), composite ve Davison ilişki haritaları. İki kişi arasındaki uyum yorumlanırken, LIB.sa/LIB.sh metinleri yazılırken ya da sinastri ve uyum çubukları kodu değiştirilirken kullan.
---

# Sinastri ve İlişki Astrolojisi Uzmanlığı

## Kapsam
- **Sinastri:** İki doğum haritası arasındaki açılar (bir kişinin gezegeni ile diğerinin gezegeni) ve ev örtüşmeleri (birinin gezegeninin diğerinin evine düşmesi).
- **Composite:** İki haritanın orta noktalarından kurulan tek harita.
- **Davison:** İki doğumun zaman ve mekân orta noktası için çizilen gerçek bir harita.

## Analiz sırası (sinastri)
1. **Veri kontrolü:** İki kişinin de doğum saati var mı? Saati olmayan kişinin evleri ve Yükseleni kullanılmaz.
2. **Öncelikli temaslar:** Ay temasları; Güneş–Ay; Venüs–Mars; Satürn temasları (bağlılık ve sınır); 7. ev örtüşmeleri.
3. **Açılar:** Önce dar orblu majör açılar ve ışıklara yapılanlar.
4. **Ev örtüşmeleri:** A kişisinin gezegeni B'nin hangi evine düşüyor? Bu, B'nin hayatının hangi alanını etkilediğini gösterir. İki yön de ayrı ayrı okunur.
5. **Denge:** Uyumlu ve zorlayıcı göstergeleri birlikte sun. Uygulamadaki Uyum ve Gerilim çubukları da ikisini ayrı gösterir.

## Composite ve Davison kuralları
- Composite'te gezegenler orta noktalarla bulunur. Orta nokta dairesel hesaplanmalıdır: iki derece arasındaki kısa yayın ortası alınır, 0°/360° sınırına dikkat edilir. Basit aritmetik ortalama yanlış sonuç verir.
- Composite Yükseleni ve evleri için iki farklı yöntem var: açıların orta noktası ya da referans yer yöntemi. Hangisinin kullanıldığını belirt.
- Davison gerçek bir zaman ve yer için çizilir; composite'ten farklıdır, ikisini karıştırma.

## Yorum kuralları
- Hitap ilişki için çifttir: "aranızda", "birbirinize". Tek kişiye yazılan natal dil kullanılmaz.
- Bir ilişkiyi tek bir açıya bakarak "uyumlu" ya da "uyumsuz" ilan etme.
- Sinastri yorumu iki kişiye dair genel eğilimdir, kader hükmü değildir.

## Sık hatalar
- Aritmetik ortalamayla composite hesaplamak.
- Saati bilinmeyen kişide ev örtüşmesi yorumlamak.
- Yalnızca iyi ya da yalnızca kötü göstergeleri öne çıkarmak.

## Doğrulama
- Orta nokta ve açı değerleri için `hesap-denetcisi` ajanını kullan.
- Metinler için `yorum-yazimi` skill'ini kullan.

## Kaynak notu
Ayrıntı için: `knowledge/relationships/` (synastry, composite_chart, davison_chart). Robert Hand ve John Townley'nin composite kitaplarına doğrudan erişilemedi; bilgiler ikincil kaynaklardan.
