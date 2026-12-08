# Faz 7 – Kullanıcı ve gizlilik

Bağımlılık: Faz 6
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Argon2id parola özeti ve güvenli oturum oluştur
- [ ] Rol ve nesne bazlı yetkilendirme uygula
- [ ] Hesap silme ve izin iptali ekle

## Dört ilke
- [ ] (i) Güvenlik: Argon2id, sunucu tarafı yetki ve hesap silme birlikte biter
- [ ] (ii) Performans ve hız: parola özeti parametresi ölçülür; UI iş parçacığı özet beklemez
- [ ] (iii) Kullanıcı Deneyimi (UX): hatalı giriş, kilit ve silme sonucu açık cümleyle gösterilir
- [ ] (iv) Front-End Tasarım Kalitesi: giriş, hata ve boş oturum durumları tokenlarla kurulur

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-07`
