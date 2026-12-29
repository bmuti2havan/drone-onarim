// ================= EŞLEME: kayıtlar kişinin kendi hesabında da durur =================
const YET=new Map;const yetenek=ad=>{if(!YET.has(ad))YET.set(ad,(async()=>{try{return await window.claude?.use?.(ad)??null}catch{return null}})());return YET.get(ad)};
const DURUMLAR=['suruyor','bekliyor','servis','bitti','sil'];
// dışarıdan gelen kayıt (hesap, yedek, eski depo) temizlenmeden kullanılmaz
const temizle=x=>{if(!x||typeof x!=='object'||!/^[a-z0-9]{6,24}$/.test(x.id||'')||!V.J[x.m]?.[x.is])return null;
 const s=(v,n)=>v==null||v===''?undefined:String(v).slice(0,n),nm=v=>{const n=+v;return isFinite(n)?n:0},ob=v=>v&&typeof v==='object'&&!Array.isArray(v)?v:{},adm=(o,f)=>Object.fromEntries(Object.entries(ob(o)).filter(([k])=>V.A[k]).map(([k,v])=>[k,f(v)]).filter(([,v])=>v!==undefined));
 const o={...yeniKayit(x.m,x.is),id:x.id,bas:nm(x.bas)||Date.now(),gun:nm(x.gun),durum:DURUMLAR.includes(x.durum)?x.durum:'bekliyor',i:Math.max(0,Math.floor(nm(x.i))),sure:Math.max(0,nm(x.sure)),
 tam:adm(x.tam,v=>nm(v)||1),tik:adm(x.tik,v=>Array.isArray(v)?v.map(z=>String(z).slice(0,6)).slice(0,40):undefined),vid:adm(x.vid,v=>Math.max(0,Math.min(99,Math.round(nm(v))))),not:adm(x.not,v=>s(v,2000)),test:adm(x.test,v=>v==='g'||v==='k'?v:undefined),boy:adm(x.boy,v=>s(v,60)),kap:{},
 parca:Object.fromEntries(Object.entries(ob(x.parca)).filter(([k])=>/^[\w]{1,30}$/.test(k)).map(([k,v])=>[k,{...(ob(v).ad?{ad:s(v.ad,60)}:{}),f:Math.max(0,nm(ob(v).f))}]))};
 for(const [k,n] of [['ad',80],['sahip',80],['tel',30],['seri',40],['arz',600],['coz',200],['genel',3000]]){const v=s(x[k],n);if(v!==undefined)o[k]=v}
 if(x.iscilik)o.iscilik=Math.max(0,nm(x.iscilik));if(x.son)o.son=nm(x.son);if(x.sc)o.sc=nm(x.sc);if(x.evde)o.evde=1;if(x.eski)o.eski=1;if(Array.isArray(x.yapilan))o.yapilan=x.yapilan.map(y=>String(y).slice(0,300)).slice(0,20);
 return o};
let ES={db:null,uid:null,hazir:false,yazar:null,kirli:new Set,isliyor:false,zam:0,hata:0};
const esleKirli=id=>{ES.kirli.add(id);if(ES.hazir&&!ES.zam)ES.zam=setTimeout(esleYaz,1400)};
const esleDurumu=()=>ES.yazar===true?'Kayıtlarınız hesabınızda saklanıyor, başka cihazda da açılır. Yalnız siz görürsünüz.':ES.yazar===false||!ES.db?'Kayıtlarınız bu cihazda saklanıyor. Başka cihaza taşımak için Ayarlar sayfasından yedek alın.':ES.hazir?'Kayıtlarınız hesabınızda saklanacak, başka cihazda da açılır.':'Kayıtlarınız bu cihazda. Hesabınıza bağlanılıyor.';
const ayarBelge=()=>({_:'ayar',gun:D.ayarG||1,m:D.m,el:D.el,har:{...D.har},ayar:{yazi:D.ayar.yazi,tema:D.ayar.tema,hiz:D.ayar.hiz,para:D.ayar.para}});
async function esleYaz(){ES.zam=0;if(!ES.hazir||ES.isliyor||ES.yazar===false)return;ES.isliyor=true;
 while(ES.kirli.size){const id=ES.kirli.values().next().value;ES.kirli.delete(id);const v=id==='ayar'?ayarBelge():D.kay[id];if(!v)continue;
  try{await ES.db.collection('data/users/'+ES.uid).doc(id).set(JSON.parse(JSON.stringify(v)));ES.yazar=true;ES.hata=0}
  catch(e){if(e?.code==='unavailable'||e?.code==='resource_exhausted'){ES.kirli.add(id);if(++ES.hata<6)ES.zam=setTimeout(esleYaz,4000*ES.hata);break}ES.yazar=false;break}}
 ES.isliyor=false}
async function esleBasla(){const [db,us]=await Promise.all([yetenek('db'),yetenek('user')]);if(!db||!us){ES.yazar=false;return}let u=null;try{u=await us.id()}catch{}if(!u){ES.yazar=false;return}ES.db=db;ES.uid=u;
 try{db.collection('data/users/'+u).onSnapshot(sn=>{if(sn.metadata.fromCache||sn.metadata.hasPendingWrites&&ES.hazir)return;let deg=false;const var_=new Set;
  for(const d of sn.docs){const x=d.data();if(!x)continue;var_.add(d.id);
   if(d.id==='ayar'){if((+x.gun||0)>(D.ayarG||0)){D.ayarG=+x.gun;if(M[x.m]&&!D.m)D.m=x.m;if([1,2,3,4].includes(x.el))D.el=x.el;if(x.har&&typeof x.har==='object')D.har=Object.fromEntries(Object.keys(x.har).filter(k=>V.E[k]).map(k=>[k,1]));const a=x.ayar||{};if([0,1,2].includes(a.yazi))D.ayar.yazi=a.yazi;if(['oto','light','dark'].includes(a.tema))D.ayar.tema=a.tema;if([.8,.92,1.05].includes(a.hiz))D.ayar.hiz=a.hiz;if(['TL','USD','EUR','SYP'].includes(a.para))D.ayar.para=a.para;gorunum();deg=true}continue}
   const t=temizle({...x,id:d.id}),y=D.kay[d.id];if(t&&(!y||t.gun>y.gun)&&TM?.r?.id!==d.id){D.kay[d.id]=t;deg=true}}
  if(!D.m){const r=kayitlar()[0];if(r){D.m=r.m;deg=true}}
  if(!ES.hazir){ES.hazir=true;if(sn.docs.length)ES.yazar=true;for(const r of Object.values(D.kay)){const s=sn.docs.find(d=>d.id===r.id)?.data();if(!s||(+s.gun||0)<r.gun)ES.kirli.add(r.id)}if(!var_.has('ayar')&&D.ayarG)ES.kirli.add('ayar');if(ES.kirli.size)esleYaz();}
  if(deg){kaydet();if(['ariza','defter',''].includes(location.hash.slice(1))&&!$('dialog[open]'))ciz(true)}},()=>{ES.hazir=false;ES.yazar=false})}catch{ES.yazar=false}}
