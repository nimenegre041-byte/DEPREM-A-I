# Faz 19 – Sistem testleri ve UX

Bağımlılık: Faz 18
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Birim, entegrasyon ve yük testleri yap
- [ ] Şebeke kesintisi ve çoklu cihaz simülasyonu yap
- [ ] Erişilebilirlik ve ekran uyumunu kontrol et

## Dört ilke
- [ ] (i) Güvenlik: kesinti sırasında veri sızıntısı senaryosu test edilir
- [ ] (ii) Performans ve hız: Locust 2.48.0 yükü bütçedeki p95 hedefleriyle karşılaştırılır
- [ ] (iii) Kullanıcı Deneyimi (UX): ekran okuyucu, 48 dp hedef ve çoklu cihaz akışı denenir
- [ ] (iv) Front-End Tasarım Kalitesi: dar ekran, koyu tema, boş ve hata durumları kontrol edilir

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-19`
