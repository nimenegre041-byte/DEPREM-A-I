# Faz 13 – GPS ve konum

Bağımlılık: Faz 12
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Çevrimdışı GNSS dene
- [ ] Son konumu zaman ve doğrulukla göster
- [ ] Yetkili paylaşım ve pil optimizasyonu uygula

## Dört ilke
- [ ] (i) Güvenlik: konum yalnızca yetkili alıcıyla paylaşılır; loga yazılmaz
- [ ] (ii) Performans ve hız: konum sıklığı pil bütçesine bağlanır
- [ ] (iii) Kullanıcı Deneyimi (UX): son konumun zamanı ve doğruluğu görünür
- [ ] (iv) Front-End Tasarım Kalitesi: doğruluk yazı ve ikonla gösterilir; yalnızca renkle ayrılmaz

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-13`
