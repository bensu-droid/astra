# C. Evler (Houses) Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin C. Evler modülünü içerir. Planets ve Signs modülleriyle aynı metodolojik standartlarla (kaynak şeffaflığı, teknik/yorumsal ayrımı, otomatik tutarlılık testleri) hazırlanmıştır.

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `house_systems.json` | 8 ev hesaplama sisteminin (Whole Sign, Equal, Porphyry, Alcabitius, Regiomontanus, Campanus, Placidus, Koch) matematiksel mantığı ve tarihsel kökeni; 5 sistem (Morinus, Topocentric, Meridian, Vehlow, Krusinski-Pisa-Goelzer) adı geçmekle birlikte detaylandırılmamış olarak işaretli |
| `houses_rules.json` | 12 evin standardize edilmiş teknik verileri: doğal burç/yönetici (geleneksel+modern), angularity sınıfı, Helenistik isim, gezegen sevinci (joy) |
| `1_ev.md` – `12_ev.md` | Her ev için: tanım/teknik tablo, temel anlam, özel notlar (ikili yönetici uyarıları, kaynak çelişkileri), ev sistemine göre hesaplama notu, natal yorum yöntemi, kaynakça |
| `evler_kaynakca.md` | Tam bibliyografya: doğrudan erişilen kaynaklar, ikincil/doğrulanmamış kaynaklar, henüz erişilmemiş birincil metinler, disputed historical note |
| `evler_kalite_kontrol.md` | 7 otomatik testin (JSON geçerliliği, schema tutarlılığı, angularity tutarlılığı, burç sıralaması, inter-modül yönetici tutarlılığı, joy çakışma testi, MD/JSON çapraz kontrol) sonuçları |
| `eksikler_ve_belirsizlikler_evler.md` | Çözülmemiş kaynak çelişkileri, araştırılmamış ev sistemleri, erişilmemiş birincil metinler, ertelenen kapsamlar |

## Her Ev Dosyasının Yapısı

1. Tanım ve Teknik Bilgiler (tablo: doğal burç/yönetici, angularity, Helenistik isim, joy, kişisel/kişilerarası)
2. Temel Anlam
3. Özel notlar (ikili yönetici uyarısı, kaynak çelişkisi, vb. — evden eve değişir)
4. Ev Sistemine Göre Hesaplama
5. Natal Yorum Yöntemi
6. Kaynakça

## Kalite Kontrol Özeti

- **12/12 ev** için schema-tutarlı JSON verisi ve bağımsız Markdown dosyası mevcut.
- **Angularity sınıflandırması** (Angular 1-4-7-10 / Succedent 2-5-8-11 / Cadent 3-6-9-12) otomatik test ile doğrulandı.
- **8., 11. ve 12. evlerin ikili (geleneksel/modern) yöneticileri**, Burçlar modülündeki Akrep/Kova/Balık dosyalarıyla birebir çapraz kontrol edilerek tutarlılığı doğrulandı.
- **Gezegen sevinci (joy) ataması** 7 klasik gezegen için çakışmasız doğrulandı ve Planets modülündeki ilgili gezegen dosyalarıyla (örn. Ay'ın 3. evdeki seviniciyle `ay.md`) tutarlıdır.
- **2 kaynak çelişkisi** (2./8. ev Helenistik isimlendirmesi; Ptolemy'nin ev-sistemi tarihindeki rolü) bilinçli olarak ÇÖZÜLMEMİŞ bırakıldı ve her iki tarafı da belgelendi.
- **5 ev sistemi** (Morinus, Topocentric, Meridian, Vehlow, Krusinski-Pisa-Goelzer) adı geçmekle birlikte tam matematiksel detayı işlenmedi — bilinçli eksiklik olarak işaretlendi.

## Diğer Modüllerle Bağlantı

- Planets modülü: gezegen sevinci (joy) verileri, her ev dosyasında ilgili gezegen dosyasına (`ay.md`, vb.) referans verilerek çapraz kontrol edildi.
- Signs modülü: 8., 11., 12. evlerin ikili yöneticileri, Akrep/Kova/Balık burç dosyalarıyla tutarlılığı doğrulanarak bağlandı.
- D. Açılar, E. Natal Astrolojisi, H. İlişki Astrolojisi modülleri: ertelenen kapsamlar (intercepted sign analizi, accidental/essential dignity etkileşimi, 12×12 sinastri matrisi) bu modüllere bırakıldı.
