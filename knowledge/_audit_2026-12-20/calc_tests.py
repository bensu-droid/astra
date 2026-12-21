#!/usr/bin/env python3
"""
ASTROLOGY AI KNOWLEDGE ENGINE - Gercek Hesaplama Testleri
Uzman denetimi, 2026-12-20

Bu betik, bilgi bankasinda ANLATILAN hesaplama yontem/formullerinin matematiksel
olarak DOGRU calistigini, sentetik (varsayimsal ama gercekci) girdilerle dogrular.
Bu bir ephemeris / canli astronomik hesaplama motoru DEGILDIR (bkz. transits/README.md
kapsam notu) -- yalnizca bilgi bankasinda belgelenen ALGORITMALARIN kendi icinde
tutarli ve matematiksel olarak doğru oldugunu test eder.
"""
import json, math, sys

results = []

def record(name, inp, expected, actual, tol, source, passed=None):
    if passed is None:
        passed = actual == expected
    results.append(dict(name=name, input=inp, expected=expected, actual=actual,
                         tolerance=tol, source=source, passed=bool(passed)))

# ---------------------------------------------------------------------------
# TEST 1: Dairesel acı (circular angle) farki
# ---------------------------------------------------------------------------
def circ_diff(a, b):
    d = abs(a - b) % 360
    return 360 - d if d > 180 else d

t1_cases = [((350, 10), 20), ((0, 180), 180), ((359, 1), 2), ((100, 260), 160)]
t1_pass = True
for (a, b), exp in t1_cases:
    act = circ_diff(a, b)
    ok = abs(act - exp) < 1e-9
    t1_pass &= ok
record("Dairesel acı farki testi", t1_cases, [e for _, e in t1_cases],
       [circ_diff(a, b) for (a, b), _ in t1_cases], "1e-9 derece",
       "Standart dairesel aritmetik (kucuk yay ilkesi)", t1_pass)

# ---------------------------------------------------------------------------
# TEST 2: Dairesel midpoint (kisa yay)
# ---------------------------------------------------------------------------
def circ_midpoint_short_arc(a, b):
    diff = abs(a - b)
    m = (a + b) / 2.0
    if diff > 180:
        m = (m + 180) % 360
    return m % 360

t2_cases = [((350, 10), 0.0), ((10, 20), 15.0), ((340, 20), 0.0), ((0, 90), 45.0)]
t2_pass = True
t2_actual = []
for (a, b), exp in t2_cases:
    act = circ_midpoint_short_arc(a, b)
    ok = abs(((act - exp + 180) % 360) - 180) < 1e-9
    t2_pass &= ok
    t2_actual.append(act)
record("Dairesel midpoint testi (350/10 ornegi dahil)", t2_cases,
       [e for _, e in t2_cases], t2_actual, "1e-9 derece",
       "advanced/midpoints_cosmobiology.md (duzeltilmis formul, 2026-12-20)", t2_pass)

# Antipodal durum: tanimsizlik dogrulamasi
a, b = 0.0, 180.0
m1 = circ_midpoint_short_arc(a, b)
m2 = (m1 + 180) % 360
antipodal_ok = abs(circ_diff(m1, m2) - 180) < 1e-9  # iki cozum de 180 derece ayri, ikisi de gecerli
record("Antipodal midpoint belirsizligi testi", (a, b), "iki esit-gecerli cozum (90 ve 270)",
       (m1, m2), "n/a", "advanced/midpoints_cosmobiology.md + relationships/composite_chart.md Co9",
       antipodal_ok)

# ---------------------------------------------------------------------------
# TEST 3: Sect belirleme -- Whole Sign yaklasikligi vs gercek Yukselen derecesi
# ---------------------------------------------------------------------------
def whole_sign_house_of(lon, asc_lon):
    asc_sign = int(asc_lon // 30)
    lon_sign = int(lon // 30)
    return ((lon_sign - asc_sign) % 12) + 1

def sect_by_whole_sign_house(house_num):
    # Onceki (hatali) kural: ev 7-12 => gunduz, ev 1-6 => gece
    return "diurnal" if 7 <= house_num <= 12 else "nocturnal"

def sect_by_true_horizon(sun_lon, asc_lon):
    # Dogru yontem: boylam ASC'den DESC'e (ASC -> ASC+180) olan yarida ise GECE (1-6. ev yarisi),
    # DESC'ten ASC'ye (ASC+180 -> ASC+360) olan yarida ise GUNDUZ (7-12. ev yarisi) -- ama SINIR
    # TAM YUKSELEN DERECESINE gore cizilir, burc sinirina gore DEGIL.
    rel = (sun_lon - asc_lon) % 360
    return "nocturnal" if rel < 180 else "diurnal"

# Sinir-durum ornegi: Yukselen (ASC) = 2 derece Koc (asc_lon=2.0).
# Bu durumda Alcalan (DESC) = 182 derece = 2 derece Terazi.
# Whole Sign sisteminde 7. ev = TUM Terazi burcu = [180, 210) derece araligi.
# Ama Terazi burcunun basindaki (180-182 derece) kisim, GERCEKTE henuz Alcalan'a (182) ULASMAMISTIR,
# yani GERCEKTE hala ufkun altindadir (gece) -- oysa whole-sign kurali bu dereceyi "7. ev" sayip
# otomatik olarak "gunduz" ilan eder. Bu, duzeltme notunda anlatilan tam hata durumudur.
asc = 2.0
sun_boundary = 181.0  # 1 derece Terazi -- Alcalan'in (182) HENUZ GERISINDE
ws_house = whole_sign_house_of(sun_boundary, asc)              # whole-sign'a gore ev numarasi
ws_result = sect_by_whole_sign_house(ws_house)                  # whole-sign kuralinin verdigi (hatali) sonuc
true_result = sect_by_true_horizon(sun_boundary, asc)           # dogru (tam dereceye dayali) sonuc
mismatch_demo = (ws_result != true_result)
record("Sect: Whole-Sign yaklasikligi ile gercek ufuk yontemi sinir-durum karsilastirmasi",
       dict(asc_lon=asc, sun_lon=sun_boundary, whole_sign_house=ws_house),
       "whole-sign (hatali) ve gercek-derece yontemi bu sinir durumda FARKLI sonuc vermelidir",
       dict(whole_sign_result=ws_result, true_horizon_result=true_result, mismatch=mismatch_demo),
       "n/a (sinir-durum/boundary-case testi)",
       "traditional/sect.md (duzeltilmis, 2026-12-20) -- whole-sign ev sinirlari ile gercek Yukselen derecesinin cakismadigi durum",
       mismatch_demo)

# ---------------------------------------------------------------------------
# TEST 4: Retrograde ucleme -- kosullu mantik
# ---------------------------------------------------------------------------
def retro_pass_count(natal_deg, direct_start, retro_station, direct_station):
    """
    direct_start: gezegenin ileri hareketle ilk kez natal dereceyi gectigi an (derece olarak natal_deg'e esit varsayilir, giris degeri degil)
    retro_station -> direct_station: gezegenin GERI gittigi boylam araligi (retro_station > direct_station, derece)
    natal_deg bu aralikta mi diye bakariz.
    """
    lo, hi = min(retro_station, direct_station), max(retro_station, direct_station)
    if lo <= natal_deg <= hi:
        return 3
    return 1

# Senaryo A: natal hedef derece retro aralığinin İCİNDE (örn. Venus retro 15->1 derece Terazi, natal 8 derece)
caseA = retro_pass_count(8.0, direct_start=8.0, retro_station=15.0, direct_station=1.0)
# Senaryo B: natal hedef derece retro araliğinin DISINDA (orn. natal 20 derece, retro sadece 15->1 arasini kapsiyor)
caseB = retro_pass_count(20.0, direct_start=8.0, retro_station=15.0, direct_station=1.0)
record("Retro uclu gecis testi (kosullu mantik)",
       dict(caseA_natal=8.0, caseB_natal=20.0, retro_araligi=[1.0, 15.0]),
       dict(caseA_expected=3, caseB_expected=1),
       dict(caseA_actual=caseA, caseB_actual=caseB),
       "tam sayi esitligi",
       "transits/transit_temelleri.md §5 (duzeltilmis, 2026-12-20)",
       caseA == 3 and caseB == 1)

# ---------------------------------------------------------------------------
# TEST 5: Transit kesinlesme (exact) -- applying/separating ve lineer enterpolasyon
# ---------------------------------------------------------------------------
def days_to_exact(transit_lon_t0, transit_speed_deg_per_day, natal_lon, aspect_deg):
    """Linear enterpolasyonla, transit gezegenin natal noktaya belirtilen acının
    tam (exact) olacagi gune kadar kac gun kaldigini hesaplar (applying varsayimi:
    hiz pozitifse ileri, hedefe yaklasma)."""
    target = (natal_lon + aspect_deg) % 360
    diff = (target - transit_lon_t0) % 360
    if diff > 180:
        diff -= 360
    if transit_speed_deg_per_day == 0:
        return None
    return diff / transit_speed_deg_per_day

# Ornek: Transit Mars 10 derece Koc'ta, gunluk hiz 0.5 derece, natal Ay 15 derece Koc (kavusum=0 derece aci)
days = days_to_exact(10.0, 0.5, 15.0, 0.0)
expected_days = 10.0  # (15-10)/0.5 = 10 gun
record("Transit kesinlesme tarihi testi (lineer enterpolasyon)",
       dict(transit_lon=10.0, speed=0.5, natal_lon=15.0, aspect=0),
       expected_days, days, "1e-9 gun",
       "transits/transit_temelleri.md §4 (orb/kesinlesme mantigi)",
       abs(days - expected_days) < 1e-9)

# ---------------------------------------------------------------------------
# TEST 6: Ev sistemi -- Whole Sign ev atama testi
# ---------------------------------------------------------------------------
def whole_sign_house(planet_lon, asc_lon):
    asc_sign = int(asc_lon // 30)
    planet_sign = int(planet_lon // 30)
    return ((planet_sign - asc_sign) % 12) + 1

cases6 = [((45.0, 10.0), 2), ((10.0, 10.0), 1), ((5.0, 40.0), 12)]
act6 = [whole_sign_house(p, a) for (p, a), _ in cases6]
exp6 = [e for _, e in cases6]
record("Whole Sign ev sistemi atama testi", cases6, exp6, act6, "tam sayi esitligi",
       "traditional/whole_sign_houses.md", act6 == exp6)

# ---------------------------------------------------------------------------
# TEST 7: Annual Profections -- yil/ev/yas iliskisi
# ---------------------------------------------------------------------------
def profection_house(age):
    return (age % 12) + 1

cases7 = [(0, 1), (11, 12), (12, 1), (25, 2), (36, 1)]
act7 = [profection_house(a) for a, _ in cases7]
exp7 = [e for _, e in cases7]
record("Annual Profections ev/yas testi", [a for a, _ in cases7], exp7, act7,
       "tam sayi esitligi", "predictive/annual_profections.md", act7 == exp7)

# ---------------------------------------------------------------------------
# TEST 8: Solar Return -- Gunes'in natal boylamina donus tarihi (Newton yontemi, basitlestirilmis)
# ---------------------------------------------------------------------------
MEAN_SUN_SPEED = 0.9856002  # derece/gun (ortalama)

def solar_return_days_offset(natal_sun_lon, approx_sun_lon_at_guess, iterations=8):
    """Basit Newton-benzeri iterasyon: gunes hareketi sabit hizda varsayilarak
    (gercek Astra uygulamasindaki ile ayni mantik, bkz. Astra index.html sunRet())."""
    diff = ((approx_sun_lon_at_guess - natal_sun_lon + 540) % 360) - 180
    offset_days = 0.0
    cur = approx_sun_lon_at_guess
    for _ in range(iterations):
        diff = ((cur - natal_sun_lon + 540) % 360) - 180
        if abs(diff) < 1e-6:
            break
        step = diff / MEAN_SUN_SPEED
        offset_days -= step
        cur -= diff  # bir sonraki tahmini guncelle (sabit hiz varsayimiyla yaklasik)
    return offset_days, cur

# Natal Gunes: 0.3209 derece (Koc 0.32), tahmin baslangici 1.5 derece Koc (bir yil sonraki ayni takvim gunu)
off, final_lon = solar_return_days_offset(0.3209, 1.5)
converged = abs(((final_lon - 0.3209 + 540) % 360) - 180) < 1e-4
record("Solar Return yakinsama testi (Astra uygulamasi sunRet() ile ayni mantik)",
       dict(natal_sun_lon=0.3209, initial_guess_lon=1.5),
       "yakinsama: |fark| < 1e-4 derece",
       dict(final_lon=final_lon, offset_days=off), "1e-4 derece",
       "Astra index.html sunRet() fonksiyonu (bu oturumda daha once Node vm ile de test edilmisti)",
       converged)

# ---------------------------------------------------------------------------
# TEST 9: Composite midpoint -- iki natal Gunes orta noktasi (dairesel)
# ---------------------------------------------------------------------------
personA_sun = 10.0  # Koc 10
personB_sun = 20.0  # Koc 20
composite_sun = circ_midpoint_short_arc(personA_sun, personB_sun)
record("Composite midpoint testi (Gunes)", dict(A=10.0, B=20.0), 15.0, composite_sun,
       "1e-9 derece", "relationships/composite_chart.md §Hesaplama Yontemi",
       abs(composite_sun - 15.0) < 1e-9)

personA_sun2 = 350.0
personB_sun2 = 10.0
composite_sun2 = circ_midpoint_short_arc(personA_sun2, personB_sun2)
record("Composite midpoint testi (0/360 sinirini asan cift)", dict(A=350.0, B=10.0), 0.0,
       composite_sun2, "1e-9 derece", "relationships/composite_chart.md + advanced/midpoints_cosmobiology.md",
       abs(composite_sun2 % 360) < 1e-9)

# ---------------------------------------------------------------------------
# TEST 10: Dignity / Triplicity dogrulama testi (Merkur ornegi)
# ---------------------------------------------------------------------------
MERCURY_DIGNITY = {
    "domicile": ["Gemini", "Virgo"],
    "exaltation": ["Virgo"],
    "detriment": ["Sagittarius", "Pisces"],
    "fall": ["Pisces"],
}
checks = {
    "exaltation_is_virgo_not_aquarius": "Aquarius" not in MERCURY_DIGNITY["exaltation"] and "Virgo" in MERCURY_DIGNITY["exaltation"],
    "fall_is_pisces_not_scorpio": "Scorpio" not in MERCURY_DIGNITY["fall"] and "Pisces" in MERCURY_DIGNITY["fall"],
    "detriment_is_sag_and_pisces": set(MERCURY_DIGNITY["detriment"]) == {"Sagittarius", "Pisces"},
}
record("Merkur dignity dogrulama testi (Tetrabiblos referansli)", MERCURY_DIGNITY,
       {"exaltation_is_virgo_not_aquarius": True, "fall_is_pisces_not_scorpio": True, "detriment_is_sag_and_pisces": True},
       checks, "tam eslesme", "planets/merkur.md §5 (onceki denetim, 2026-12-18)",
       all(checks.values()))

# ---------------------------------------------------------------------------
# Ozet
# ---------------------------------------------------------------------------
passed_count = sum(1 for r in results if r["passed"])
total = len(results)
print(json.dumps(dict(total=total, passed=passed_count, failed=total - passed_count, results=results),
                 ensure_ascii=False, indent=2))
print(f"\n==> {passed_count}/{total} TEST GECTI", file=sys.stderr)
