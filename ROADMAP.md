# DEPREM AĞI – ROADMAP

20 faz. Her faz ayrı TODO dosyasıdır; ajan yalnızca aktif fazı, bu dizini ve ilgili kural dosyalarını okur. Uygulamada AI modeli veya API yok.

Öncelik sırası değişmez:

1. (i) Güvenlik
2. (ii) Performans ve hız
3. (iii) Kullanıcı Deneyimi (UX)
4. (iv) Front-End Tasarım Kalitesi

Ayrıntı: `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc`, `frontend.mdc`.

## (i) Güvenlik

TLS 1.3, denetlenmiş kripto, güvenli anahtar deposu ve en az yetki zorunludur. Girdi doğrulanır. Tekrar saldırısına nonce ve sınırlı pencere konur. Gizli veriyi loglama. Konum ve mesaj yalnızca yetkili alıcıya gider. Repoda sır ve gerçek kişisel veri bulunmaz. Sürümler `versions.lock.json` ile kilitlidir.

## (ii) Performans ve hız

Önce ölç, sonra optimize et. Ölçülmemiş sayı başarı değildir. Hedefler `docs/faz-01/butce.json` içindedir: SOS açılış p95 800 ms, yerel okuma p95 50 ms, UI işi 8 ms, giden kuyruk 128, gelen kuyruk 256, boşta tarama 30 saniye ve dakikada en fazla 5, RAM 180 MB, arka plan pili saatte yüzde 2. Ana UI iş parçacığı ağ veya disk beklemez.

## (iii) Kullanıcı Deneyimi (UX)

SOS çevrimdışı açılır. Teslim durumu bekliyor, iletildi, iletilemedi veya bilinmiyor olarak yazılır. Teslim garantisi verme. Kesin enkaz tespiti yapma. Birincil dokunma hedefi en az 48 dp olur. Ekran okuyucu ve renk dışı durum göstergeleri kullanılır. İptal, gönderim kadar görünürdür.

## (iv) Front-End Tasarım Kalitesi

Tasarım tokenları, responsive düzen, açık ve koyu tema, hata ve boş durumlar zorunludur. Kontrast WCAG AA hedefine bakılır. Harita yüklenmezse aynı içerik listede kalır. Anlam yalnızca renkle veya ikonla taşınmaz.

## Fazlar

Aktif faz: 1. Faz 1'in açık maddesi GitHub uzak deposudur. Onaysız sonraki faza geçilmez.

- [ ] [Faz 1: Proje analizi ve Cursor kurulumu](roadmap/faz-1.md)
- [ ] [Faz 2: KVKK ve güvenlik mimarisi](roadmap/faz-2.md)
- [ ] [Faz 3: Sistem mimarisi ve fizibilite](roadmap/faz-3.md)
- [ ] [Faz 4: UI/UX ve tasarım](roadmap/faz-4.md)
- [ ] [Faz 5: Mobil altyapı](roadmap/faz-5.md)
- [ ] [Faz 6: Backend API ve veri tabanı](roadmap/faz-6.md)
- [ ] [Faz 7: Kullanıcı ve gizlilik](roadmap/faz-7.md)
- [ ] [Faz 8: Aile ve acil bildirim](roadmap/faz-8.md)
- [ ] [Faz 9: Çevrimdışı veri ve protokol](roadmap/faz-9.md)
- [ ] [Faz 10: Android ve iOS haberleşme](roadmap/faz-10.md)
- [ ] [Faz 11: Mesh ve mesaj aktarımı](roadmap/faz-11.md)
- [ ] [Faz 12: Otomatik durum kontrolü](roadmap/faz-12.md)
- [ ] [Faz 13: GPS ve konum](roadmap/faz-13.md)
- [ ] [Faz 14: Sensör ve risk](roadmap/faz-14.md)
- [ ] [Faz 15: Harita ve sığınak](roadmap/faz-15.md)
- [ ] [Faz 16: Koordinasyon paneli](roadmap/faz-16.md)
- [ ] [Faz 17: Güvenlik ve KVKK kontrolü](roadmap/faz-17.md)
- [ ] [Faz 18: Performans ve enerji](roadmap/faz-18.md)
- [ ] [Faz 19: Sistem testleri ve UX](roadmap/faz-19.md)
- [ ] [Faz 20: Yayın ve final teslim](roadmap/faz-20.md)
