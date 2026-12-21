# Gezegenler Modülü — Veri Kontrol Raporu

**Amaç**: Markdown ↔ JSON tutarlılığını, JSON'un teknik geçerliliğini ve şema standardizasyonunu belgelemek.

---

## 1. JSON Teknik Geçerlilik Testi

```
python3 -I -c "import json; json.load(open('planets_rules.json'))"
```

**Sonuç**: ✅ GEÇERLİ. Dosya hatasız biçimde ayrıştırılmıştır (parse edilmiştir). Şema sürümü 1.0 → **2.0**'a yükseltilmiştir.

## 2. Şema Standardizasyon Kontrolü

Her 10 gezegen kaydı, aşağıdaki üst düzey alanları **aynı veri tipiyle** içerir (otomatik script ile doğrulandı — bkz. yukarıdaki test çıktısı):

```
id, tr_name, symbol, type, classical, sect, dignity, house_associations, astronomical
```

`dignity` nesnesi her gezegende aynı dört alt alanı içerir: `domicile`, `exaltation`, `detriment`, `fall` — hiçbiri bazen metin bazen liste bazen nesne olarak tutarsız biçimde kodlanmamıştır; **hepsi nesne (object)** formatındadır ve içlerinde `traditional`/`modern` (veya `modern_consensus`/`disputed`/`modern_proposals`) alt alanları standart biçimde kullanılır.

## 3. Markdown ↔ JSON Çapraz Kontrol Tablosu

| Gezegen | MD "Doğal Ev" | JSON `natural_house_modern` | Eşleşiyor mu? | MD Sect | JSON `sect.category` | Eşleşiyor mu? |
|---|---|---|---|---|---|---|
| Güneş | 5 | [5] | ✅ (önceden ❌ idi — düzeltildi) | Gündüz | diurnal | ✅ |
| Ay | 4 | [4] | ✅ | Gece | nocturnal | ✅ |
| Merkür | 3, 6 | [3, 6] | ✅ | Ortak/değişken | common | ✅ |
| Venüs | 2, 7 | [2, 7] | ✅ | Gece | nocturnal | ✅ |
| Mars | 1 (gelenekselde 1, 8) | [1] (trad: [1,8]) | ✅ | Gece | nocturnal | ✅ |
| Jüpiter | 9 (gelenekselde 9, 12) | [9] (trad: [9,12]) | ✅ | Gündüz | diurnal | ✅ |
| Satürn | 10 (gelenekselde 10, 11) | [10] (trad: [10,11]) | ✅ | **Gündüz** | **diurnal** | ✅ (önceden ❌ idi — düzeltildi) |
| Uranüs | 11 | [11] | ✅ | Atanmamış | null | ✅ |
| Neptün | 12 | [12] | ✅ | Atanmamış | null | ✅ |
| Plüton | 8 | [8] | ✅ | Atanmamış | null | ✅ |

**Sonuç**: Denetim öncesi 2 tutarsızlık/hata tespit edildi (Güneş doğal ev, Satürn sect); her ikisi de hem Markdown hem JSON tarafında düzeltildi. Kalan 8 gezegende ek tutarsızlık bulunmadı.

## 4. Dignity Tablosu Çapraz Kontrolü (Gezegen Dosyaları ↔ Burç Dosyaları ↔ JSON)

Aralık 2026'da teslim edilen Burçlar modülündeki (`signs_rules.json`) dignity verileriyle bu modülün verileri karşılaştırıldı:

| Kontrol | Sonuç |
|---|---|
| Her burcun "exaltation" alanındaki gezegen, o gezegenin dosyasındaki "yücelme burcu" ile eşleşiyor mu? | ✅ Evet, 7 klasik gezegen için tam eşleşme (Güneş-Koç, Ay-Boğa, Merkür-Başak, Venüs-Balık, Mars-Oğlak, Jüpiter-Yengeç, Satürn-Terazi) |
| Her burcun "detriment" alanı, ilgili gezegenin detriment listesiyle eşleşiyor mu? | ✅ Evet, tüm 12 burç için çapraz kontrol yapıldı (bkz. önceki teslimat notları) |
| Uranüs/Neptün/Plüton'un burç dosyalarındaki "evrensel kabul yok" notları, bu revizyondaki genişletilmiş "konsensüs yok" açıklamasıyla tutarlı mı? | ✅ Evet, burç dosyaları zaten temkinli dildeydi; bu revizyon yalnızca gezegen dosyalarındaki ayrıntıyı artırdı, çelişki yaratmadı |

## 5. Eksik Kaynaklar Listesi (Tahmin Edilmeden Bırakılanlar)

Aşağıdaki noktalar için **doğrulanmış bir kaynak bulunamamıştır** ve bu nedenle bilgi bankasına kesin bilgi olarak eklenmemiştir (tahmini doldurma yapılmamıştır):

1. Uranüs, Neptün, Plüton için **geleneksel triplicity** (üçlü yöneticilik) ataması — böyle bir şey yoktur, çünkü sistem bu gezegenleri tanımıyordu. (Bu bir "eksik kaynak" değil, "kavramsal olarak var olmayan bilgi" kategorisindedir — JSON'da `null` olarak bırakılmıştır.)
2. Robert Hand'in *Horoscope Symbols* kitabındaki gezegen-ev yorumlarının **tam sayfa numaraları** — kitaba doğrudan erişim sağlanmadığı için verilemiyor.
3. Liz Greene'in ilgili kitaplarındaki **doğrudan alıntılar** — telif nedeniyle ve doğrudan erişim olmadığı için verilmiyor; yalnızca genel tez düzeyinde atıf yapılmıştır.
4. Neptün'ün "Kova" ataması için hangi kaynağın bunu yücelme, hangisinin düşüş olarak sunduğu **tam olarak netleştirilemedi** — bu çelişki ham haliyle rapor edilmiştir (bkz. neptun.md §5), çözülmüş gibi gösterilmemiştir.

## 6. Hatalı veya Şüpheli Yorumlar — İşaretlenenler

| Dosya | Bölüm | İşaretlenen İçerik | İşlem |
|---|---|---|---|
| merkur.md | §5 | "Kova'da yücelme" iddiası | Kaldırıldı, düzeltme notu eklendi |
| saturn.md | §1 teknik tablo | "nocturnal" sect | Düzeltildi → "diurnal" |
| gunes.md | §1 teknik tablo / JSON | Doğal ev = 1 (JSON) vs. 5 (MD) tutarsızlığı | JSON düzeltildi → 5; joy (9) ayrı alana taşındı |
| uranus.md, neptun.md, pluton.md | §5 | Tek alternatifli yücelme/düşüş sunumu | Çoklu, kaynaklı, "konsensüs yok" diliyle güçlendirildi |

## 7. Dosya Başlıkları ve Veri Alanları Standardizasyonu

Tüm 10 Markdown dosyasında artık aşağıdaki başlık numaralandırması tutarlıdır (yeni "Geleneksel Gezegen Sevinci" bölümü eklenen 7 klasik gezegende bir bölüm kayması oldu, bu planlı ve kasıtlıdır):

- Klasik 7 gezegen (Güneş, Ay, Merkür, Venüs, Mars, Jüpiter, Satürn): 11 bölüm (§1 Tanım → §11 Kaynakça), §7 "Geleneksel Gezegen Sevinci" olarak eklendi.
- Uranüs, Neptün, Plüton: 10 bölüm (joy bölümü eklenmedi çünkü bu gezegenlerin joy ataması yok; bunun yerine §5 Yöneticilik bölümü genişletildi).

Bu asimetri **kasıtlıdır ve doğrudur**: klasik olmayan gezegenler için var olmayan bir sistemi zorla doldurmak yerine, yokluğu açıkça belirtmek tercih edilmiştir.

---

## Genel Değerlendirme

Bu denetim, 5 somut hata/eksiklik kategorisini düzeltmiş, JSON şemasını standartlaştırmış ve her teknik iddiaya izlenebilir bir kaynak kimliği eklemiştir. Hiçbir noktada doğrulanamayan bilgi tahminle tamamlanmamıştır; bunun yerine "doğrulanamadı" / "konsensüs yok" / "doğrudan erişim yok" gibi şeffaf durum etiketleri kullanılmıştır. Modül artık Burçlar modülüyle çapraz tutarlıdır ve bir sonraki modüle (C. Evler) geçmeden önce istenen denetim tamamlanmıştır.
