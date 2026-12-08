# Faz 8 – Aile ve acil bildirim

Bağımlılık: Faz 7
Kurallar: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`

## TODO
- [ ] Onaylı acil kişileri tanımla
- [ ] İyiyim, yardım ve enkaz altındayım eylemlerini ekle
- [ ] İptal ve teslim durumlarını göster

## Dört ilke
- [ ] (i) Güvenlik: bildirim yalnızca onaylı kişiye gider; iptal yetkisi gönderenin kendisindedir
- [ ] (ii) Performans ve hız: eylem önce yerel kuyruğa yazılır; ağ cevabı UI işini tutmaz
- [ ] (iii) Kullanıcı Deneyimi (UX): üç durum ve teslim metni çevrimdışı görünür; teslim garantisi yazılmaz
- [ ] (iv) Front-End Tasarım Kalitesi: durum ikon ve yazıyla ayrılır; hedef en az 48 dp olur

## Kabul ve kalite kontrolü
- [ ] Her görevin çıktısını ve test kanıtını kaydet.
- [ ] Güvenlik ve KVKK kontrolü yap.
- [ ] Performans ölçümü ve UX/frontend kontrolü yap; uygulanmıyorsa gerekçesini yaz.
- [ ] Başarısız veya engellenen testleri raporla.
- [ ] docs/PROGRESS.md güncelle.
- [ ] Git diff incele ve commit hazırla.

Commit: `feat: phase-08`
