# Aletler: id -> ad, ne, nasıl kullanılır, yerine ne olur, çizim türü
T={}
def t(i,ad,ne,nas,yer='',ciz='',lz=1):T[i]=dict(ad=ad,ne=ne,n=nas,y=yer,c=ciz,lz=lz)
t('el','Yalnız eliniz','Alet gerekmez.','Ellerinizi yıkayıp kurulayın. Metal bir yere dokunup üstünüzdeki elektriği boşaltın.','','el',0)
t('uc','Hassas tornavida seti','Bu adımda doğru ucu vidaya bakarak seçersiniz: başı altı köşeli yıldızsa T5 ya da T3, artı işareti gibiyse PH00 ya da PH000.','Ucu vidaya oturtun, sağa sola oynamamalı. Dik tutun, bastırarak çevirin.','Büyük tornavida kullanmayın, vida başını bozar.','uclar')
t('t3','T3 tornavida','Altı köşeli çok küçük yıldız uç. IMU, hoparlör ve Neo 2’nin gövde vidalarında kullanılır.','Vida çok küçüktür, iki parmakla çevirin.','Neo 2’de T4 de oturur.','t3')
t('t5','T5 tornavida','Altı köşeli küçük yıldız uç, T3’ten biraz büyük. Mavic’in kabuk vidalarında kullanılır.','Dik tutup bastırarak çevirin.','','t5')
t('ph000','PH000 tornavida','Çok küçük artı uç. Mavic’te içerideki braket, fan ve sensör vidalarında kullanılır.','Uç vidadan küçükse kayar. Kayıyorsa PH00 deneyin.','','ph')
t('uzun','Uzun uçlu ince tornavida','Mavic’te bir vida derin bir deliğin dibindedir, kısa uç yetişmez.','Ucu mıknatıslıysa vidayı da çeker.','İnce saplı saatçi tornavidası olabilir.','uzun')
t('tornavida','Kutudan çıkan tornavida','Neo 2’nin pervane vidası için kutuda gelir.','Vidayı dik tutun, başı oturunca durun.','Aynı boyda T uç.','t3')
t('plastik','Plastik açma aleti','Kapağın tırnaklarını çizmeden açar.','Aralığa sokup yana doğru gezdirin. Kaldırmak yerine çevirin.','Eski bir kredi kartı ya da gitar penası olur.','plastik')
t('cimbiz','Cımbız','Soket, etiket ve küçük vida tutar.','Kabloyu değil soketi tutun. Ucu karta değmesin.','İnce uçlu, plastik ya da kaplamalı olanı daha güvenlidir.','cimbiz')
t('isi','Ilık hava','Yapıştırıcıyı ve bandı yumuşatır.','On santim uzaktan, hep hareket ettirerek tutun. Elinizi yakıyorsa plastiği de eğer.','Saç kurutma makinesi yeter. Sıcak hava istasyonunuz varsa en düşük ayarda kullanın.','isi')
t('havya','Havya ve lehim teli','Motor kablolarını karttan ayırır ve bağlar.','İnce uç kullanın. Isı ayarı varsa 320 ile 350 derece arasından başlayın. Bir noktada üç saniyeden uzun durmayın.','Ayarsız kalın havya kartı yakar.','havya')
t('flux','Lehim pastası','Lehimin yapışmasını sağlar, eski lehimi canlandırır.','Toplu iğne başı kadar sürün. İş bitince alkolle silin.','“Flux” ya da “dekapan” diye satılır. Asitli olanını almayın.','kutu')
t('orgu','Bakır örgü','Fazla lehimi emer.','Lehimin üstüne koyun, havyayla bastırın, ikisini birlikte kaldırın.','Lehim pompası da olur.','orgu')
t('firca','Yumuşak fırça','Pasta artığını ve tozu temizler.','Alkole batırıp hafifçe gezdirin.','Yeni bir yumuşak diş fırçası.','firca')
t('ipa','İzopropil alkol, yüzde 90 ve üstü','Kartı ve soketleri temizler, su bırakmadan uçar.','Fırçayla sürün, kendi kendine kurusun. Havalandırın, ateşten uzak tutun.','Kolonya ve yüzde 70’lik alkol olmaz, su içerir.','sise')
t('eldiven','Eldiven ve gözlük','Alkolden ve lehim sıçramasından korur.','Nitril eldiven kullanın. Yün eldiven elektrik toplar.','','el')
t('silikon','Nötr silikon ya da sıcak silikon','Takılan soketleri titreşime karşı sabitler.','Mercimek kadar sürün, soketin yanına. Üstünü kaplamayın.','Sirke kokan inşaat silikonu kullanmayın, kartı paslandırır.','tup')
t('kutu','Bölmeli kutu ya da mıknatıslı mat','Her adımın vidasını ayrı tutar.','Gözleri sırayla doldurun. Uygulamadaki göz numarasıyla aynı olsun.','Buz kalıbı ya da yumurta kutusu. Videodaki usta da buz kalıbı kullanıyor.','goz')
t('tel','İnce tel ve bant','Kabloyu kolun içinden geçirmek için kılavuz olur.','Teli karşıdan geçirin, kabloyu bantlayıp geri çekin.','Kalın misina.','tel')
t('telefon','Telefon ya da kumanda','Uygulamadaki uyarıları okumak ve kalibrasyon için.','Şarjı yarının üstünde olsun.','','telefon',0)
t('internet','İnternet','Etkinleştirme ve güncelleme için.','Güncelleme sırasında bağlantıyı değiştirmeyin.','','telefon',0)
t('sarj','Şarj adaptörü ve Type-C kablo','Bataryayı doldurur.','Orijinalini ya da en az 15 vatlık birini kullanın.','','sarj',0)
t('acik','Açık alan','Deneme uçuşu için.','İnsan, araba ve ağaçtan uzak, düz bir yer seçin.','','alan',0)
t('olcu','Ölçü aleti','Kablonun sağlam mı, iki lehimin değmiş mi olduğunu gösterir.','Süreklilik ayarına alın. İki uca dokununca ses verirse bağlantı vardır.','','olcu')

# Alırken yazılacak arama cümlesi
for i,a in dict(uc='mıknatıslı hassas tornavida seti T3 T5 PH000',t3='T3 torx hassas tornavida',t5='T5 torx hassas tornavida',ph000='PH000 hassas tornavida',uzun='uzun saplı hassas tornavida',plastik='plastik kasa açma aleti, spudger',cimbiz='antistatik ince uçlu cımbız',havya='ısı ayarlı havya, ince uç',flux='asitsiz flux krem, no clean',orgu='lehim sökme örgüsü 1,5 mm',firca='antistatik fırça',ipa='izopropil alkol yüzde 99',eldiven='nitril eldiven ve koruyucu gözlük',silikon='nötr silikon ya da sıcak silikon tabancası',kutu='mıknatıslı vida matı',tel='ince misina',olcu='süreklilik sesi olan multimetre').items():T[i]['ar']=a
for i,b in dict(uc='Dikkat',cimbiz='Seçerken',havya='Dikkat',flux='Seçerken',ipa='Dikkat',silikon='Dikkat').items():T[i]['yb']=b
