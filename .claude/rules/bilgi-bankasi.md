---
paths:
  - "knowledge/**"
---

# Bilgi bankası dosyalarıyla çalışırken

`knowledge/` klasörü Bensu için hazırlanan Batı astrolojisi bilgi bankasıdır. Uzun bir emekle, iki uzman denetiminden geçerek oluşturuldu.

- Mevcut bir dosyayı silme, üzerine yazma ya da toplu değiştirme. Düzeltme gerekiyorsa önce Bensu'ya sor; onay gelirse eski bilgiyi, yeni bilgiyi ve kaynağı ayrıca kaydet.
- Yeni bilgi yeni dosyaya ya da yeni bir bölüme eklenir. Her bilginin kaynağı yazılır; kaynak katmanları (T1–T6) `knowledge/_method/arastirma_yontemi.md` dosyasındadır.
- JSON dosyalarında `_meta.source_registry` yapısını koru. Her kayıt hangi kaynağa dayandığını göstermeli.
- Kaynaklar çelişiyorsa birleştirme; iki görüşü de kaynağıyla yaz.
- Kaynak, sayfa numarası, derece ya da tarih uydurma. Doğrulanamayan bilgiyi ilgili modülün `eksikler_ve_belirsizlikler_*.md` dosyasına not et.
- Bu klasör yorum ve yöntem bilgisidir, hesaplama motoru değildir. Uygulamadaki hesaplamayı bu dosyalara bakarak değiştirme; sayısal doğrulama için `hesap-denetcisi` ajanını kullan.
- Yeni dosya eklediğinde `knowledge/INDEX.md` dosyasını güncelle.
