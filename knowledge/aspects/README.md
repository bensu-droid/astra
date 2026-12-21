# D. Açılar (Aspects) Modülü

Bu klasör, ASTROLOGY AI KNOWLEDGE ENGINE projesinin D. Açılar modülünü içerir. Planets, Signs ve Houses modülleriyle aynı metodolojik standartlarla (kaynak şeffaflığı, teknik/yorumsal ayrımı, otomatik tutarlılık testleri) hazırlanmıştır.

## Dosya Listesi

| Dosya | İçerik |
|---|---|
| `aspects_rules.json` | 5 Ptolemaic majör açı + 2 geleneksel minör açı + 9 az-kullanılan minör açının standardize verisi; orb metodolojisi (sabit vs. moiety); applying/separating tanımı |
| `aspect_patterns.json` | 7 ana açı deseninin (T-Square, Grand Trine, Grand Cross, Yod, Kite, Mystic Rectangle, Stellium) yapılandırılmış verisi; 12 ikincil desenin isim listesi (detaylandırılmamış) |
| `kavusum.md`, `altmislik.md`, `kare.md`, `uçgen.md`, `karsitlik.md` | 5 majör açı için ayrı dosyalar: tanım, orb, özel notlar, yorum yöntemi |
| `yarim_altmislik.md`, `quincunx.md` | 2 geleneksel minör açı için ayrı dosyalar |
| `az_kullanilan_minor_acilar.md` | 9 az-kullanılan minör açı (semisquare, sesquiquadrate, quintile, biquintile, decile, septile, biseptile, triseptile, novile) tek dosyada |
| `acilar_desenleri.md` | 7 ana açı deseninin anlatı biçiminde sunumu + genel yorum ilkeleri |
| `acilar_kaynakca.md` | Tam bibliyografya + tespit edilen kaynak hataları |
| `acilar_kalite_kontrol.md` | 6 otomatik testin sonuçları |
| `eksikler_ve_belirsizlikler_acilar.md` | Çözülmemiş sorular, araştırılmamış desenler, ertelenen kapsamlar |

## Kalite Kontrol Özeti

- **5/5 majör açı** için derece/bölüm matematiksel tutarlılığı otomatik testle doğrulandı.
- **16 açı ID'si** (5 majör + 2 geleneksel minör + 9 az-kullanılan minör) ve **7 desen ID'si** benzersizlik testinden geçti.
- **Güneş-Merkür-Venüs matematiksel kısıtı** (bu üçlünün birbirleriyle asla kare/üçgen açı yapamaması) açıkça belgelendi ve Planets modülündeki elongasyon verileriyle tutarlı.
- **1 kaynak hatası tespit edildi:** Llewellyn Encyclopedia'nın sextile/semisextile derece karışıklığı — sessizce düzeltilmedi, açıkça işaretlendi.
- **2 çözülmemiş tarihsel/metodolojik soru** bilinçli olarak açık bırakıldı: Ptolemy'nin kavuşumu açı sayıp saymadığı; septile/novile/undecile'ın neden geleneksel olarak göz ardı edildiği.

## Diğer Modüllerle Bağlantı

- Planets modülü: Merkür/Venüs'ün Güneş'e maksimum elongasyonu, kare/üçgen açı kısıtının astronomik temelini oluşturur.
- E. Natal Astrolojisi, F. Transit Astrolojisi, J. İleri Teknikler modülleri: Declination açıları, midpoint teorisi, harmonik grafikler ve transit zamanlama teknikleri bu modüllere ertelenmiştir.

## Not

Bu modülün denetimi tamamlanmadan E. Natal Astrolojisi modülüne geçilmeyecektir.
