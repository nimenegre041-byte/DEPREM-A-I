# Faz 1 gereksinimleri

Uygulamada AI modeli veya AI API yok. Çalışma çevrimdışı önceliklidir. Teslim garantisi yok. Kesin enkaz tespiti yok.

## Güvenlik

- Çevrimiçi kanalda TLS 1.3. Denetlenmiş kripto kütüphanesi. Anahtarlar platformun güvenli deposunda.
- En az yetki. Girdi uzunluğu, türü ve aralığı doğrulanır.
- Tekrar saldırısına karşı tek kullanımlık nonce ve sınırlı kabul penceresi.
- Gizli veri loglanmaz. Konum ve mesaj içeriği loglanmaz.
- Repoda gizli anahtar, sertifika ve gerçek kişisel veri yok.
- Bağımlılıklar `versions.lock.json` içindeki kilitli yamaya sabitlenir. Aday satır faz 3'e kadar kurulmaz.

## Hız ve performans

Ölçülmeden optimizasyon yok. Sayılar `butce.json` içindedir.

- SOS ekranı açılış p95 en fazla 800 ms.
- Yerel okuma p95 en fazla 50 ms.
- Ana arayüz iş parçacığında tek iş en fazla 8 ms.
- Giden kuyruk en fazla 128, gelen kuyruk en fazla 256.
- Tarama boşta 30 saniye, hareket varken 2 saniye. Boşta dakikada en fazla 5 tarama.
- Bellek tavanı 180 MB. Arka planda pil bütçesi saatte yüzde 2.

## Kullanıcı Deneyimi (UX)

- SOS çevrimdışı açılır. Ağ yokken eylem yerel kuyruğa yazılır.
- Teslim durumu bekliyor, iletildi, iletilemedi veya bilinmiyor olarak yazılır. Teslim garantisi yok.
- Birincil dokunma hedefi en az 48 dp. Ekran okuyucu eylem ve durum okur.
- Durum yalnızca renkle ayrılmaz. İptal, gönderim kadar görünür olur.

## Front-End Tasarım Kalitesi

- Renk, yazı ve boşluk tasarım tokenlarından gelir. Açık ve koyu tema aynı kaynaktadır.
- Dar ekranda içerik yatay kaydırmayla gizlenmez. Her listede boş ve hata durumu vardır.
- Kontrast hedefi WCAG AA'dır. Bu fazda ekran olmadığı için kontrast ölçülmedi.
- Harita, listenin yerine geçmez.

## KVKK

Veri minimizasyonu. Hukuki dayanak, aydınlatma, saklama süresi ve silme faz 2'de yazılır. Konum yalnızca yetkili alıcıya gider. Testte gerçek kişisel veri kullanılmaz.
