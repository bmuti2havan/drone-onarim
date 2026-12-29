# Drone'un içi kat kat. kat: (görsel, ad, açıklama, adım, [(x,y,ad,açıklama,parça)]) ; x,y yüzde
def b(L,x0,y0,x1,y1):return [(round((x-x0)/(x1-x0)*100,1),round((y-y0)/(y1-y0)*100,1),*r) for x,y,*r in L]
I=(80,50,1160,1840);A=(80,60,760,1660)
SEN='Çevreyi gören kameralar ve LiDAR bu siyah parçadadır.';IMU='Drone’un duruşunu ölçer. Lastikler onu titreşimden korur.'
SK=(620,1200,'Anakart','Drone’un beyni. Siyah filmin altındadır, filmi sökmeyin.','anakart')
ANT=(350,1200,'Anten uçları','Dört ince kablo karta buradan takılır. Dik kaldırılır, dik bastırılır.','')
GEN=(482,868,'Ön sensörün kablosu','Siyah, geniş ve yassıdır.','onsensor');GIM=(760,850,'Gimbal kablosu','Gümüş bandın altındadır. Kamera görüntüsü buradan geçer.','gimbalkablo')
S=(390,460,'Ön üst sensör',SEN,'onsensor');U=(610,500,'IMU',IMU,'imu')
MG=(412,499,'GPS modülü','Beyaz kare uydu antenidir.','gps');MS=(257,1467,'Arka görüş kamerası','Engelleri görür. Ön kameralarla aynı çerçevededir.','sensorcerceve');MA=(184,1064,'Anten kabloları','Mavi ve beyaz ince kablolardır. Çekmeyin, ezmeyin.','')
MF=(190,180,'Ön görüş kamerası','Önündeki engelleri görür.','sensorcerceve')
MB='Batarya bu boşluğa arkadan girer.'
KT={
'mini':[
 ('k-i0.webp','Kapalı','Burun yukarıda. Kapağı tutan vidalar alt taraftadır.','',b([(620,900,'Üst kapak','İçinde uydu anteni vardır, açarken kablosuna dikkat edin.','ustkapak'),(183,671,'Sağ ve sol kameralar','Ön üst sensörün görüş kameralarıdır.','onsensor'),(610,1678,'Güç düğmesi','Bir kısa, bir uzun basınca açılır.',''),(366,1540,'Hava çıkışı','İçerideki sıcak hava buradan çıkar. Kapatmayın.','')],*I)),
 ('k-i1.webp','Üst kapak kalktı','Altta soğutucu, üstte ön sensör görünür.','s03',b([S,U,GEN,GIM,SK,ANT,(600,1520,'Soğutucu','Kartın sıcaklığını alır, havaya verir.','sogutucu')],*I)),
 ('k-i2.webp','Soğutucu kalktı','Kartın arka yarısı da açıldı.','s09',b([SK,GIM,ANT,(690,1512,'Pembe termal macun','Isıyı soğutucuya taşır. Dokunmayın, kirletmeyin.','sogutucu'),(612,1707,'Düğmenin anahtarı','Kapaktaki güç düğmesi buna basar.',''),(478,1765,'Type-C girişi','Şarj ve bilgisayar bağlantısı.','')],*I)),
 ('k-i3.webp','Anakart çıktı','Batarya yuvasının üstü ve motor kabloları görünür.','s09',b([S,U,GEN,(600,1120,'Batarya yuvası','Siyah filmle kaplıdır. Batarya altından geçer.',''),(295,1000,'Motor kabloları','Gövdenin iki yanından ESC kartına gider.','motor')],*I)),
 ('k-i4.webp','Ön sensör çıktı','Hoparlör ve ESC kartı açığa çıktı.','s10',b([U,(390,665,'Hoparlör','Açılış ve uyarı seslerini verir.','hoparlor'),(490,752,'ESC kartı','Dört motora elektrik verir. Lehimlidir.','esc'),(563,829,'Batarya uçları','Batarya takılınca bu altın renkli uçlara değer.','batarya'),(915,1050,'Motor kabloları','Kırmızı, siyah ve beyazdır. Sırası önemlidir.','motor')],*I)),
 ('altgovde','Alt taraf','Drone ters çevrildi, alt kapak kalktı.','s06',[(30,23,'Alt kamera','Yere bakar, alçakta sabit durmayı sağlar.','altsensor'),(50,27,'Mesafe sensörü','Yere uzaklığı ölçer. Camına dokunmayın.','altsensor'),(50,43,'Alt ışık','Karanlıkta yeri aydınlatır.','altsensor')])],
'mavic':[
 ('k-a0.webp','Kapalı','Burun yukarıda.','',b([(415,700,'Üst kabuk','Drone’u üstten kapatır.','ustkabuk'),MS,(419,1400,'Hava çıkışı','Fanın ittiği sıcak hava buradan çıkar.','fan')],*A)),
 ('k-a1.webp','Üst kabuk kalktı','GPS ve fan en üsttedir.','xs06',b([MF,MG,(403,864,'Fan','Anakartı soğutur.','fan'),(416,1110,'Soğutucu','Isıyı karttan alır.','sogutucu'),MA,MS],*A)),
 ('k-a2.webp','Fan kalktı','Fanın altından soğutucu çıktı.','xs07',b([MG,(405,776,'Termal ped','Isıyı taşır. Dokunmayın, yırtmayın.','sogutucu'),(416,1110,'Soğutucu','Vidaları iki yanında ve arkadadır.','sogutucu'),MA],*A)),
 ('k-a3.webp','Soğutucu kalktı','Anakart açıkta.','xs08',b([MG,(413,1030,'Anakart','Drone’un beyni. Pembe pedler ısıyı soğutucuya taşır.','anakart'),(560,884,'Görüş sensörünün soketi','Kameraların geniş kablosu buraya takılır.','sensorcerceve'),MA],*A)),
 ('k-a4.webp','Anakart çıktı','GPS, sensörler ve kart alındı; boş gövde kaldı.','xs12',b([(416,1100,'Batarya yuvası',MB,''),(416,665,'Gimbalın şerit kablosu','Kartın altından takılır. Ayırmadan kartı çekmeyin.','gimbal')],*A)),
 ('k-b0.webp','Alttan, kapalı','Drone ters çevrildi. Gimbal yukarıda.','xs13',b([(386,268,'Gimbal ve kamera','3T’nin kamerası bundan farklıdır.','gimbal'),(386,830,'Alt ışık','Karanlıkta yeri aydınlatır.','isik'),(370,985,'Alt kamera','Yere bakar. Diğeri arka taraftadır.','altsensor'),(367,1502,'Mesafe sensörü','Yere uzaklığı ölçer.','altsensor')],92,81,689,1601)),
 ('k-b1.webp','Alt kapak kalktı','ESC kartı alt taraftadır.','xs14',b([(335,718,'ESC kartı','Dört motora elektrik verir. Lehimlidir.','esc'),(480,1018,'Motor kabloları','ESC kartına lehimlidir. Renk sırası önemlidir.',''),(335,1130,'Batarya yuvası','Gri kapağın altında batarya boşluğu vardır.','')],42,88,619,1505))],
'neo':[
 ('Ndrone','Kapalı','Üstten görünüş, burun yukarıda.','',[(22,31,'Pervane ve koruması','Üç kanatlı pervane koruma halkasının içindedir.','pervane'),(46,42,'Güç düğmesi','Yanındaki dört ışık doluluğu gösterir.',''),(50,93,'Üst kamera','Yukarıyı ve çevreyi görür.','ustsensor')]),
 ('z-Nacik','Alt kapak açıldı','Drone ters duruyor, burun solda.','ys05',[(35,58,'Anakart','Drone’un beyni. Mavi macun ısıyı kapağa taşır.','anakart'),(14,59,'Gimbal kablosu','Gümüş renkli bandın altındadır.','gimbal'),(52,74,'Anten uçları','İki ince kablo buraya takılır.',''),(83,65,'Type-C girişi','Üst kamera ve pusulayla aynı parçadadır.','ustsensor'),(42,14,'Alt kapak','Kartları kapatır, aynı zamanda soğutur.','altkapak')]),
 ('z-Nescyer','Anakart çıktı','Burun yukarıda. Kartın altından ikinci bir soğutucu çıktı.','ys07',[(47,46,'ESC soğutucusu','Altında motorları süren kart vardır.','esc'),(66,54,'Motor kabloları','Kırmızı, yeşil ve mavi. Sırası önemlidir.','esc'),(36,80,'ESC kartının kablosu','Anakarta takılır.','esc')]),
 ('z-Nici','ESC soğutucusu kalktı','Burun solda.','ys08',[(27,46,'ESC kartı','Dört motora elektrik verir. Lehimlidir.','esc'),(65,53,'Üst sensörün kablosu','Pusula ve Type-C de bu kablodadır.','ustsensor'),(88,50,'Type-C girişi','Şarj ve bilgisayar bağlantısı.','ustsensor'),(22,65,'Motor lehimleri','Üstleri silikonla korunur.','esc')])]}
def kur(I,A,P,O):
    from PIL import Image
    R={}
    for m,L in KT.items():
        R[m]=[]
        for g,ad,ne,s,n in L:
            f,w,h=(g,*Image.open(O+g).size) if '.' in g else I[g][:3]
            assert not s or s in A,s
            for x in n:assert 0<x[0]<100 and 0<x[1]<100 and (not x[4] or any(p['i']==x[4] for p in P[m])),(m,x)
            R[m].append([f,w,h,ad,ne,s,[list(x) for x in n]])
    return R
