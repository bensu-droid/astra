# Evler (Houses) Modülü — Kalite Kontrol Raporu

**Tarih:** 2026-12-18

## 1. JSON Geçerliliği

`python3 -I -c` ile `house_systems.json` ve `houses_rules.json` ayrı ayrı ve birlikte yüklendi — **PASS**, her ikisi de geçerli JSON.

## 2. Schema Tutarlılığı

`houses_rules.json` içindeki 12 ev nesnesinin tamamı aynı anahtar setine sahip: `number, tr_name, latin_angle, natural_sign, natural_ruler_traditional, natural_ruler_modern, angularity, personal_or_interpersonal, hellenistic_name, core_themes, dispositor_note`. **PASS** — eksik/fazla alan yok.

## 3. Ev Numaralandırma ve Benzersizlik

1'den 12'ye kadar tüm ev numaraları mevcut, tekrar yok. **PASS**

## 4. Angularity Sınıflandırma Tutarlılığı

Her evin kendi `angularity` alanı, `angularity_classification` bloğundaki grup listeleriyle çapraz kontrol edildi (örn. 1. ev hem kendi alanında hem de `angular.houses` listesinde yer alıyor). **PASS** — 12/12 ev tutarlı.

## 5. Doğal Burç Sıralaması

12 evin doğal burçları, zodyak sırasıyla (Koç→Boğa→...→Balık) birebir örtüşüyor şekilde doğrulandı. **PASS**

## 6. Geleneksel/Modern Yönetici Tutarlılığı (İnter-Modül Çapraz Kontrol)

Evlerin doğal yöneticileri, Burçlar modülündeki (`signs/burclar_duzeltilmis_veriler.json`) domicile atamalarıyla çapraz kontrol edildi:

| Ev | Burç | Geleneksel | Modern | Burçlar Modülüyle Tutarlı mı? |
|---|---|---|---|---|
| 8 | Akrep | Mars | Plüton | ✅ (bkz. `akrep.md`) |
| 11 | Kova | Satürn | Uranüs | ✅ (bkz. `kova.md`) |
| 12 | Balık | Jüpiter | Neptün | ✅ (bkz. `balik.md`) |

**PASS** — tüm ikili yönetici atamaları iki modül arasında birebir tutarlı.

## 7. Gezegen Sevinci (Joy) Ataması Çakışma Testi

7 klasik gezegenin ev-joy atamaları test edildi: Merkür→1, Ay→3, Venüs→5, Mars→6, Güneş→9, Jüpiter→11, Satürn→12. Hiçbir çakışma yok (her gezegen tam olarak bir eve atanmış), ve bu atama Brennan'ın (HM1) birincil kaynağıyla birebir örtüşüyor. **PASS** (7/7)

## 8. Markdown ↔ JSON Çapraz Kontrol

12 adet `{N}_ev.md` dosyasının tamamı mevcut ve her biri `houses_rules.json`'daki ilgili ev nesnesiyle (doğal burç, yönetici, angularity, Helenistik isim) tutarlı içerik taşıyor. **PASS**

## 9. Kaynak Şeffaflığı

- Her teknik iddia bir kaynak koduna (H1-H5, HM1-HM5) bağlanmıştır.
- Hiçbir derece/sayı/alıntı uydurulmamıştır.
- İkincil/doğrulanmamış kaynak (HM5) açıkça işaretlenmiş ve yalnızca kaynaklar arası çelişkiyi belgelemek için kullanılmıştır, asla tek başına "doğrulanmış gerçek" olarak sunulmamıştır.

## 10. Açık Kalan Boşluklar (Bilinçli Olarak Doldurulmamış)

Bkz. `eksikler_ve_belirsizlikler_evler.md` — özetle: (a) 2. ve 8. evin Helenistik isimlendirmesi kaynaklar arasında çelişkili ve çözülmemiş; (b) Ptolemy'nin ev sistemi tarihindeki rolü (Equal House'un mucidi mi, yoksa Whole Sign'dan bir ayrışma noktası mı) tartışmalı ve çözülmemiş; (c) Morinus, Topocentric, Meridian, Vehlow, Krusinski-Pisa-Goelzer sistemleri tam matematiksel detaylarıyla işlenmemiş; (d) Dorotheus/Valens/Ptolemy'nin birincil metinlerine bu oturumda doğrudan erişilmemiş (yalnızca ikincil literatür aracılığıyla atıf yapılmış); (e) 12×12 tam sinastri/ev-üstüne-ev matrisi H. (İlişki Astrolojisi) modülüne ertelenmiştir.

## Sonuç

Evler modülü için planlanan tüm otomatik tutarlılık testleri (7/7 ana test + MD/JSON çapraz kontrolü) başarıyla geçmiştir. Modül, Planets ve Signs modülleriyle aynı titizlik standardında, kaynak şeffaflığı korunarak tamamlanmıştır.
