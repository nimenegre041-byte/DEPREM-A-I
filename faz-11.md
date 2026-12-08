# Faz 11 – Mesh ve mesaj aktarımı

Bağımlılık: Faz 10
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Store-and-forward geliştir
- [ ] Tekrar ve döngüleri engelle
- [ ] Aktarım sınırı ve doğrulanmış alıcı onayı ekle
- [ ] İnternetli cihazdan yetkili sunucuya aktar

## Dört ilke
- [ ] (i) Güvenlik: alıcı doğrulanır; atlama sınırı vardır; özel içerik açık rölede durmaz
- [ ] (ii) Performans ve hız: aktarım kuyruk tavanına uyar; sonsuz yeniden deneme yoktur
- [ ] (iii) Kullanıcı Deneyimi (UX): iletildi ve iletilemedi ayrı yazılır; teslim garantisi yazılmaz
- [ ] (iv) Front-End Tasarım Kalitesi: aktarım durumu ikon ve yazıyla, boş listeyle birlikte gösterilir

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-11`
