# Faz 10 – Android ve iOS haberleşme

Bağımlılık: Faz 9
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] BLE 4.2+ ortak protokolünü uygula
- [ ] Yerel Wi-Fi seçeneğini değerlendir
- [ ] Cihaz keşfi ve yeniden bağlantıyı fiziksel cihazlarda test et

## Dört ilke
- [ ] (i) Güvenlik: eşleşme doğrulanır; tekrar saldırısı penceresi uygulanır
- [ ] (ii) Performans ve hız: boşta tarama 30 saniye, hareket varken 2 saniye; dakikada en fazla 5 boşta tarama
- [ ] (iii) Kullanıcı Deneyimi (UX): keşif, bağlı ve koptu durumları yazıyla gösterilir
- [ ] (iv) Front-End Tasarım Kalitesi: cihaz listesi büyük satır ve boş durum kullanır

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-10`
