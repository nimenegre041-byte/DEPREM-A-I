# Sürüm kilidi

Kontrol: 8 Aralık 2026. Kilitli satırlar `versions.lock.json` ile aynıdır. `taban` satırı alt sınırdır. Rc sürüm kurulmaz.

Cursor düzenleyicidir. Uygulama bir Cursor paketine bağlı değildir; IDE sürümü kilitte yoktur.

| Teknoloji | Sürüm | Durum | Nerede |
|---|---|---|---|
| Flutter | 3.50.2 | kilitli | mobil |
| Dart | 3.14.2 | kilitli | mobil |
| Python | 3.14.10 | kilitli | API ve test |
| FastAPI | 0.165.2 | kilitli | API |
| PostgreSQL | 17.12 | kilitli | API veritabanı |
| PostGIS | 3.7.0 | kilitli | konum |
| Node.js | 24.23.0 | kilitli | panel |
| Locust | 2.48.0 | kilitli | yük testi |
| SQLite | 3.55.0 | kilitli | yerel depo |
| SQLCipher | 4.21.0 | kilitli | şifreli yerel depo |
| Redis | 7.4.12 | kilitli | sınır ve oturum |
| Next.js | 16.5.0 | kilitli | panel |
| TypeScript | 7.0.2 | kilitli | panel |
| Tailwind CSS | 4.3.5 | kilitli | panel |
| Docker | 29.10.1 | kilitli | API ortamı |
| Git | 2.56.1.windows.2 | kilitli | bu makinede ölçülen araç |
| Pytest | 9.2.0 | kilitli | API testi |
| OWASP ZAP | 2.17.1 | kilitli | güvenlik taraması |
| protobuf | 7.36.2 | kilitli | mesaj sözleşmesi |
| MapLibre GL JS | 6.21.0 | kilitli | panel haritası |
| maplibre_gl | 0.28.1 | kilitli | mobil harita |
| BLE | 4.2+ | taban | yakın haberleşme |
| Android minSdk | 24 | taban | maplibre_gl alt sınırı |
| iOS | 15.5 | taban | maplibre_gl alt sınırı |
| JDK | 21 | taban | Android derlemesi |

## Neden bu satırlar

- PostgreSQL 19.0 ve 18.7 yayınlanmış olsa da faz 1 kilidi 17.12'dir. Bu, 12 Kasım 2026 güvenlik yamasıdır. Ana sürüm değişimi faz 3 kararıdır.
- Redis 8.x yayınlanmış olsa da kilit, güvenlik yaması olan 7.4.12'dir.
- SQLCipher 5.0.0-rc üretim kilidi değildir. Kararlı kilit 4.21.0'dır.
- protobuf 7.37 bu kontrolde yalnızca rc göründü. Kararlı kilit 7.36.2'dir.
- Node.js kilidi 24.23.0 LTS'dir. Bu makinede Node 26.13.0 kurulu. Panel faz 16'da 24.23.0 kurulur; yerel 26 proje sürümü sayılmaz.
- Python kilidi bu makinede tutuyor: 3.14.10.
- Git, `C:\Program Files\Git\cmd\git.exe` üzerinde 2.56.1.windows.2 olarak ölçüldü. PATH'te `git` komutu yok.
