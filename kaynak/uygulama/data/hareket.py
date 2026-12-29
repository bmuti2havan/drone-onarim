# Temel el hareketleri: her tamirde geçen on iş. y: yapılışı, ok: doğru sonuç, h: en sık hata, d: evde alıştırma, v: gerçek video (model -> adım, hareket sırası)
import re
E={}
def E_(i,ad,k,y,ok,h,d,v,n=''):E[i]=dict(ad=ad,k=k,y=y,ok=ok,h=h,d=d,v=v,n=n)
E_('vida','Vida sökme ve takma','Her tamirde var. Vida başı sağlam kalırsa işin yarısı bitmiştir.',
['Vidanın başına ışık tutun: altı köşeli yıldız mı, artı mı?','Ucu oturtun. Sağa sola oynuyorsa bir boy büyüğünü deneyin.','Tornavidayı dik tutun. Çevirmekten çok bastırın.','Sökerken saat yönünün tersine, sıkarken saat yönünde çevirin.','Takarken önce yarım tur ters çevirin. Vida “tık” diye yuvasına düşünce sıkmaya başlayın.','Başı oturunca durun.'],
'Vida iki parmak gücüyle dönüyor, başı pürüzsüz kalıyor.',
'Eğik tutup az bastırmak. Uç bir kez kayarsa vida başı bozulur, bir daha tutmaz.',
'Eski bir kumandanın arka vidalarını beş kez söküp takın.',{'mini':('s02',1),'mavic':('xs05',0),'neo':('ys04',3)},
'Plastiğe giren vidayı sonuna kadar zorlamayın, diş sıyırır.')
E_('tirnak','Tırnaklı kapağı açma','Kapaklar vidadan sonra kenardaki küçük tırnaklarla da tutar.',
['Bütün vidaların söküldüğüne bakın.','Plastik aleti birleşim çizgisine sokun. İki milimetre yeter.','Aleti yukarı kanırtmayın, kenar boyunca kaydırın. Her tırnak “tık” diye açılır.','Açılan yere ince bir kart bırakın, geri kapanmasın.','Kapağı iki parmak kalınlığında aralayın, altında bağlı kablo var mı bakın.'],
'Kapak iki parmakla kalkıyor, plastikte beyaz iz yok.',
'Bir köşeden tutup koparmaya çalışmak. Direnen yerde ya vida kalmıştır ya da kablo bağlıdır.',
'Eski bir televizyon kumandasının kapağını açıp kapatın.',{'mini':('s03',1),'mavic':('xs06',1),'neo':('yp02',1)},
'Metal tornavida kullanmayın, plastiği ezer, içerideki kabloyu keser.')
E_('isi','Yapıştırıcıyı ısıyla yumuşatma','Soketlerin ve filmlerin üstünde yapıştırıcı vardır. Isınınca sakız gibi yumuşar.',
['Saç kurutma makinesini ılık ayara alın, on santim uzakta tutun.','Hep gezdirin, bir noktada durmayın.','Yirmi saniye sonra parmağınızla dokunun. Elinizi yakmamalı.','Kenarından plastik uçla kaldırın. Direnirse yirmi saniye daha ısıtın.'],
'Yapıştırıcı uzayarak geliyor, plastik şeklini koruyor.',
'Acele edip dibine tutmak. Elinizi yakan ısı plastiği de eğer.',
'Bir kavanozun etiketini ısıtıp yırtmadan sökün.',{'mini':('s04',0),'mavic':('s04',0),'neo':('ys07',0)},
'Bataryanın yanında ısı kullanmayın. Batarya her zaman dışarıda olsun.')
E_('soket','Bastırmalı soketi ayırma ve takma','Kabloların çoğu karta böyle bağlanır: dik kalkar, dik oturur.',
['Batarya dışarıda mı, bir daha bakın.','Kablonun ucundaki küçük dikdörtgeni bulun. Kabloyu değil onu tutacaksınız.','Plastik ucu soketin kenarına sokup hafifçe yukarı kaldırın.','Bir kenarı, sonra öbür kenarı kalksın. Dik ayırın.','Takarken tam üstüne getirin, parmağınızla düz bastırın. “Tık” sesini duyun.'],
'Soket karta paralel duruyor, parmakla oynatınca kıpırdamıyor.',
'Kablosundan çekmek ya da eğri bastırmak. Uçları ezilir, o parça çalışmaz.',
'Eski bir telefonun içindeki soketi üç kez çıkarıp takın, sesini öğrenin.',{'mini':('s08',1),'mavic':('s08',1),'neo':('s08',1)},
'Oturmuyorsa bastırmayın. Kaldırıp yeniden hizalayın.')
E_('serit','Kilitli şerit kabloyu ayırma ve takma','Yassı kabloları küçük bir kilit tutar. Önce kilit açılır, sonra kablo çekilir.',
['Kilidi bulun: soketin kenarındaki ince, siyah ya da beyaz çubuk.','Tırnağınızla iki ucundan yukarı kaldırın. Dik durunca açılmıştır.','Kabloyu soketin hizasında düz çekin. Zorlamadan gelmeli.','Takarken kablonun ucunu dibine kadar düz itin.','Kilidi bastırıp kapatın. Kabloyu hafifçe çekin, gelmemeli.'],
'Kablo düz duruyor, ucundaki çizgi soketin iki yanına eşit uzaklıkta.',
'Kilidi açmadan çekmek. Ya kablo yırtılır ya kilit kırılır.',
'Bozuk bir klavye ya da yazıcı varsa içindeki şerit kabloyu çıkarıp takın.',{'mini':('ys07',1),'mavic':('xs12',4),'neo':('ys07',1)},
'Bazı kilitler yukarı kalkmaz, kabloya doğru bir milimetre dışarı kayar.')
E_('anten','Anten ucunu ayırma ve takma','Pirinç tanesi kadar yuvarlak metal uç. Uydu, kumanda ve görüntü sinyali buradan geçer.',
['Ucu bulun: ince kablonun sonundaki yuvarlak metal.','Plastik ucu metal başın altına sokun.','Tam yukarı kaldırın. Küçük bir “tık”la ayrılır.','Takarken başı yuvasının tam ortasına getirin, çevresi eşit olsun.','Parmağınızın ucuyla düz bastırın, “tık” sesini duyun.'],
'Uç yerinde hafifçe dönüyor ama çıkmıyor.',
'Yana çekmek ya da ortalamadan bastırmak. Yuvarlak baş yassılır, bir daha tutmaz.',
'Eski bir dizüstü bilgisayarın Wi-Fi kartındaki uçlarla deneyin.',{'mini':('s08',4),'mavic':('xs10',1),'neo':('ym08',5)},
'Ayırmadan önce renklerin yerine bakın. Mini 5 Pro’da her yuvanın yanında kablonun rengi Çince yazar: 黑 siyah, 橙 turuncu, 白 beyaz, 灰 gri. Neo 2’de C siyah, W beyaz kablonundur.')
E_('ped','Termal ped ve macun','Kartın ısısını soğutucuya bunlar taşır. Yanlış takılırsa drone ısınır, uyarı verir.',
['Soğutucuyu kaldırınca pedin hangi tarafta kaldığına bakın.','Ped temiz ve bütünse dokunmayın, olduğu gibi kullanın.','Yırtıldıysa aynı kalınlıkta yenisini kesip koyun, koruyucu filmini çıkarın.','Macun kuruduysa alkollü bezle bütünüyle silin.','Ortaya mercimek kadar yeni macun koyun. Soğutucu bastırınca kendiliğinden yayılır.'],
'Soğutucu dört köşesinden de oturuyor, altında boşluk yok.',
'Pedi atıp yerine bol macun sürmek. İnce bilgisayar macunu kalın boşluğu doldurmaz, kart ısınır.',
'Bir oyun hamurunu iki düz kapak arasında bastırın, nasıl yayıldığını görün.',{'mini':('m04',2),'mavic':('xm06',0),'neo':('ys06',3)},
'Drone’daki macun hamur gibidir. Yenisini alırken “termal hamur” diye sorun.')
E_('silikon','Soketi silikonla sabitleme','Uçuştaki titreşim soketi gevşetir. Bir damla silikon tutar.',
['Nötr silikon ya da sıcak silikon hazırlayın.','Soketin tam oturduğuna yeniden bakın.','Soketin yan kenarına, karta da değecek şekilde mercimek kadar sürün.','Üstünü kapatmayın.','Donana kadar kıpırdatmayın. Sıcak silikon iki dakikada, nötr silikon bir gecede sertleşir.'],
'Soket parmakla oynatınca kıpırdamıyor, üstü açık.',
'Bütün soketi kaplamak. Bir dahaki tamirde sökemezsiniz.',
'Bir kartonun üstüne on küçük nokta koyun, hepsi aynı boyda olana kadar deneyin.',{'mini':('m05',2),'mavic':('m05',2),'neo':('m05',2)},
'Sirke kokan silikon kullanmayın, kartı paslandırır.')
E_('lehim','Lehim sökme ve yapma','Bu işi drone’da öğrenmeyin. Önce bozuk bir kartta çalışın.',
['Pencereyi açın, gözlük takın. Havyayı 320 ile 350 derece arasına ayarlayın.','Ucu ıslak süngerle silin, üstüne azıcık taze lehim alın. Uç parlasın.','Noktaya toplu iğne başı kadar lehim pastası sürün.','Sökerken ucu noktaya değdirin. Lehim parlayınca kabloyu çekin, ucu kaldırın.','Yaparken önce noktayı bir saniye ısıtın, sonra lehimi noktaya verin.','Soğurken üflemeyin, kıpırdatmayın.'],
'Lehim parlak, küçük bir tepe gibi. Kablo hafifçe çekince oynamıyor.',
'Bir noktada üç saniyeden uzun durmak. Karttaki bakır yol kalkar, kart kullanılmaz olur.',
'Bozuk bir elektronik karta on kablo lehimleyip sökün. Beşi art arda parlak çıkmadan drone’a geçmeyin.',{'mini':('k09',3),'mavic':('xk11',1),'neo':('ym05',1)},
'Havyayı masaya değil, standına koyun.')
E_('tel','Kabloyu dar yerden geçirme','Motor kabloları kolun içinden geçer. İp ya da ince tel kılavuz olur.',
['Eski kabloyu çekmeden ucuna ince bir ip bağlayın. Kablo çıkarken ip kolun içinde kalsın.','İp yoksa ince bir teli karşı taraftan geçirin.','Yeni kabloların uçlarını tele yan yana dizin, bantla sarın. Uç sivri olsun.','Bir elinizle kabloyu itin, öbür elinizle teli yavaşça çekin.','Çıkınca bandı açın, kabloların boyunu eşitleyin.'],
'Kablolar öbür uçtan eşit boyda çıkıyor, kılıfları çizilmemiş.',
'Takılan kabloyu güçle çekmek. Kılıf keskin kenarda soyulur, kısa devre yapar.',
'Bir pipetin içinden iki ince kabloyu birlikte geçirin.',{'mini':('k08',2),'mavic':('k08',2),'neo':('k08',2)},
'Takılırsa geri alın, ucu biraz daha inceltip yeniden deneyin.')
SIRA=['vida','tirnak','isi','soket','serit','anten','ped','silikon','lehim','tel']
# adımdaki hareket -> el hareketi. Sıra önemli: en özel olan önce
KU=[('lehim',r'lehim'),('tel',r'(teli? yeni kol|tele bağla|kablolarını önce braketten|gövdenin içine çekin)'),
('silikon',r'(mercimek kadar|yanına daha da az|kabloyu ve hoparlör kablosunu da sabit|az yapıştırıcıyla|damla yapıştırıcıyla|yapıştırıcınızı hazırla)'),
('serit',r'(şerit kablo|kilidini kapat|kilitli soket|küçük kilit)'),
('isi',r'(ılık hava|ısıt|yumuşat|düşük ısı|yapıştırıcıyı temizle)'),
('anten',r'(anten u[cç]|anten kablosunu (ayır|tak|da tak)|iki anteni ayır|beyaz anten kablosunu da|anteni bağla)'),
('soket',r'(soket\w* (\w+ ){0,5}(kaldır|ayır|tak|bastır|gevşet|düz)|soket\w*[^.]*(ayır|bastır|kaldır|takın)|kablosunu (karta bağla|bağlayın|ayır)|kabloyu ayır|kabloyu soketine|kablosunu cımbızla tak|kabloyu anakarta tak|yan kabloları tek tek takın|kabloları tek tek ayırın|kalan kabloları ayırın|kabloyu cımbızla ayır)'),
('ped',r'(pembe macun|pedler|termal macun|alttaki macun|mavi termal|pedlere)'),
('tirnak',r'(plastik alet|aralığa sok|tırnak|kancas|kancalar|kenarından gevşet|kenarlarından yavaşça ayır|birleşim çizgisi|arkaya doğru yavaşça ilerle|karşı kenarı da aynı|kapağın köşesine|kabuğu plastik|aleti yan kenar)'),
('vida',r'(vida\w*[^.]*(sök|sık|tak|çık)|vidalayın|vidalarını|vidasını|iki vidayla|tornavidayı dik)')]
EL={('s03',4):'isi',('xs07',3):'ped',('s09',2):'ped',('xk06',3):'ped',('xk06',4):'ped',('m07',2):'vida',('m07',3):'anten',('m07u',0):'anten',('k05',0):'',('xk08',0):'',('k05',4):'lehim',('xk08',4):'lehim',('xs12',2):'anten',
('xm08',2):'',('xm06',2):'olc',('ys01',2):'',('xk05',2):'',('xk12',2):'soket',('ym07',3):'',('ym09',0):'soket',('xk09',0):'tel',('k06',3):'tel',('k07',4):'tel',('s14',2):'vida',('xs02',3):'vida'}
def bul(k,i,t):
    if re.match(r'[xy]?[tu]\d',k) or re.match(r'x?p\d',k):return ''
    if (k,i) in EL:return EL[(k,i)]
    s=t.lower().replace('i\u0307','i')
    if 'haritasını aç' in s or 'haritası sırayı' in s:return ''
    for h,r in KU:
        if re.search(r,s):return h
    return ''
