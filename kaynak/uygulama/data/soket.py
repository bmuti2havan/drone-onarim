# Soket haritası: anakarttaki bağlantı yerleri. Fotoğraflar videonun onlarca karesinden birleştirildi, her yer videoda söküldüğü anda tek tek doğrulandı.
# p: parça -> soket, s: arıza sonucu -> soket
# hedef: x, y, yarı en, yarı boy, açı
# a: adım -> -1 bütün kart ya da tek soketin sırası. n: (balon x,y, [hedefler], ad, açıklama, seçenek)
# seçenek: bos=1 kablosu olmayan yuva; r,w,h,vb,t,yz ayrı yakın plan (dosya, boy, görünen kutu, halkalar, yazılar)
SH={
'mini':dict(p={'gimbal': 0, 'gimbalkablo': 0, 'onsensor': 1, 'imu': 2, 'hoparlor': 3, 'ustkapak': 4, 'altsensor': 7, 'anakart': -1},s={'gimbal_kablo': 0, 'kamera_kablo': 0, 'anten': 6, 'gps_anten': 4, 'imu': 2, 'sensor_kablo': 1},
 r='h-soket-mini.webp',w=1302,h=1056,z=.42,k='Yerler videodaki Mini 5 Pro’dan alındı.',
 a={'s03':4,'k03':4,'m07':4,'m07u':4,'k11':4,'s04':0,'m06':0,'m06k':0,'s05':1,'s10':2,'m03':2,'s08':-1,'s09':-1,'m04':-1,'m05':-1,'k04':-1,'k10':-1},n=[
 (880,480,[(930,338,222,52,-13)],'Gimbal kablosu','Kameranın görüntüsü ve motorları buradan geçer. Üstüne vidalı metal braket gelir.',{}),
 (330,640,[(340,545,268,58,-15)],'Ön sensörün geniş kablosu','Siyah ve yassıdır. İki ucundan da düz bastırın.',{}),
 (905,140,[(716,86,120,44,-14)],'IMU’nun ince kablosu','Karta değil, ön sensör parçasına takılır. Çok incedir, çekmeyin.',{}),
 (470,235,[(583,335,52,52)],'Hoparlörün ince kablosu','Birbirine dolanmış iki ince tel. Açılış sesi yoksa buraya bakın.',{}),
 (290,740,[(134,733,46,40)],'“GPS” yazan yuvarlak yuva','Üst kapağın beyaz anten kablosu takılır. Kapağı kapatmadan hemen önce bağlanır, kolay unutulur.',{}),
 (335,850,[(168,834,54,70,-4)],'Boş küçük soket','Boş kalır. Kablosu yoktur, aramayın.',dict(bos=1)),
 (300,985,[(148,935,48,34,-12),(200,985,52,70)],'Dört anten ucu','Her kablonun rengi kartta Çince yazar. Yukarıdan aşağı siyah, turuncu, beyaz ve gri.',dict(r='h-soket-mini2.webp',w=760,h=1180,vb=[50,290,690,850],t=[(345,398,70,62),(345,608,70,62),(350,822,70,62),(345,1040,70,62)],yz=[(620,416,'siyah'),(620,626,'turuncu'),(620,840,'beyaz'),(620,1058,'gri')])),
 (985,640,[(1125,478,70,112,-6),(1142,752,66,142,-4)],'Sağ kenardaki iki yassı kablo','Biri alt sensörlere ve yan düğmeye gider. İkisini de düz bastırın.',{})]),
'mavic':dict(p={'gps': 0, 'sensorcerceve': 1, 'gimbal': 5, 'anakart': -1},s={'gimbal_kablo': 5, 'kamera_kablo': 5, 'anten': 3, 'gps_anten': 0, 'gps_modul': 0, 'sensor_kablo': 1},
 r='h-soket-mavic.webp',w=688,h=1624,z=.55,vb=[-190,0,1068,1624],k='Yerler videodaki Mavic 3 Enterprise’tan alındı.',
 a={'xs09':0,'xs10':3,'xs11':1,'xs12':-1,'xm03':-1,'xm04':1,'xm05':-1},n=[
 (795,220,[(472,226,34,92,3)],'GPS modülünün kablosu','Modülün sağ kenarına takılır. Konum gelmiyorsa buraya bakın.',{}),
 (795,690,[(513,520,24,54),(572,850,60,100)],'Görüş sensörlerinin iki kablosu','İkisi de sağ kenarda, üstteki küçük, ortadaki geniş. Engel algılama çalışmıyorsa buraya bakın.',{}),
 (795,1120,[(562,1082,30,96,-4)],'Sağ arkadaki küçük kablo','Vidalı ince plakanın altındadır. Önce plakanın vidasını sökün.',{}),
 (-105,1010,[(186,1092,34,34)],'Beyaz anten kablosunun ucu','Kartın üstünden dolanıp sol arka kenara iner.',{}),
 (-105,1300,[(236,1336,36,36)],'Mavi anten kablolarının ucu','Sol arka köşeye iner. Uçlarına tam üstünden bastırın.',{}),
 (-105,560,[(320,470,170,24,-1)],'Gimbalın şerit kablosu','Kartın altında, ön kenardadır; buradan görünmez. Kartı vidalamadan önce takın.',{})]),
'neo':dict(p={'altkapak': 0, 'altsensor': 0, 'gimbal': 1, 'lidar': 3, 'ekran': 4, 'gpsimu': 5, 'esc': 6, 'ustsensor': 8, 'anakart': -1},s={'gimbal_kablo': 1, 'kamera_kablo': 1, 'anten': 7, 'gps_anten': 5, 'gps_modul': 5, 'imu': 5, 'sensor_kablo': -1, 'esc_kart': 6},
 r='h-soket-neo.webp',w=1370,h=750,z=.4,k='Yerler videodaki Neo 2’den alındı.',
 a={'ys05':0,'ys07':-1,'ym08':-1,'ym09':0,'ym10':-1},n=[
 (895,70,[(895,176,86,34,1)],'Alt kapağın kablosu','Alt kamera ve mesafe sensörü içindir. Kapağı kapatmadan hemen önce takılır.',{}),
 (60,300,[(172,420,56,126,-1)],'Gimbal kablosu','Gümüş renkli bantla örtülüdür. Kamera görüntüsü yoksa buraya bakın.',{}),
 (180,60,[(272,180,48,38)],'Hoparlör kablosu','Kırmızı ve siyah iki ince tel. Ses yoksa buraya bakın.',{}),
 (520,60,[(432,172,76,40,1)],'Ön LiDAR’ın kablosu','Siyah ve yassıdır, üst kenardan gelir.',{}),
 (270,700,[(360,640,66,68)],'Küçük ekranın kablosu','Ucu kehribar rengidir. Kilitli tek soket budur. Önce kilidi açın, takınca kapatın.',{}),
 (640,700,[(530,632,64,44)],'IMU ve GPS kablosu','Siyah ve kısadır. Konum gelmiyorsa buraya bakın.',{}),
 (850,690,[(972,578,84,44)],'ESC kartının kablosu','Üstünde “CORE” yazar. Motorlar hiç dönmüyorsa buraya bakın.',{}),
 (1150,690,[(1106,580,38,42),(1196,582,42,46)],'İki anten ucu','Kartta C harfinin yanına siyah, W harfinin yanına beyaz kablo takılır.',{}),
 (1296,240,[(1238,392,42,128)],'Type-C ve pusula kablosu','Sağ uçtaki uzun plakanın altındadır.',{})]),
# motor kablolarının lehim sırası (y: düğmenin çıkacağı iş satırı)
'mini-l':dict(p={'onkol':-1,'arkakol':-1,'motor':-1,'esc':-1},s={},y={'k05':0,'k09':3},r='h-lehim-mini.webp',w=1620,h=940,z=.36,k='Sıra videodaki Mini 5 Pro’dan alındı. Burun yukarıda.',
 a={'s15':-1,'k05':-1,'k09':-1},n=[
 (1120,230,[(1355,302,44,36),(1355,380,44,36),(1335,460,44,36)],'Sağ üstteki üç kablo, M1','Yukarıdan aşağı beyaz, siyah, kırmızı.',dict(yz=[(1200,315,'beyaz'),(1200,393,'siyah'),(1185,473,'kırmızı')])),
 (1120,810,[(1340,531,44,36),(1345,607,44,36),(1350,686,44,36)],'Sağ alttaki üç kablo, M4','Yukarıdan aşağı beyaz, siyah, kırmızı.',dict(yz=[(1190,544,'beyaz'),(1190,620,'siyah'),(1190,699,'kırmızı')])),
 (470,230,[(162,376,44,36),(165,460,44,36),(205,517,44,36)],'Sol üstteki üç kablo, M2','Yukarıdan aşağı kırmızı, siyah, beyaz.',dict(yz=[(330,389,'kırmızı'),(330,473,'siyah'),(345,540,'beyaz')])),
 (560,730,[(200,598,44,36),(210,675,44,36),(210,747,44,36)],'Sol alttaki üç kablo, M3','Yukarıdan aşağı kırmızı, siyah, beyaz.',dict(yz=[(350,611,'kırmızı'),(350,688,'siyah'),(350,760,'beyaz')]))]),
'neo-l':dict(p={'esc':-1},s={},y={'ys08':2,'ym05':1},r='h-lehim-neo.webp',w=1216,h=1344,z=.5,k='Sıra videodaki Neo 2’den alındı. Burun solda, drone ters duruyor.',
 a={'ys08':-1,'ym05':-1},n=[
 (330,470,[(430,280,32,36),(512,302,32,36),(600,318,32,36)],'M2 yazan üç kablo','B harfine siyah, W harfine beyaz, O harfine turuncu kablo gelir.',dict(yz=[(392,430,'siyah'),(506,430,'beyaz'),(632,430,'turuncu')])),
 (880,600,[(964,400,32,40),(1046,424,32,40),(1130,440,32,40)],'M3 yazan üç kablo','R harfine kırmızı, G harfine yeşil, L harfine mavi kablo gelir.',dict(yz=[(930,545,'kırmızı'),(1050,575,'yeşil'),(1155,560,'mavi')])),
 (130,1000,[(252,1136,32,40),(332,1152,32,40),(414,1184,32,40)],'M1 yazan üç kablo','B harfine siyah, W harfine beyaz, O harfine turuncu kablo gelir.',dict(yz=[(222,1262,'siyah'),(338,1262,'beyaz'),(470,1275,'turuncu')])),
 (900,1080,[(772,1240,32,36),(860,1268,32,36),(948,1284,32,36)],'M4 yazan üç kablo','R harfine kırmızı, G harfine yeşil, L harfine mavi kablo gelir.',dict(yz=[(740,1172,'kırmızı'),(862,1192,'yeşil'),(975,1212,'mavi')]))])}
