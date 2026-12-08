# Faz 15 – Harita ve sığınak

Bağımlılık: Faz 14
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Lisanslı çevrimdışı harita paketleri oluştur
- [ ] Doğrulanmış sığınak ve toplanma alanlarını ayrı göster
- [ ] Kaynak ve güncelleme tarihi ekle
- [ ] Yakın alanları listele

## Dört ilke
- [ ] (i) Güvenlik: paket lisansı yazılır; harita gezintisi gereksiz üçüncü tarafa gitmez
- [ ] (ii) Performans ve hız: çevrimdışı paket ve yakın liste UI işini bloklamaz
- [ ] (iii) Kullanıcı Deneyimi (UX): sığınak ile toplanma alanı ayrıdır; kaynak ve tarih görünür
- [ ] (iv) Front-End Tasarım Kalitesi: maplibre_gl 0.28.1 ve panelde MapLibre GL JS 6.21.0; harita açılmazsa liste kalır

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-15`
