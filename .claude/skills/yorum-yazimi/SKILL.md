---
name: yorum-yazimi
description: Astra'daki yorum metinlerinin Bensu'nun üslubuyla yazılması. Natal, transit, Solar Return ya da sinastri için kullanıcıya görünen herhangi bir yorum metni yazılırken ya da düzeltilirken kullan.
---

# Yorum Yazımı (Bensu'nun üslubu)

## Neden önemli
Bensu mevcut yorumları yüzeysel ve kalıp buluyor. Bundan sonraki bütün metinler aşağıdaki üslupla yazılacak. Natal, transit ve sinastri metinlerinin yeni üslupla yeniden yazımı planlandı ama toplu değişiklik olduğu için önce onay alınmalı.

## Biçim
- Her yorum **birden fazla kısa madde** olmalı (genelde 3–5).
- Giriş cümlesi ya da kalıp açıklama ("X teması Y alanında öne çıkıyor") yok.
- Hitap "siz". Sinastride çift hitabı kullanılır ("aranızda", "birbirinize").

## Ton: kısa, doğrudan, yumuşatılmamış
Bensu'nun kendi örnekleri:
- *Mars Yay'da:* Sürekli destek beklemeniz davranışlarınızda tekrara ve kopukluğa yol açabilir. Sabırsız ve tez canlısınız. Rutinleriniz sık değişebilir.
- *Ay, natal Merkür ile 60°:* Yeni ve beklenmedik tanışmalar olabilir. Başkalarıyla ilişkilerinizde uyumlu davranıyorsunuz. Duygusal ve zihinsel faaliyetleriniz aktif ve uyumlu.
- *Mars, natal Satürn ile kare:* Çevrenizdekilere karşı katı, soğuk ve inatçısınız. Yabancılaşmaya meyillisiniz. Otorite ve aile büyükleriyle güç çekişmelerinden kaçının.

Bu örneklerden çıkan kalıplar:
- Doğrudan özellik cümlesi: "…sınız", "…yorsunuz".
- Olası olay: "…olabilir", "…gündeme gelebilir".
- Eğilim: "…meyillisiniz".
- Açık uyarı: "…kaçının", "…dikkat edin".
- Zorlayıcı açıların sonuna yapay bir olumlu cümle eklenmez.

## İçerik kuralları
- Her madde o yerleşime ya da açıya özgü olmalı. Başka bir gezegene ya da eve de uyacak genel cümleler ("enerjiniz yükselir") yazma.
- Natal metin kişiliği anlatır ("sizde"). Transit metin bir dönemi anlatır ("bu günlerde"). Solar Return metni bir yılı anlatır ("bu yıl", "gündeme gelebilir").
- Belirli akraba adı kullanma (baba, yeğen, damat). Bunların yerine "aile ve otorite figürleri", "aileye yeni bir üye" gibi genel ifadeler kullan.
- Sağlıkla ilgili maddelerde teşhis ya da kesin hüküm yok; "dikkat edin" düzeyinde kal.
- Ölüm, kaza ya da ciddi kayıp gibi korkutucu kesin hükümler yazma.
- Merkür ya da Venüs ile Güneş arasında mümkün olmayan açılar (kare, karşıt) için metin yazma.

## Teknik
- Metinler `index.html` içindeki JS nesnelerinde durur (`LIB.ps`, `LIB.tx`, `LIB.sa`, `SRH` vb.). Tırnak ve kesme işaretleri için mevcut dosyadaki biçimi koru (Türkçe ekler için ’ kullanılıyor).
- Mevcut yapıyı (dizi biçimi, anahtar adları) değiştirmeden önce sor. Ekranı bozabilir.
- Yazdıktan sonra büyük metin gruplarını `yorum-denetcisi` ajanına kontrol ettir.
