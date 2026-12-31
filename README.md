# Drone onarım rehberi

DJI Mini 5 Pro, Mavic 3T ve Neo 2 için Türkçe tamir ve kalibrasyon rehberi. DJI ile bağlantısı yoktur.

- `index.html`: uygulama. Kurulum gerekmez, bir web sunucusunda açılır.
- **Android uygulaması**: [Drone-Rehberi.apk](https://github.com/bmuti2havan/drone-onarim/releases/latest/download/Drone-Rehberi.apk). Rehber ve değirmen içinde gelir; videolar, keskin görüntü ve Helsinki uygulamanın “İndirilenler” ekranından iner. Kaynağı `kaynak/android/`. Site her değiştiğinde `derle.sh` ya da `liste.py` çalıştırılıp `dosyalar.txt` yenilenmelidir.
- `apk/Drone-Kalibrasyon.apk`: DJI Fly üzerinden kalibrasyona yardım eden Android uygulaması. İlk deneme sürümü, gerçek telefonda henüz sınanmadı.
- `kaynak/`: kaynak kodlar.

Söküm videoları ve fotoğrafları HOW-FIXIT.COM ile diğer video sahiplerine aittir, bu deponun sahibine ait değildir.

## FPV drone: sıfırdan kurulum

Karşılama ekranında iki yol vardır:

- **FPV 4S analog**: içerik `kaynak/uygulama/data/fpv.py`. Görüntüler Drone Mesh kanalının montaj videosundan.
- **FPV 6S dijital (DJI O3)**: içerik `kaynak/uygulama/data/fpv6.py`. Görüntüler FPV Geek kanalının montaj videosundan.

Ekranlar `src/86-fpv.js`, karşılama ekranı `src/39-karsilama.js`, derleme `FPV=1 python3 kur.py`. Doğrudan bağlantılar: `?fpv`, `?fpv6`.

## Uçuş simülasyonu

`ucus/` klasöründedir, kaynağı `kaynak/ucus/`, derleme `bash kur.sh`. Adres: `ucus/?d=mini|mavic|neo|fpv|fpv6`.

Uçuş yeri, terk edilmiş Früen Değirmeni’dir (Minneapolis). Üç boyutlu ağ, kaplama ve ufuk, Matthew Guertin’in 1.882 dron fotoğrafından bu proje için üretildi: “Abandoned Graffiti Mill (Früen Mill, Minneapolis)”, 2026, CC BY 4.0, https://github.com/Matt1Up/abandoned-graffiti-mill-photogrammetry-dataset . Değişiklik: fotoğraflar üç boyutlu yüzeye kaplandı, parlaklıkları eşitlendi. Duvarlardaki grafitiler çizenlerine aittir, bu lisansa dahil değildir. Üretim betikleri `kaynak/degirmen/` klasöründedir.

Şehir yerleri (`&y=katedral|santral|kale`): Helsinki 3D Mesh 2024, City of Helsinki, CC BY 4.0. Üç yerin çevresi `ucus/helsinki/` klasöründedir (dokular KTX2, geometri Draco olarak yeniden sıkıştırıldı).

Kullanılan açık kaynaklar: 3DTilesRendererJS (Apache 2.0), Draco (Apache 2.0), three.js (MIT), three-mesh-bvh (MIT), meshoptimizer (MIT), Basis Universal (Apache 2.0).

