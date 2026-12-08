# Faz 1 güvenlik ve KVKK kontrolü

Tarih: 2026-12-08

- Repoda sertifika, özel anahtar, `.env` ve veritabanı dosyası yok. `.gitignore` bu adları dışlıyor.
- Kilitlenen sürümler 8 Aralık 2026 tarihinde görülen yama sürümleridir. SQLite 3.55.0, SQLCipher 4.21.0, Redis 7.4.12, Next.js 16.5.0, TypeScript 7.0.2, Tailwind CSS 4.3.5, Docker Engine 29.10.1, Pytest 9.2.0 ve OWASP ZAP 2.17.1 eklendi. SQLCipher 5.0.0-rc üretime kilitlenmedi.
- PostgreSQL 19.0 yayınlanmış olsa da bu fazda 17.12 kaldı. 17.12, planlanan ana sürümün 12 Kasım 2026 güvenlik yamasıdır. Ana sürüm değişimi faz 3 fizibilitesine bırakıldı.
- Gizli veriyi loglama. `AGENTS.md` ve güvenlik kuralındaki eksik cümle düzeltildi.
- protobuf 7.36.2, MapLibre GL JS 6.21.0 ve maplibre_gl 0.28.1 kilitlendi. Android minSdk 24, iOS 15.5 ve JDK 21 alt sınırdır. protobuf 7.37 rc olduğu için kilitlenmedi.
- Node.js kilidi 24.23.0. Bu makinede Node 26.13.0 var; proje sürümü sayılmaz.
- Kişisel veri toplanmadı. Test verisi yok.
- Git 2.56.1.windows.2 kurulu ve yerel depo var. PATH'te `git` yok. Dosyalar staged. Commit, Git kimliği olmadığı için reddedildi. GitHub CLI ve uzak depo yok.
- Yerel yorumlayıcı Python 3.14.10. Kilit ile aynı.
