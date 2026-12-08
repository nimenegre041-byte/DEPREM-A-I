# Faz 6 – Backend API ve veri tabanı

Bağımlılık: Faz 5
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] FastAPI 0.165.2 ve PostgreSQL 17.12 / PostGIS 3.7.0 kur
- [ ] Migration ve API doğrulaması ekle
- [ ] İndeks ve trafik sınırları oluştur

## Dört ilke
- [ ] (i) Güvenlik: TLS, girdi doğrulama, hız sınırı ve sırların loglanmaması uygulanır
- [ ] (ii) Performans ve hız: sorgu indeksi ve p95 notu yazılır; sınırsız liste dönmez
- [ ] (iii) Kullanıcı Deneyimi (UX): API hata kodları, sonraki ekranda gösterilecek duruma eşlenir
- [ ] (iv) Front-End Tasarım Kalitesi: bu fazda ekran yok; görsel kontrolün neden yapılmadığı yazılır

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-06`
