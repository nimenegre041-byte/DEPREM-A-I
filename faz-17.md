# Faz 17 – Güvenlik ve KVKK kontrolü

Bağımlılık: Faz 16
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Mesaj şifreleme ve kimlik doğrulamasını test et
- [ ] Tekrar saldırısı ve erişim ihlallerini test et
- [ ] Bağımlılık taraması ve veri silme testi yap

## Dört ilke
- [ ] (i) Güvenlik: şifreleme, tekrar, yetki aşımı ve silme testleri geçmeden faz kapanmaz
- [ ] (ii) Performans ve hız: güvenlik testi, üretim performans ölçümü diye yazılmaz
- [ ] (iii) Kullanıcı Deneyimi (UX): kullanıcıyı etkileyen bulgu, görünen metin düzeltmesine bağlanır
- [ ] (iv) Front-End Tasarım Kalitesi: güvenlik düzeltmesi durum metnini veya kontrastı bozmuşsa not düşülür

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-17`
