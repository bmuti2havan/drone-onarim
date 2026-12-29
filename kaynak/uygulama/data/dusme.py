# Düşme sonrası kontrol: (id, nereye, nasıl, iyi, sorunluysa hedef, resim{model})
D=[
('bat','Batarya','Bataryayı çıkarıp düz masaya koyun, bakın, koklayın.','Düz duruyor, çatlak ve koku yok','r:batarya_tehlike'),
('govde','Gövde','Kapakların birleşim çizgisini parmağınızla baştan sona gezin.','Aralık ve çatlak yok','i:ustkapak'),
('kol','Kollar ve menteşeler','Dört kolu açın, motorun yanından tutup oynatın. Sağı solla karşılaştırın.','Hepsi aynı sertlikte, çatlak yok','b:kol'),
('perv','Pervaneler','Pervaneleri çıkarıp ışığa tutun, kenarlarını tırnağınızla yoklayın.','Çentik ve eğrilik yok','r:pervane'),
('motor','Motorlar','Her motoru parmağınızla çevirin. İçine ışık tutun.','Hepsi aynı ve pürüzsüz','b:motor'),
('gimbal','Kamera askısı','Drone kapalıyken kamerayı yavaşça her yöne çevirin.','Takılmıyor, sarkmıyor','b:gimbal'),
('cam','Kamera camı','Camı ışığa tutun.','Çizik ve çatlak yok','i:gimbal'),
('sens','Sensör camları','Ön, arka ve alttaki küçük camlara bakın.','Temiz, düz ve sağlam','b:sensor'),
('giris','Şarj girişi ve kart yuvası','İçine ışık tutun.','Kum, toprak ve eğri uç yok','r:guc_yolu'),
('acil','Pervanesiz açılış','Pervaneler takılı değilken açın. Bir dakika dinleyin, koklayın.','Sesi geldi, koku ve ısınma yok','b:acilmiyor'),
('gtest','Kameranın açılış hareketi','Dokunmadan izleyin, uygulamadan görüntüye bakın.','Hareket edip düzeldi, görüntü geldi','b:gimbal'),
('uyari','Uygulamadaki uyarılar','Durum yazısına dokunup hepsini okuyun.','Kırmızı uyarı yok','r:uyariya_bak'),
('donus','Motorların dönüşü','Pervanesiz, çubukları aşağı ve içe çekip motorları beş saniye çalıştırın, sonra durdurun.','Dördü aynı anda başladı, sesleri aynı','b:motor'),
]
