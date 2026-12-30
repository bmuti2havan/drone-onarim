# Drone onarım rehberi

DJI Mini 5 Pro, Mavic 3T ve Neo 2 için Türkçe tamir ve kalibrasyon rehberi. DJI ile bağlantısı yoktur.

- `index.html`: uygulama. Kurulum gerekmez, bir web sunucusunda açılır.
- `apk/Drone-Kalibrasyon.apk`: DJI Fly üzerinden kalibrasyona yardım eden Android uygulaması. İlk deneme sürümü, gerçek telefonda henüz sınanmadı.
- `kaynak/`: kaynak kodlar.

Söküm videoları ve fotoğrafları HOW-FIXIT.COM ile diğer video sahiplerine aittir, bu deponun sahibine ait değildir.

## FPV drone: sıfırdan kurulum

Karşılama ekranında iki yol vardır:

- **FPV 4S analog**: içerik `kaynak/uygulama/data/fpv.py`. Görüntüler Drone Mesh kanalının montaj videosundan.
- **FPV 6S dijital (DJI O3)**: içerik `kaynak/uygulama/data/fpv6.py`. Görüntüler FPV Geek kanalının montaj videosundan.

Ekranlar `src/86-fpv.js`, karşılama ekranı `src/39-karsilama.js`, derleme `FPV=1 python3 kur.py`. Doğrudan bağlantılar: `?fpv`, `?fpv6`.
