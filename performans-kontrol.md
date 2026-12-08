# Faz 1 performans kontrolü

Tarih: 2026-12-08

Çalışan arayüz, API ve tarama yok. Açılış, p95 gecikme, RAM ve pil bu yüzden ölçülmedi. Ölçülmemiş sayı başarı diye yazılmadı.

Hedef bütçe `butce.json` dosyasında kilitlendi. Ana arayüz iş parçacığı 8 ms üzerinde iş almayacak. Kuyruklar 128 ve 256 ile sınırlı. Tarama boşta seyrekleşecek.

UX ve front-end kontrolü `docs/faz-01/ux-frontend-kontrol.md` içindedir. Ekran olmadığı için kontrast ölçülmedi.

Yerel Python 3.14.10 ile faz 1 testleri çalıştırıldı. Ayrıntı `docs/PROGRESS.md` içindedir.
