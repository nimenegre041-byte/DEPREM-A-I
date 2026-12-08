# Faz 9 – Çevrimdışı veri ve protokol

Bağımlılık: Faz 8
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] SQLCipher 4.21.0 ile şifreli yerel depo kur
- [ ] Mesaj kimliği, öncelik, TTL ve kuyruk oluştur
- [ ] Yeniden başlatmada veri bütünlüğünü test et

## Dört ilke
- [ ] (i) Güvenlik: kuyruk düz metin değildir; protobuf 7.36.2 sözleşmesi alan doğrulaması taşır
- [ ] (ii) Performans ve hız: giden kuyruk 128, gelen kuyruk 256; yerel okuma p95 hedefi 50 ms
- [ ] (iii) Kullanıcı Deneyimi (UX): yeniden açılışta bekleyen ve iletilemeyen mesaj görünür
- [ ] (iv) Front-End Tasarım Kalitesi: kuyruk boş ve hata durumları vardır

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-09`
