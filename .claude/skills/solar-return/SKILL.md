---
name: solar-return
description: Solar Return (Güneş Dönüşü) haritası analizi ve yorumları. Yıllık Güneş dönüşü haritası yorumlanırken, SRH/SRHR metinleri yazılırken ya da sunRet/srCalc/renderSR kodu değiştirilirken kullan.
---

# Solar Return Uzmanlığı

## Kapsam
Transit Güneş'in doğumdaki tam derecesine döndüğü an için çizilen harita. Doğum gününe yakın bir zamanda gerçekleşir ve bir sonraki doğum gününe kadar, yaklaşık bir yıl geçerli sayılır. Hellenistik dönemden gelen bir yıllık tahmin tekniğidir.

## Hesaplama (uygulamada)
- `sunRet` dönüş anını kök bularak hesaplar; `srCalc` o an için haritayı kurar.
- Harita **doğum yerinde** hesaplanır. Relocation (doğum gününü başka bir yerde geçirince haritanın değişmesi) desteklenmiyor. Kullanıcı farklı bir şehirdeyse bu farkı söyle.
- Relocation evleri ve Yükselen'i değiştirir, gezegenler arası açıları değiştirmez. Relocation'ın geçerliliği astrologlar arasında tartışmalıdır; taraf tutma.

## Analiz sırası
1. **SR Yükseleni** ve onun natal haritada hangi eve düştüğü.
2. **SR Güneş'in evi:** O yıl odağın hangi hayat alanına yöneleceğinin genel göstergesi.
3. **Açısal evler (1, 4, 7, 10):** Buradaki gezegenler yılın en belirgin temaları sayılır.
4. **Stelliumlar:** Tek bir evde ya da burçta yoğunlaşma.
5. **SR–natal kavuşumları:** SR gezegenlerinin natal gezegenlerle kavuşumu güçlü gösterge kabul edilir.
6. **SR gezegenlerinin natal evlere düşüşü.**
7. **Katmanlama:** Solar Return tek başına "son söz" değildir. Profeksiyon ve transitlerle birlikte okunması önerilir (`prediktif` skill'i).

## Yorum kuralları (Bensu'nun tercihleri)
- SR yorumları **bir yılı** anlatır, kişiliği değil. Kalıcı kişilik cümleleri ("sabırsızsınız") yerine "artıyor", "gündeme gelebilir", "meyillisiniz" gibi ifadeler kullan.
- Her yerleşim için birden fazla kısa, doğrudan madde yaz (`SRH[gezegen][ev-1]`, her biri madde dizisi).
- Retro (℞) gezegen için farklı metin gerekiyorsa `SRHR[gezegen][ev-1]` kullanılır. Şu an yalnızca 4. evde Merkür ve Venüs için var.
- Belirli akraba adı kullanma. "Baba" yerine "aile ve otorite figürleri", "yeğen" ya da "damat" yerine "aileye erkek bir yeni üye katılabilir".
- 4. ev metinleri Bensu'nun kendi notlarına göre yazıldı; onları değiştirmeden önce sor.

### Bensu'nun 4. ev referans notları (özet)
- **Güneş:** Ev alma ya da ev bakma, taşınma, evde daha çok vakit.
- **Ay:** Taşınma göstergesi; geçmiş konular akla gelir; anneyle vakit.
- **Merkür:** Aileyle daha çok konuşulan bir yıl (retro değilse).
- **Venüs:** Ev dekorasyonuna ilgi, evde keyif (retro değilse).
- **Mars:** Aile içi gerilim; dışarıdaki sorunları aileye yansıtma.
- **Jüpiter:** Aileye yeni bir üye; ev ya da araba alımı.
- **Satürn:** Ailenin sorumluluğunu almak; aile ve otorite figürleriyle anlaşmazlık.
- **Uranüs:** Taşınma, ailede ani gündemler.
- **Neptün:** Aile içinde hayal kırıklığına açıklık.
- **Plüton:** Aile hayatında krizler; nedeni açılara ve konuma göre değişir.

Diğer evler için Bensu henüz not vermedi; mevcut metinler Claude tarafından yazıldı.

## Sınırlar
- Yükselen ve evler doğum saatine çok duyarlıdır. Doğum saati belirsizse SR evlerini kesin gibi yorumlama.
- Henüz yorumu olmayanlar: SR Yükselen ve SR MC için burç bazlı metinler, SR–natal açıları.

## Doğrulama
- Dönüş anı bağımsız bir algoritmayla (Meeus) dakika düzeyinde tutarlı çıkmalı. Kontrol gerekiyorsa `hesap-denetcisi` ajanını kullan.
- Metin yazımında `yorum-yazimi` skill'ini kullan.

## Kaynak notu
Ayrıntı için: `knowledge/predictive/solar_return.md` ve `.json`. Katmanlama için `knowledge/predictive/annual_profections.md`. 4. ev notları Bensu'nun kendi notlarıdır.
