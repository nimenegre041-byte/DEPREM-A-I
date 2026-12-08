# Faz 12 – Otomatik durum kontrolü

Bağımlılık: Faz 11
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Yerel hatırlatma ve zamanlayıcı oluştur
- [ ] Yanıt yoksa durumu bilinmiyor olarak kaydet
- [ ] Bağlantı varsa yetkili kişiye uyarı ilet
- [ ] OS kısıtlarını test et

## Dört ilke
- [ ] (i) Güvenlik: uyarı yalnızca yetkili kişiye gider
- [ ] (ii) Performans ve hız: zamanlayıcı yereldedir; radyo sürekli uyanmaz
- [ ] (iii) Kullanıcı Deneyimi (UX): yanıt yoksa durum bilinmiyor olarak açık yazılır
- [ ] (iv) Front-End Tasarım Kalitesi: hatırlatma çevrimdışı, hata ve boş durumda da okunur

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-12`
