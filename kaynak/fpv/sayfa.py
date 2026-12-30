import sys,html,re; sys.path.insert(0,'/home/claude/fpv'); import metin
h=html.escape
CSS='''
@font-face{font-family:Govde;src:url(../yazi-a.woff2) format("woff2");font-weight:200 800;unicode-range:U+0000-00FF,U+0131,U+2000-206F}
@font-face{font-family:Govde;src:url(../yazi-ax.woff2) format("woff2");font-weight:200 800;unicode-range:U+0100-02BA}
@font-face{font-family:Baslik;src:url(../yazi-s.woff2) format("woff2");font-weight:1 1000;unicode-range:U+0000-00FF,U+0131,U+2000-206F}
@font-face{font-family:Baslik;src:url(../yazi-sx.woff2) format("woff2");font-weight:1 1000;unicode-range:U+0100-02BA}
:root{color-scheme:light;--zemin:#f2f8f7;--kagit:#fff;--yazi:#0b2d32;--yazi2:#456468;--ciz:#cddfdc;--mat:#a9dad4;--koyu:#08343a;--koyuy:#eefaf8;--sar:#7a5200;--sarz:#fff3d6;--uc:#ff6a1f}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--zemin:#091a1c;--kagit:#0f2629;--yazi:#e8f3f1;--yazi2:#a6bfbc;--ciz:#24454a;--mat:#1d5957;--koyu:#d6efec;--koyuy:#08343a;--sar:#f3cf84;--sarz:#362807}}
*{box-sizing:border-box}body{margin:0;background:var(--zemin);color:var(--yazi);font:400 1.0625rem/1.55 Govde,system-ui,sans-serif}
h1,h2,h3{font-family:Baslik,Govde,sans-serif;font-weight:800;line-height:1.1;margin:0;text-wrap:balance}h1{font-size:2.2rem}h2{font-size:1.6rem;margin:2.2rem 0 .9rem}h3{font-size:1.3rem}
header{background:var(--mat);padding:1rem 1rem 1.6rem}main,header>div{max-width:44rem;margin:auto}main{padding:0 1rem 3rem}
a{color:inherit}.geri{display:inline-block;padding:.5rem 0;font-weight:700}p{margin:.5rem 0}ul{padding-left:1.2rem;margin:.5rem 0}li{margin:.25rem 0}
.uyari{background:var(--sarz);color:var(--sar);border-radius:12px;padding:.8rem 1rem;margin-top:1rem}
.parcalar{display:grid;grid-template-columns:repeat(auto-fill,minmax(10rem,1fr));gap:.8rem}
figure{margin:0;background:var(--kagit);border:1px solid var(--ciz);border-radius:12px;overflow:hidden}figure img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}figcaption{padding:.6rem .7rem;font-size:.95rem;line-height:1.4}
.adim{border-top:2px solid var(--ciz);padding:1.3rem 0}video{width:100%;aspect-ratio:16/9;background:#000;border-radius:10px;margin:.8rem 0;display:block}
.dinle{font:inherit;font-weight:700;border:0;border-radius:999px;padding:.7rem 1.2rem;background:var(--koyu);color:var(--koyuy);cursor:pointer}
label{display:flex;gap:.6rem;align-items:center;margin-top:.8rem;font-weight:700}input{width:1.5rem;height:1.5rem;accent-color:var(--uc)}
#sayac{font-weight:700}
'''
JS='''
const A=new Audio();let son=null;
function bitti(){if(son){son.textContent='Sesli dinle';son=null}}
A.onended=bitti;
document.querySelectorAll('.dinle').forEach(b=>b.onclick=()=>{if(son===b){A.pause();bitti();return}bitti();A.src=b.dataset.s;A.play().then(()=>{son=b;b.textContent='Durdur'}).catch(()=>{b.textContent='Ses açılamadı, tekrar deneyin'})});
let D={};try{D=JSON.parse(localStorage.getItem('fpv')||'{}')}catch(e){}
const K=[...document.querySelectorAll('input[data-k]')];
function say(){document.getElementById('sayac').textContent=K.filter(x=>x.checked).length+' / '+K.length+' adım tamam'}
K.forEach(x=>{x.checked=!!D[x.dataset.k];x.onchange=()=>{D[x.dataset.k]=x.checked;try{localStorage.setItem('fpv',JSON.stringify(D))}catch(e){}say()}});say();
document.querySelectorAll('video').forEach(v=>v.onplay=()=>document.querySelectorAll('video').forEach(o=>o!==v&&o.pause()));
'''
P=''.join(f'<figure><img src="p-{k}.webp" alt="{h(a)}" loading="lazy"><figcaption><b>{h(a)}</b><br>{h(t)}</figcaption></figure>' for k,a,t,_,_ in metin.PARCA)
S=''.join(f'''<section class="adim"><h3>{i}. {h(a[1])}</h3><video controls muted playsinline preload="none" poster="k-{i:02}.webp" src="v-{i:02}.mp4"></video><p>{h(a[4])}</p><ul>{''.join(f'<li>{h(x)}</li>' for x in a[5])}</ul><button type="button" class="dinle" data-s="ses-{i:02}.mp3">Sesli dinle</button><label><input type="checkbox" data-k="{a[0]}">Bu adımı yaptım</label></section>''' for i,a in enumerate(metin.ADIM,1))
B=''.join(f'<section class="adim"><h3>{h(a)}</h3><p>{h(t)}</p></section>' for a,t in metin.SONRA)
open('/home/claude/drone-onarim/fpv/index.html','w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sıfırdan FPV drone toplama</title><style>{CSS}</style>
<header><div><a class="geri" href="../">‹ Ana sayfa</a><h1>Sıfırdan FPV drone toplama</h1><p>Parçaları tek tek lehimleyip birleştiriyoruz. Bu bölüm DJI dronları için değil, parçadan yapılan FPV dronu içindir.</p></div></header>
<main><p class="uyari">Lehim yaparken pil bağlı olmasın, pervane takılı olmasın. Camı açın, dumanı solumayın. Havya ucuna dokunmayın.</p>
<h2>Parçalar</h2><div class="parcalar">{P}</div>
<h2>Alet çantası</h2><ul>{''.join(f'<li>{h(x)}</li>' for x in metin.ALET)}</ul>
<h2>Montaj</h2><p id="sayac"></p><p>Videolar hızlandırılmıştır ve sessizdir.</p>{S}
<h2>İlk pil ve ayarlar</h2><p class="uyari">Bu kısım videoda yok. Güvenlik için ben ekledim.</p>{B}
<p>Görüntüler: Drone Mesh kanalının montaj videosu (2021). Parçaların bir kısmı artık satılmıyor olabilir.</p></main><script>{JS}</script></html>''')
