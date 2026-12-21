# ASTROLOGY_CALCULATION_TESTS.md

## Gerçek Hesaplama Testleri — Sonuçlar

**Toplam: 12 test — Geçen: 12 — Başarısız: 0**

Bu testler, bilgi bankasında **anlatılan** hesaplama yöntem/formüllerinin (JSON/MD içinde yalnızca var olup olmadığının değil) matematiksel olarak doğru çalıştığını sentetik/gerçekçi girdilerle doğrular. Test betiği: `calc_tests.py` (bu dizinde). **Not**: Bu testler bir ephemeris/canlı astronomik hesaplama motorunu DOĞRULAMAZ — yalnızca bilgi bankasında belgelenen algoritmaların kendi içinde matematiksel olarak tutarlı/doğru olduğunu gösterir (bkz. `KNOWLEDGE_BASE_READINESS.md`, Soru B).

### Test 1: Dairesel acı farki testi — ✅ PASS

- **Giriş**: `[[[350, 10], 20], [[0, 180], 180], [[359, 1], 2], [[100, 260], 160]]`
- **Beklenen sonuç**: `[20, 180, 2, 160]`
- **Gerçekleşen sonuç**: `[20, 180, 2, 160]`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: Standart dairesel aritmetik (kucuk yay ilkesi)

### Test 2: Dairesel midpoint testi (350/10 ornegi dahil) — ✅ PASS

- **Giriş**: `[[[350, 10], 0.0], [[10, 20], 15.0], [[340, 20], 0.0], [[0, 90], 45.0]]`
- **Beklenen sonuç**: `[0.0, 15.0, 0.0, 45.0]`
- **Gerçekleşen sonuç**: `[0.0, 15.0, 0.0, 45.0]`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: advanced/midpoints_cosmobiology.md (duzeltilmis formul, 2026-12-20)

### Test 3: Antipodal midpoint belirsizligi testi — ✅ PASS

- **Giriş**: `[0.0, 180.0]`
- **Beklenen sonuç**: `iki esit-gecerli cozum (90 ve 270)`
- **Gerçekleşen sonuç**: `[90.0, 270.0]`
- **Hata toleransı**: n/a
- **Referans kaynağı**: advanced/midpoints_cosmobiology.md + relationships/composite_chart.md Co9

### Test 4: Sect: Whole-Sign yaklasikligi ile gercek ufuk yontemi sinir-durum karsilastirmasi — ✅ PASS

- **Giriş**: `{'asc_lon': 2.0, 'sun_lon': 181.0, 'whole_sign_house': 7}`
- **Beklenen sonuç**: `whole-sign (hatali) ve gercek-derece yontemi bu sinir durumda FARKLI sonuc vermelidir`
- **Gerçekleşen sonuç**: `{'whole_sign_result': 'diurnal', 'true_horizon_result': 'nocturnal', 'mismatch': True}`
- **Hata toleransı**: n/a (sinir-durum/boundary-case testi)
- **Referans kaynağı**: traditional/sect.md (duzeltilmis, 2026-12-20) -- whole-sign ev sinirlari ile gercek Yukselen derecesinin cakismadigi durum

### Test 5: Retro uclu gecis testi (kosullu mantik) — ✅ PASS

- **Giriş**: `{'caseA_natal': 8.0, 'caseB_natal': 20.0, 'retro_araligi': [1.0, 15.0]}`
- **Beklenen sonuç**: `{'caseA_expected': 3, 'caseB_expected': 1}`
- **Gerçekleşen sonuç**: `{'caseA_actual': 3, 'caseB_actual': 1}`
- **Hata toleransı**: tam sayi esitligi
- **Referans kaynağı**: transits/transit_temelleri.md §5 (duzeltilmis, 2026-12-20)

### Test 6: Transit kesinlesme tarihi testi (lineer enterpolasyon) — ✅ PASS

- **Giriş**: `{'transit_lon': 10.0, 'speed': 0.5, 'natal_lon': 15.0, 'aspect': 0}`
- **Beklenen sonuç**: `10.0`
- **Gerçekleşen sonuç**: `10.0`
- **Hata toleransı**: 1e-9 gun
- **Referans kaynağı**: transits/transit_temelleri.md §4 (orb/kesinlesme mantigi)

### Test 7: Whole Sign ev sistemi atama testi — ✅ PASS

- **Giriş**: `[[[45.0, 10.0], 2], [[10.0, 10.0], 1], [[5.0, 40.0], 12]]`
- **Beklenen sonuç**: `[2, 1, 12]`
- **Gerçekleşen sonuç**: `[2, 1, 12]`
- **Hata toleransı**: tam sayi esitligi
- **Referans kaynağı**: traditional/whole_sign_houses.md

### Test 8: Annual Profections ev/yas testi — ✅ PASS

- **Giriş**: `[0, 11, 12, 25, 36]`
- **Beklenen sonuç**: `[1, 12, 1, 2, 1]`
- **Gerçekleşen sonuç**: `[1, 12, 1, 2, 1]`
- **Hata toleransı**: tam sayi esitligi
- **Referans kaynağı**: predictive/annual_profections.md

### Test 9: Solar Return yakinsama testi (Astra uygulamasi sunRet() ile ayni mantik) — ✅ PASS

- **Giriş**: `{'natal_sun_lon': 0.3209, 'initial_guess_lon': 1.5}`
- **Beklenen sonuç**: `yakinsama: |fark| < 1e-4 derece`
- **Gerçekleşen sonuç**: `{'final_lon': 0.3209000000000515, 'offset_days': -1.1963268676284242}`
- **Hata toleransı**: 1e-4 derece
- **Referans kaynağı**: Astra index.html sunRet() fonksiyonu (bu oturumda daha once Node vm ile de test edilmisti)

### Test 10: Composite midpoint testi (Gunes) — ✅ PASS

- **Giriş**: `{'A': 10.0, 'B': 20.0}`
- **Beklenen sonuç**: `15.0`
- **Gerçekleşen sonuç**: `15.0`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: relationships/composite_chart.md §Hesaplama Yontemi

### Test 11: Composite midpoint testi (0/360 sinirini asan cift) — ✅ PASS

- **Giriş**: `{'A': 350.0, 'B': 10.0}`
- **Beklenen sonuç**: `0.0`
- **Gerçekleşen sonuç**: `0.0`
- **Hata toleransı**: 1e-9 derece
- **Referans kaynağı**: relationships/composite_chart.md + advanced/midpoints_cosmobiology.md

### Test 12: Merkur dignity dogrulama testi (Tetrabiblos referansli) — ✅ PASS

- **Giriş**: `{'domicile': ['Gemini', 'Virgo'], 'exaltation': ['Virgo'], 'detriment': ['Sagittarius', 'Pisces'], 'fall': ['Pisces']}`
- **Beklenen sonuç**: `{'exaltation_is_virgo_not_aquarius': True, 'fall_is_pisces_not_scorpio': True, 'detriment_is_sag_and_pisces': True}`
- **Gerçekleşen sonuç**: `{'exaltation_is_virgo_not_aquarius': True, 'fall_is_pisces_not_scorpio': True, 'detriment_is_sag_and_pisces': True}`
- **Hata toleransı**: tam eslesme
- **Referans kaynağı**: planets/merkur.md §5 (onceki denetim, 2026-12-18)
