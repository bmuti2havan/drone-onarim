// Dersler. Her adım: s = söylenen ve yazılan cümle, k = kurulum, b = bitti mi
import {yer} from './arazi.js';
const Y=(x,h,z)=>[x,yer(x,z)+h,z],hal=(s,x,h,z,r=2.2)=>({s,h:Y(x,h,z),r});
const dur=(t,f)=>{let n=0;return{b:(o,dt)=>(n=f(o)?n+dt:0)>=t,yuz:()=>n/t,sf:()=>{n=0}}};
const bak=(x,z)=>o=>{const y=o.u.yon(),h=Math.atan2(-(x-o.u.p.x),-(z-o.u.p.z));return Math.abs(Math.atan2(Math.sin(h-y),Math.cos(h-y)))<.16};
const hiz=o=>o.u.v.length(),yuk=o=>o.u.p.y-yer(o.u.p.x,o.u.p.z);
export const DERS={dji:[
 {id:'serbest',ad:'Serbest uçuş',a:'Kural yok, süre yok'},
 {id:'kalk',ad:'Kalk, dur, in',a:'Sol çubuk',iyi:55,ad_:[
  {s:'“Kalk” düğmesine basın.',b:o=>o.u.durum==='ucus'},
  {s:'Sol çubuğu yukarı itin. On metreye çıkın.',b:o=>yuk(o)>9.6},
  {s:'Çubukları bırakın. Drone havada kendi durur.',...dur(3,o=>hiz(o)<.5)},
  {s:'Sol çubuğu aşağı çekin. Üç metreye inin.',b:o=>yuk(o)<3.2},
  {s:'Sol çubuğu aşağıda tutun. Drone yere iner, motorlar durur.',b:o=>o.u.durum==='yerde'}]},
 {id:'yon',ad:'Dört yöne uçuş',a:'Sağ çubuk',iyi:60,hava:6,ad_:[
  hal('Sağ çubuğu ileri itin. Turuncu halkanın içine girin.',0,6,-26),hal('Sağ çubuğu sağa itin.',20,6,-26),hal('Sağ çubuğu geri çekin.',20,6,-4),hal('Sağ çubuğu sola itin. Başladığınız yere dönün.',0,6,-4),
  {s:'Bırakın. Drone fren yapıp durur.',...dur(2,o=>hiz(o)<.4)}]},
 {id:'burun',ad:'Burnunu çevirme',a:'Yön karışınca ne yapılır',iyi:75,hava:8,ad_:[
  {s:'Sol çubuğu sola itin. Kırmızı ambarı ekranın ortasına alın.',...dur(1.2,bak(-64,-74))},
  {s:'Sol çubuğu sağa itin. Yarım inşaatı ortaya alın.',...dur(1.2,bak(72,-92))},
  hal('Şimdi ileri uçun. Drone burnunun baktığı yere gider.',24,8,-31,2.6),
  {s:'Burnunuzu kendinize, kalkış yerine çevirin.',...dur(1.2,bak(0,4))},
  {s:'Şimdi drone size bakıyor. Sağa itince sizin solunuza gider. Yavaşça halkaya gidin.',h:Y(8,8,-41),r:2.6}]},
 {id:'tur',ad:'Binanın çevresinde tur',a:'İki çubuk birlikte',iyi:110,hava:12,bas:[30,-60,-.7],ad_:[0,1,2,3,4,5,6,7].map(i=>{const a=2.35+i*Math.PI/4,x=72+Math.sin(a+Math.PI)*31,z=-92+Math.cos(a+Math.PI)*27;return hal(i===0?'Halkaları sırayla geçin. Bina hep ekranda kalsın.':i===2?'Yan giderken sol çubukla yavaşça dönün.':i===5?'Güzel. Kamerayı biraz aşağı eğin, binayı üstten görün.':'',x,12,z,3)})},
 {id:'eve',ad:'Eve dönüş ve iniş',a:'Kaybolursanız basılacak düğme',iyi:80,hava:10,ad_:[
  hal('İleri uçun ve halkaya girin. Kalkış yerinden uzaklaşın.',-30,14,-52,3),
  {s:'“Eve dön” düğmesine basın.',b:o=>o.u.durum==='rth'},
  {s:'Elinizi çekin. Drone önce yükselir, eve gelir ve kendi iner.',b:o=>o.u.durum==='yerde'}]},
 {id:'isi',ad:'Isı kamerasıyla arama',a:'Ormanda üç kişi kayıp',iyi:240,hava:25,yalniz:'mavic',ad_:[
  {s:'“Isı” düğmesine basın. Sıcak olan parlak görünür.',b:o=>o.isi},
  {s:'Kamerayı aşağı eğin ve ağaçların arasını tarayın. Birinciyi ekranın ortasında tutun.',ara:1},{s:'İkinci kişiyi bulun.',ara:1},{s:'Son bir kişi kaldı.',ara:1}]}
],fpv:[
 {id:'serbest',ad:'Serbest uçuş',a:'Kural yok, süre yok'},
 {id:'kalk',ad:'Havada kalma',a:'Gaz ve denge',iyi:45,ad_:[
  {s:'Gaz en aşağıdayken “ARM” düğmesine basın.',b:o=>o.u.arm},
  {s:'Gazı yavaşça artırın. İki metreye çıkın.',b:o=>yuk(o)>1.9},
  {s:'Çok yükselmeden ve çok kaymadan havada kalın.',...dur(8,o=>yuk(o)>.8&&yuk(o)<7&&Math.hypot(o.u.p.x,o.u.p.z)<14)},
  {s:'Gazı yavaşça azaltın ve inin.',...dur(.6,o=>o.u.yerde&&hiz(o)<.5)}]},
 {id:'ileri',ad:'İleri git, dur',a:'Hızlanma ve fren',iyi:35,ad_:[
  hal('Kalkın, sağ çubuğu ileri itin ve halkadan geçin.',0,3,-22,2.4),
  {s:'Sağ çubuğu geri çekin. Drone yavaşlasın ve dursun.',...dur(1,o=>hiz(o)<1.4&&!o.u.yerde)},
  {s:'FPV drone kendi fren yapmaz. Kalkış yerine geri dönün.',h:Y(0,3,0),r:3}]},
 {id:'donus',ad:'Yatarak dönüş',a:'Sağ ve sol çubuk birlikte',iyi:45,ad_:[
  hal('Kalkın ve ilk halkadan geçin.',0,4,-20,2.6),hal('Aynı anda iki çubuğu da sağa itin. Drone yatarak döner.',17,4,-36,2.6),hal('Şimdi ikisini de sola.',0,4,-52,2.6),hal('Yine sağa.',16,4,-68,2.6),hal('Geniş bir dönüşle geri gelin.',34,5,-50,3),hal('',24,4,-24,3)]},
 {id:'kapi',ad:'Üç kapı',a:'Kapının ortasından geçin',iyi:32,kapi:3},
 {id:'yaris',ad:'Yarış turu',a:'Kapılar ve ambar, süre tutulur',iyi:45,kapi:8},
 {id:'insaat',ad:'İnşaatın içinden',a:'Dar yer, yavaş gaz',iyi:70,bas:[72,-50,0],ad_:[
  hal('Kalkın ve binaya yaklaşın.',72,2.4,-72,2.2),{s:'Alt kattaki açıklıktan içeri girin.',b2:[1.5,1.6,2.5]},{s:'Arka taraftan çıkın.',b2:[-3,1.7,-10]},hal('Binanın üstünden aşarak geri dönün.',70,16,-92,4),hal('',72,5,-60,3)]},
 {id:'takla',ad:'İlk takla',a:'ACRO ister',iyi:40,acro:1,hava:0,ad_:[
  {s:'Kalkın ve yirmi metreye çıkın. Yüksekte hata yapmak güvenlidir.',b:o=>yuk(o)>19},
  {s:'Kısa bir gaz verin, sağ çubuğu sonuna kadar sağa itin. Bir tam tur dönün.',takla:1},
  {s:'Çubuğu bırakın, ufku düzeltin ve gazla düşüşü durdurun.',...dur(1.2,o=>o.u.egim()<.5&&o.u.v.y>-2&&yuk(o)>2)},
  {s:'Bir de ileri takla atın. Sağ çubuğu sonuna kadar ileri itin.',takla:2},
  {s:'Harika. Ufku yeniden düzeltin.',...dur(1.2,o=>o.u.egim()<.5&&o.u.v.y>-2&&yuk(o)>2)}]}
]};
