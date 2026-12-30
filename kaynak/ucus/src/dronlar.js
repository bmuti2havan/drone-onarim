// Drone değerleri. DJI: üreticinin sayfasındaki hız, eğim ve görüş açısı. FPV: videolardaki parçalara yakın tipik değerler.
export const DR={
 mini:{ad:'Mini 5 Pro',tip:'dji',kg:.2499,r:.19,kir:3,
  hiz:{C:[6,3,3],N:[12,6,6],S:[18,10,6]},egim:38,don:{C:40,N:100,S:180},cap:76.2,gim:[-90,55],sure:36*60,ses:[230,.5],cekirdek:.35},
 mavic:{ad:'Mavic 3T',tip:'dji',kg:.92,r:.28,kir:3,
  hiz:{C:[5,1.5,1.5],N:[15,6,6],S:[21,8,6]},egim:35,don:{C:45,N:100,S:200},cap:76.2,gim:[-90,35],sure:45*60,ses:[165,.7],cekirdek:.25,termal:1},
 neo:{ad:'Neo 2',tip:'dji',kg:.151,r:.12,kir:5.5,
  hiz:{C:[3,.5,.5],N:[8,3,3],S:[12,5,3]},egim:38,don:{C:40,N:90,S:150},cap:112,gim:[-90,60],sure:19*60,ses:[330,.4],cekirdek:.6},
 fpv:{ad:'FPV 4S analog',tip:'fpv',goz:'analog',kg:.62,itki:7,v0:60,tau:.036,kir:6.5,r:.15,h:4,mah:1500,tepe:85,cap:122,aci:25,ses:[1,.9]},
 fpv6:{ad:'FPV 6S dijital',tip:'fpv',goz:'o3',kg:.74,itki:8.6,v0:69,tau:.028,kir:6.5,r:.15,h:6,mah:1300,tepe:105,cap:132,aci:28,ses:[1,1]}
};
