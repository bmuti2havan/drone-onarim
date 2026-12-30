// Dersler: hepsi gerçek yerde. Her adım: s = söylenen ve yazılan cümle, b = bitti mi, h = halka
import {yer} from './saha.js';
const dur=(t,f)=>{let n=0;return{b:(o,dt)=>(n=f(o)?n+dt:0)>=t,yuz:()=>n/t,sf:()=>{n=0}}},h=(s,x,y,z,r=1.8)=>({s,h:[x,y,z],r});
const bak=(x,z)=>o=>{const y=o.u.yon(),k=Math.atan2(-(x-o.u.p.x),-(z-o.u.p.z));return Math.abs(Math.atan2(Math.sin(k-y),Math.cos(k-y)))<.16};
const hiz=o=>o.u.v.length(),yuk=o=>o.u.p.y-o.u.ev.y;
// Fotoğrafları çeken drone'un pencereden giriş yolu
const PEN1=[h('Önünüzdeki sıra pencerelere yaklaşın.',-30,7,-14,2.4),h('Durun. Halka açık pencerenin önünde. Karşısına geçin.',-23,8,-19.2,1.3),h('Çok yavaş ilerleyin ve camdan içeri girin.',-20.4,7.8,-16.6,.62),h('İçeridesiniz. Kolonlara dikkat edin.',-19.3,7.8,-14.4,.9),h('',-15.2,7.4,-11.8,1),h('Salonun ucunda dönün.',-17.8,7,-8,1),h('Aynı pencereye geri gelin.',-18.6,7.5,-14,.9),h('Işığa doğru, yavaşça çıkın.',-20.4,7.8,-16.6,.62),h('Çıktınız. Binadan uzaklaşın.',-26,8,-19,2)];
const PEN2=[h('Açık bölmenin karşısına geçin.',39,16,-19,1.6),h('Yavaşça içeri girin.',35.5,15.9,-18,.9),h('Kirişlerin altından düz devam edin.',30.8,15.3,-18,1),h('',24.3,15.3,-17.4,1),h('Kolonların arasından salonun ucuna.',17.5,15,-16.3,1),h('Sola dönün.',13.8,14.9,-13.6,1),h('Geri dönüş yolu burada.',18.3,14.5,-12.8,1),h('',24.5,14.4,-13,1),h('Çıkışı görüyorsunuz.',30.3,14.4,-14.2,1),h('',33.2,15.6,-17.6,.9),h('Dışarı çıkın.',39,16,-19,1.8)];
const TUR=[0,1,2,3,4,5,6,7].map(i=>{const a=Math.PI-i*Math.PI/4;return h(i===0?'Halkaları sırayla geçin. Bina hep ekranda kalsın.':i===2?'Yan giderken sol çubukla yavaşça dönün.':i===5?'Kamerayı biraz aşağı eğin, çatıları izleyin.':'',58*Math.cos(a)+2,40,50*Math.sin(a)-4,3.2)});
export const DERS={dji:[
 {id:'serbest',ad:'Serbest uçuş',a:'Pencereden girin, odaları gezin'},
 {id:'kalk',ad:'Kalk, dur, in',a:'Sol çubuk',iyi:55,ad_:[
  {s:'“Kalk” düğmesine basın.',b:o=>o.u.durum==='ucus'},
  {s:'Sol çubuğu yukarı itin. On metreye çıkın.',b:o=>yuk(o)>9.6},
  {s:'Çubukları bırakın. Drone havada kendi durur.',...dur(3,o=>hiz(o)<.6)},
  {s:'Sol çubuğu aşağı çekin. Üç metreye inin.',b:o=>yuk(o)<3.2},
  {s:'Sol çubuğu aşağıda tutun. Drone yere iner, motorlar durur.',b:o=>o.u.durum==='yerde'}]},
 {id:'yon',ad:'Dört yöne uçuş',a:'Sağ çubuk',iyi:70,hava:5,bas:[-56,-4,-Math.PI/2],ad_:[
  h('Sağ çubuğu ileri itin. Turuncu halkanın içine girin.',-44,6,-4),h('Sağ çubuğu sağa itin.',-44,6,6),h('Sağ çubuğu geri çekin.',-56,6,6),h('Sağ çubuğu sola itin. Başladığınız yere dönün.',-56,6,-4),
  {s:'Bırakın. Drone fren yapıp durur.',...dur(2,o=>hiz(o)<.5)}]},
 {id:'burun',ad:'Burnunu çevirme',a:'Yön karışınca ne yapılır',iyi:75,hava:9,bas:[-56,-4,-Math.PI/2],ad_:[
  {s:'Sol çubuğu sağa itin. Drone olduğu yerde döner. Arkanıza bakın.',...dur(1.2,bak(-90,-4))},
  {s:'Sol çubuğu sola itin. Değirmeni ekranın ortasına alın.',...dur(1.2,bak(0,-4))},
  h('Şimdi ileri uçun. Drone burnunun baktığı yere gider.',-42,10,-4,2.2),
  {s:'Burnunuzu kendinize, kalkış yerine çevirin.',...dur(1.2,bak(-56,-4))},
  h('Şimdi drone size bakıyor. Sağa itince sizin solunuza gider. Yavaşça halkaya gidin.',-46,10,-12,2.2)]},
 {id:'pencere',ad:'Camdan içeri gir',a:'Gerçek drone’un girdiği pencere',iyi:120,hava:6,ad_:PEN1},
 {id:'salon',ad:'Üst kattaki salon',a:'Kolonların arasında dar uçuş',iyi:170,hava:15,bas:[46,-24,Math.PI/2],ad_:PEN2},
 {id:'tur',ad:'Değirmenin çevresinde tur',a:'İki çubuk birlikte',iyi:130,hava:38,bas:[-64,-4,-Math.PI/2],ad_:TUR},
 {id:'eve',ad:'Eve dönüş ve iniş',a:'Kaybolursanız basılacak düğme',iyi:90,hava:12,ad_:[
  h('Yükselerek ileri uçun ve halkaya girin.',-28,24,4,3),
  {s:'“Eve dön” düğmesine basın.',b:o=>o.u.durum==='rth'},
  {s:'Elinizi çekin. Drone önce yükselir, eve gelir ve kendi iner.',b:o=>o.u.durum==='yerde'}]}
],fpv:[
 {id:'serbest',ad:'Serbest uçuş',a:'Pencereden girin, odaları gezin'},
 {id:'kalk',ad:'Havada kalma',a:'Gaz ve denge',iyi:45,ad_:[
  {s:'Gaz en aşağıdayken “ARM” anahtarına basın.',b:o=>o.u.arm},
  {s:'Gazı yavaşça artırın. İki metreye çıkın.',b:o=>yuk(o)>1.9},
  {s:'Çok yükselmeden ve çok kaymadan havada kalın.',...dur(8,o=>yuk(o)>.8&&yuk(o)<7&&Math.hypot(o.u.p.x-o.u.ev.x,o.u.p.z-o.u.ev.z)<13)},
  {s:'Gazı yavaşça azaltın ve inin.',...dur(.6,o=>o.u.yerde&&hiz(o)<.5)}]},
 {id:'ileri',ad:'İleri git, dur',a:'Hızlanma ve fren',iyi:35,bas:[-66,-4,-Math.PI/2],ad_:[
  h('Kalkın, sağ çubuğu ileri itin ve halkadan geçin.',-50,4,-4,2.2),
  {s:'Sağ çubuğu geri çekin. Drone yavaşlasın ve dursun.',...dur(1,o=>hiz(o)<1.4&&!o.u.yerde)},
  {s:'FPV drone kendi fren yapmaz. Kalkış yerine geri dönün.',h:[-66,4,-4],r:3}]},
 {id:'kiris',ad:'Kirişlerin altından',a:'İki binanın arasındaki geçit',iyi:32,ad_:[
h('Kalkın. Tam karşıda, paslı kirişlerin altında geçit var.',-33,5.2,3.4,2),h('Kirişlerin altından geçin. Yüksekliği sabit tutun.',-20,4.4,3.6,1.6),h('',-4,4.2,3.3,1.6),h('',9,5.4,3.4,1.8),h('Geçitten çıktınız. Yükselin.',20,6,2.5,2),h('',24,14,3,2.6),h('Kirişlerin bu kez üstünden geri dönün.',10,20,3.5,3),h('',-10,18,3.5,3),h('Avluya geri dönün.',-42,10,-4,3)]},
 {id:'pencere',ad:'Camdan içeri gir',a:'Gerçek drone’un girdiği pencere',iyi:60,ad_:PEN1},
 {id:'salon',ad:'Üst kattaki salon',a:'Kolonların arasında dar uçuş',iyi:90,bas:[46,-27,Math.PI/2],ad_:[h('Kalkın ve üst kattaki açık bölmeye çıkın.',44,14,-23,2.6),...PEN2]},
 {id:'takla',ad:'İlk takla',a:'ACRO ister',iyi:40,acro:1,bas:[-58,-4,-Math.PI/2],ad_:[
  {s:'Kalkın ve yirmi metreye çıkın. Yüksekte hata yapmak güvenlidir.',b:o=>yuk(o)>19},
  {s:'Kısa bir gaz verin, sağ çubuğu sonuna kadar sağa itin. Bir tam tur dönün.',takla:1},
  {s:'Çubuğu bırakın, ufku düzeltin ve gazla düşüşü durdurun.',...dur(1.2,o=>o.u.egim()<.5&&o.u.v.y>-2&&yuk(o)>2)},
  {s:'Bir de ileri takla atın. Sağ çubuğu sonuna kadar ileri itin.',takla:2},
  {s:'Harika. Ufku yeniden düzeltin.',...dur(1.2,o=>o.u.egim()<.5&&o.u.v.y>-2&&yuk(o)>2)}]}
]};

// Şehir dersleri: aynı temel adımlar, kalkış yerine göre
export const sehirDers=(tip,TUR)=>{const L=DERS[tip].filter(d=>['serbest','kalk','takla'].includes(d.id)).map(d=>({...d,bas:undefined,a:d.id==='serbest'?'Bütün şehir açık, istediğiniz yere uçun':d.a}));if(TUR)L.splice(2,0,{id:'tur-'+TUR.id,ad:TUR.ad,a:TUR.a,iyi:tip==='fpv'?90:170,hava:tip==='fpv'?0:10,ad_:TUR.h.map(([x,y,z],i)=>h(i===0?TUR.s:'',x,y,z,TUR.r||5))});if(tip==='dji'){const e=DERS.dji.find(d=>d.id==='eve');L.push({...e,bas:undefined,ad_:[{s:'Otuz metreye yükselin, sonra uzağa uçun.',b:o=>yuk(o)>28&&Math.hypot(o.u.p.x-o.u.ev.x,o.u.p.z-o.u.ev.z)>60},...e.ad_.slice(1)]})}return L};
