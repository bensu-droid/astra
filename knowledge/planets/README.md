# Modül A: Gezegenler (Planets)

Astroloji AI Knowledge Engine projesinin ilk pilot modülü. Batı astrolojisindeki 10 gezegenin (Güneş–Plüton) kapsamlı, kaynaklı bilgi tabanını içerir.

## İçerik

| Dosya | İçerik |
|---|---|
| `gunes.md` | Güneş — tanım, 12 burç, 12 ev, açılar, dignity, retro istisnası, transit, kaynakça |
| `ay.md` | Ay — aynı yapı |
| `merkur.md` | Merkür — aynı yapı + yücelme burcu ekol farkı notu |
| `venus.md` | Venüs — aynı yapı |
| `mars.md` | Mars — aynı yapı + Akrep yöneticiliği (geleneksel/modern) notu |
| `jupiter.md` | Jüpiter — aynı yapı + Balık yöneticiliği notu |
| `saturn.md` | Satürn — aynı yapı + Kova yöneticiliği notu |
| `uranus.md` | Uranüs — kuşak/kişisel katman ayrımı + geleneksel astrolojide yokluğu |
| `neptun.md` | Neptün — aynı yapı |
| `pluton.md` | Plüton — aynı yapı + doğrulanmamış dignity notu |
| `planets_rules.json` | Hesaplama gerektiren teknik veriler (dignity, hız, döngü, orb) — RAG/vektör veritabanına doğrudan aktarılabilir yapılandırılmış format |
| `eksikler_ve_belirsizlikler.md` | Ekoller arası farklılıklar, doğrulanmamış bilgiler, sonraki aşamaya bırakılan konular |
| `gezegenler_uzman_denetim_raporu.md` | **(2026-12-18 uzman denetimi)** Tespit edilen teknik hatalar ve düzeltmeleri |
| `gezegenler_duzeltilmis_kaynaklar.md` | **(2026-12-18 uzman denetimi)** Tam bibliyografik detay, erişim durumu, kaynak kalitesi hiyerarşisi |
| `gezegenler_veri_kontrol_raporu.md` | **(2026-12-18 uzman denetimi)** MD↔JSON tutarlılık kontrolü, şema standardizasyonu |

## Her Markdown Dosyasının Yapısı

1. Tanım ve Teknik Bilgiler (tablo)
2. 12 Burçta Yerleşim
3. 12 Evde Yerleşim
4. Diğer Gezegenlerle Açılar — Yorumlama İlkeleri
5. Yöneticilik ve Asalet (Dignity)
6. Retro / Durağan Hareket
7. Transit Yorumlama Yöntemi
8. Örnekler
9. İstisnalar ve Dikkat Noktaları
10. Kaynakça

Bu yapı, RAG sistemi için her bölümün ayrı bir "chunk" olarak vektörleştirilmesine uygundur (başlıklar `##` ile ayrılmıştır).

## Kalite Kontrol Özeti

- Hesaplama gerektiren veriler (dignity, hız, orb, döngü) `planets_rules.json` içinde yorum metninden ayrı tutuldu.
- Modern ve geleneksel yaklaşımlar karıştırılmadı; farklılıklar her dosyada "İstisnalar ve Dikkat Noktaları" ile `eksikler_ve_belirsizlikler.md` dosyasında ayrıca işaretlendi.
- Hiçbir astroloğun kişisel görüşü evrensel kural gibi sunulmadı; tartışmalı noktalar "evrensel kabul görmez" ifadesiyle işaretlendi.
- Kaynağı net olmayan bilgi doğrulanmış gibi sunulmadı (bkz. `eksikler_ve_belirsizlikler.md` §2-3).
- Telifli kaynaklardan doğrudan alıntı yapılmadı; yalnızca genel bilgi kendi ifadelerimizle özetlendi.

## Sonraki Adım

Bu modül onaylandıktan sonra sıradaki modül **B. Burçlar** olacaktır (12 burcun nitelikleri, elementleri, yöneticileri, modaliteleri, psikolojik/teknik özellikleri). Mevcut uygulamaya (Astra) entegrasyon bu aşamada yapılmamıştır — yalnızca bağımsız bilgi bankası dosyaları hazırlanmıştır.
