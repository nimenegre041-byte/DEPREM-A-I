# Cursor çalışma kuralları

Öncelik sırası her fazda aynıdır: (i) Güvenlik, (ii) Performans ve hız, (iii) Kullanıcı Deneyimi (UX), (iv) Front-End Tasarım Kalitesi. Ayrıntılı kurallar `.cursor/rules/security.mdc`, `performance.mdc`, `ux.mdc` ve `frontend.mdc` içindedir. Aktif faz bu dört dosyayı okur.

- Uygulamada AI modeli veya API yok. Offline-first çalış. Teslim garantisi verme; kesin enkaz tespiti yapma.
- TLS, denetlenmiş kripto kütüphaneleri, güvenli anahtar deposu, en az yetki, girdi doğrulama ve tekrar saldırısı koruması kullan. Gizli veriyi loglama.
- Önce ölç, sonra optimize et. Kuyrukları sınırla, ağ taramasını uyarlanabilir yap, ana UI iş parçacığını bloklama. Açılış, p95 gecikme, RAM ve pil ölçümlerini kaydet.
- SOS çevrimdışı erişilebilir olsun. Teslim durumunu açık göster. Büyük dokunma hedefleri, ekran okuyucu ve renk dışı durum göstergeleri kullan.
- Tutarlı tasarım tokenları, responsive düzen, açık/koyu tema, hata ve boş durumları kullan. Kontrastı WCAG AA hedefiyle kontrol et.
- Veri minimizasyonu, hukuki dayanak, aydınlatma, saklama süresi ve silme uygula. Konumu yalnızca yetkili alıcıyla paylaş. Gerçek kişisel veriyi testte kullanma.
- Sadece aktif fazı, ilgili kuralları ve gerekli kodu oku. Küçük değişiklikler yap; kısa ilerleme özeti yaz. Onaysız sonraki faza geçme.
- git diff ve staged dosyaları incele. Gizli bilgileri ekleme. Her faz için ayrı commit hazırla; push öncesi kullanıcı onayı al.
- Testleri gerçekten çalıştır. Başarısız veya ortam nedeniyle çalıştırılamayan testleri raporla. Fiziksel cihaz testi yerine simülasyonu başarılı sayma.