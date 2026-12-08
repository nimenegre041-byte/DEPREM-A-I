# Faz 14 – Sensör ve risk

Bağımlılık: Faz 13
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] İzinli hareket verisini değerlendir
- [ ] Kural tabanlı risk göstergesi oluştur
- [ ] Yanlış pozitifleri test et
- [ ] Kesin enkaz tespiti iddiasını engelle

## Dört ilke
- [ ] (i) Güvenlik: hareket verisi izinle okunur ve yetkisiz yere gitmez
- [ ] (ii) Performans ve hız: örnekleme aralığı sınırlıdır; UI iş parçacığı sensör beklemez
- [ ] (iii) Kullanıcı Deneyimi (UX): sonuç risk göstergesidir; kesin enkaz tespiti yazılmaz
- [ ] (iv) Front-End Tasarım Kalitesi: uyarı ikon ve cümleyle verilir; belirsizlik gizlenmez

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-14`
