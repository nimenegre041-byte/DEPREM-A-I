# Deprem Ağı

Aile içi durum ve çevrimdışı mesajlaşma için faz faz yol haritası. Uygulamada AI modeli veya AI API yok. Çalışma çevrimdışı önceliklidir. Teslim garantisi yok. Kesin enkaz tespiti yok. Resmi acil hizmetlerin yerine geçmez.

## Yol haritası

Dizin `ROADMAP.md` dosyasındadır. Her faz ayrı TODO dosyasıdır: `roadmap/faz-1.md` … `roadmap/faz-20.md`. Ajan yalnızca aktif fazı okur.

Aktif faz: 1. Sonraki faza onay olmadan geçilmez.

Cursor'da Agent modunda şu komut kullanılır. Her fazda numarayı değiştir:

`@roadmap/faz-1.md @AGENTS.md @TECH_STACK.md yalnızca bu fazı uygula; security, performance, ux ve frontend kurallarını oku, test et ve onayımı bekle.`

## Teknolojiler

Sürümler ve durumları `TECH_STACK.md` ile `versions.lock.json` içindedir. İkisi aynı kilitli sürümleri taşır.

## Dört ilke

Öncelik sırası: (i) Güvenlik, (ii) Performans ve hız, (iii) Kullanıcı Deneyimi (UX), (iv) Front-End Tasarım Kalitesi. Ayrıntı `.cursor/rules/` altındadır. Her faz dosyası bu dört ilkeyi o faza özel TODO olarak tekrarlar.

## GitHub

Akış `.cursor/rules/github.mdc` içindedir. Her faz ayrı commit alır. Push öncesi onay gerekir. Bu makinede Git 2.56.1.windows.2 kurulu ve PATH dışındadır. GitHub CLI ve uzak depo bu oturumda yok; faz 1 bu madde kapanmadan tamamlanmış sayılmaz.

iOS derlemesi için macOS ve Xcode gerekir. İnternetsiz mesajın ulaşması, yakındaki bir cihazın veya sonraki bir bağlantının varlığına bağlıdır.
