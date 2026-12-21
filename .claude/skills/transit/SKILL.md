---
name: transit
description: Transit analizi ve transit takvimi. Gökyüzündeki gezegenlerin doğum haritasına yaptığı açılar yorumlanırken, LIB.tx metinleri yazılırken ya da evAt/startsOn/winOf/moonWin/dayScore kodu değiştirilirken kullan.
---

# Transit Uzmanlığı

## Kapsam
Hareket eden gezegenlerin (transit) natal noktalara yaptığı açılar; bunların başlangıç, tam isabet ve bitiş zamanları; takvimde gösterimi ve yorumu. Uzun süreli dış gezegen transitleri (`renderUzun`) de buna dahildir.

## Uygulamadaki mantık (bozma)
- Bir transit takvimde yalnızca **başladığı gün** gösterilir. Başlangıç tanımı: dün 20:00'de orb dışında, bugün 20:00'de orb içinde.
- Ay çok hızlı hareket ettiği için tek örnekle taranmaz. `moonWin` yarım saatlik örnekleme ve ikiye bölme yöntemiyle giriş, tam isabet ve çıkış anını bulur, süreyi saat olarak gösterir. Ay'ın kendi doğum konumuna dönüşü (Ay Dönümü) de bu yolla bulunur.
- Takvim rengi açı türüne göredir: kavuşum, sekstil ve üçgen yeşil; kare ve karşıt kırmızı. Transit olmayan günler boştur.
- Yorum anahtarı `LIB.tx["Transit|Natal|kategori"]` biçimindedir. Kategori `kavuşum`, `uyumlu` ya da `zorlayıcı` olur. Sıra önemlidir: önce transit gezegen, sonra natal nokta.

## Analiz sırası
1. **Hangi gezegen:** Yavaş gezegenler (Satürn, Uranüs, Neptün, Plüton) haftalar ya da aylar sürer ve hayat dönemlerini belirler. Hızlı gezegenler (Ay, Güneş, Merkür, Venüs, Mars) günler ya da saatler sürer.
2. **Hangi natal nokta:** Işıklara ve açılara (ASC, MC) yapılan transitler daha belirgindir.
3. **Açının türü ve aşaması:** Yaklaşan (applying) mı uzaklaşan (separating) mı? Tam isabet ne zaman?
4. **Retro döngüleri:** Yavaş gezegenler bir noktaya bir, iki ya da üç kez temas edebilir. "Her zaman üç kez geçer" kuralı yanlıştır; kaç geçiş olduğu gerçek harekete bakılarak bulunur.
5. **Bağlam:** Transit, natal vaadi tetikler; natalde olmayan bir şeyi yaratmaz. Doğum haritasındaki durumla birlikte yorumla.

## Önemli döngüler (yaklaşık; kuşağa göre değişir)
- Satürn dönüşü ~29–30 yaş. Aradaki kareler ve karşıtlık ~7 yıllık aralıklarla gelir.
- Jüpiter dönüşü ~12 yılda bir.
- Orta yaş kümesi: Plüton karesi, Neptün karesi, Uranüs karşıtlığı. Dış gezegenlerin yörüngeleri eliptik olduğu için bunların yaşı kuşaktan kuşağa değişir; sabit yaş verme.

## Teknik kurallar
- Orb için tek bir standart yok. Uygulama `ORB` dizisini kullanır (şu an her gezegen için 3°).
- Tam isabet tarihi sabit hızla tahmin edilmez; gerçek konumlar üzerinden kök bularak hesaplanır. `winOf` ve `exactIn` bunu yapar.
- 0°/360° sınırını geçen açılara dikkat et. Açısal mesafe her zaman 0–180° aralığına katlanır.

## Sık hatalar
- Her gün bir yavaş gezegen transiti göstermek. Yavaş gezegen transitleri yalnızca başladıkları gün görünmeli.
- Ay transitlerini tek bir günlük örnekle aramak; kısa pencereler kaçar.
- Transit ile natal yorumu birbirine karıştırmak: transit metni "şu dönemde" der, natal metin "sizde" der.

## Doğrulama
- Transit motorunu değiştirirsen birkaç bilinen tarih için sonucu Node.js ile simüle et: süre, periyot ve başlangıç günü mantıklı mı? Ay için örneğin Ay Dönümü yaklaşık 27,3 günde bir gelmeli.
- Sayısal kontrol gerekiyorsa `hesap-denetcisi` ajanını kullan.
- Yorum metni için `yorum-yazimi` skill'ini kullan.

## Kaynak notu
Ayrıntı için: `knowledge/transits/` (temeller, Satürn/Jüpiter/Chiron dönüşleri, orta yaş kümesi), orb tartışması için `knowledge/aspects/aspects_rules.json`. Hesaplama testleri: `knowledge/_audit_2026-12-21/`.
