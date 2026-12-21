---
name: natal-harita
description: Doğum haritası (natal) analizi ve natal yorum metinleri. Bir doğum haritası yorumlanırken, LIB.ps/ph/hs/asp metinleri yazılırken ya da doğum haritası ekranı değiştirilirken kullan.
---

# Natal Harita Uzmanlığı

## Kapsam
Doğum anındaki gökyüzü haritası: gezegenlerin burç ve ev konumları, gezegenler arası açılar, Yükselen ve MC, harita yöneticisi, element ve nitelik dengesi, harita şekli, dispozitör zinciri.
Kapsam dışı: zamanlama (transit, ilerletme, profeksiyon). Bunlar için `transit` ve `prediktif` skill'leri var.

## Analiz sırası
1. **Veri kontrolü:** Tarih, saat, yer ve saat dilimi var mı? Saat bilinmiyorsa Yükselen, MC, evler ve Ay'ın derecesi güvenilmez; bunu açıkça söyle. Ay o gün burç değiştiriyorsa iki ihtimali de belirt.
2. **Sect (gündüz/gece doğumu):** Güneş'in gerçek ufkun üstünde olup olmadığına bakılır. Güneş'in hangi evde olduğu yalnızca yaklaşıktır; ufka çok yakın doğumlarda kesin karar verilemez. Gündüz takımı Güneş, Jüpiter, Satürn; gece takımı Ay, Venüs, Mars. Bu ayrım geleneksel tekniktir, modern yoruma etiketlemeden karıştırma.
3. **Yükselen ve harita yöneticisi:** Yükselen burcu, yöneticisinin burcu, evi ve durumu.
4. **Işıklar:** Güneş ve Ay'ın burç, ev ve açıları.
5. **Kişisel gezegenler:** Merkür, Venüs, Mars; sonra Jüpiter ve Satürn; en son kuşak gezegenleri (Uranüs, Neptün, Plüton). Kuşak gezegenlerinin burcu aynı yıllarda doğan herkeste aynıdır. Bu yüzden kişisel yorumda evleri ve açıları öne alınır.
6. **Açılar:** Önce ışıklara ve açılara (ASC/MC) yapılan, dar orblu majör açılar. Açı desenleri (T-kare, büyük üçgen vb.) ancak desendeki bütün açılar orb içindeyse geçerlidir.
7. **Sentez:** Tekrarlayan temalar öne çıkar. Çelişen göstergeler gizlenmez, ikisi de söylenir.

## Teknik kurallar
- **Ev sistemi:** Uygulama Placidus kullanır. Whole Sign'a dayanan bir geleneksel kural kullanacaksan bunu belirt.
- **Orb:** Tek bir evrensel standart yok. Uygulamanın kullandığı değerler koddaki `ASP` dizisindedir; yorumda başka değer varsayma.
- **Yöneticilik:** Geleneksel (Satürn–Kova, Jüpiter–Balık, Mars–Akrep) ile modern (Uranüs, Neptün, Plüton) yöneticilik ayrı etiketlenir. İkisi birlikte kullanılacaksa hangisinin nerede kullanıldığı yazılır.
- **Dignity (asalet):** Yönetici, yücelim, düşüş ve zarar konumları geleneksel sistemdir. Modern "doğal ev" eşleştirmesiyle (Koç = 1. ev gibi) karıştırılmaz.
- **Karşılıklı ağırlama:** İki gezegenin birbirinin burcunda olmasıdır. Üç ya da daha fazla gezegenden oluşan kapalı döngüler ayrı bir terimdir.
- **Merkür ve Venüs:** Güneş'ten belirli bir açıdan fazla uzaklaşamazlar (Merkür ~28°, Venüs ~47°). Bu yüzden Güneş ile kare ya da karşıt açı yapmaları mümkün değildir. Bu kombinasyonlar için metin yazma.

## Sık hatalar
- Saati bilinmeyen haritada ev ya da Yükselen yorumu yapmak.
- Kuşak gezegeninin burcunu kişisel özellik gibi yorumlamak.
- Gevşek orblarla açı deseni "bulmak".
- Tek bir astroloğun görüşünü evrensel kural gibi sunmak.

## Doğrulama
- Her dereceyi ve açıyı koddan ya da hesaplamadan al, ezberden yazma.
- Yorum metni yazılacaksa `yorum-yazimi` skill'ini kullan.
- Teknik bir kuraldan emin değilsen kesin gibi yazma; "kaynaklar arasında farklılık var" de ya da `kaynak-arastirmaci` ajanına araştırt.

## Kaynak notu
Ayrıntı için (gerektiğinde, yalnızca ilgili dosyayı oku): `knowledge/natal/`, `knowledge/planets/`, `knowledge/signs/`, `knowledge/houses/`, `knowledge/aspects/`, geleneksel kurallar için `knowledge/traditional/` (sect, yöneticilik, Whole Sign). Dizin: `knowledge/INDEX.md`.
