import com.dronetamir.kalibrasyon.*;import java.util.*;
public class Sina{
 static class N implements Akis.Dugum{String y;List<Akis.Dugum> c=new ArrayList<>();boolean g=true,k;Runnable t,s;N(String y,N... c){this.y=y;this.c.addAll(Arrays.asList(c));}N tik(Runnable r){t=r;return this;}public String yazi(){return y;}public String tarif(){return "";}public boolean gorunur(){return g;}public boolean tik(){bas.add(y);if(t!=null)t.run();return true;}public boolean kayar(){return k;}public boolean kaydir(){if(s==null)return false;s.run();return true;}public List<Akis.Dugum> cocuklar(){return c;}}
 static List<String> bas=new ArrayList<>(),soz=new ArrayList<>();static N kok;static Boolean son;static long T;
 static void kos(int tur,int n,Map<Integer,Runnable> o){bas.clear();soz.clear();son=null;Akis a=new Akis(new Akis.Ekran(){public Akis.Dugum kok(){return kok;}public void goster(String b,String m,boolean s){soz.add(b+": "+m);}public void bitti(boolean i){son=i;}},tur);for(int i=0;i<n&&!a.bittiMi();i++){T+=500;if(o.containsKey(i))o.get(i).run();a.vur(T);}}
 static void bak(boolean x,String s){System.out.println((x?"tamam  ":"HATA   ")+s+"  "+bas+" son="+son);if(!x){System.out.println(soz);System.exit(1);}}
 static N ucus(){return new N("",new N("Uçuşa hazır"),new N("H 0.0 m"),new N("RTH"),new N("Kalkış"));}
 public static void main(String[] z){
  for(String[] d:new String[][]{{"Güvenlik","IMU Kalibrasyonu","Kalibre Et","Başlat","Kalibrasyon başarılı"},{"Safety","IMU Calibration","Calibrate","Start","Calibration successful"}}){
   kok=ucus();N[] m=new N[1];N liste=new N("");liste.k=true;N imu=new N(d[1]).tik(()->kok=new N("",new N(d[2]).tik(()->kok=new N("",new N(d[3]).tik(()->kok=new N("",new N("%10")))))));imu.g=false;liste.c.add(new N("Azami Yükseklik"));liste.c.add(new N("Sıfırla"));liste.c.add(imu);liste.s=()->imu.g=true;m[0]=new N("",new N("Kontrol"),new N(d[0]).tik(()->kok=new N("",new N(d[0]),liste)));
   kos(0,300,Map.of(20,(Runnable)()->kok=m[0],100,(Runnable)()->kok=new N("",new N(d[4]))));bak(Boolean.TRUE.equals(son)&&bas.equals(List.of(d[0],d[1],d[2],d[3])),"IMU "+d[0]);}
  kok=new N("",new N("Kontrol").tik(()->kok=new N("",new N("Gimbal Kalibrasyonu").tik(()->kok=new N("",new N("Otomatik").tik(()->kok=new N("",new N("%50"))),new N("Manuel"))))));kos(2,200,Map.of(60,(Runnable)()->kok=new N("",new N("Calibration failed"))));bak(Boolean.FALSE.equals(son)&&bas.size()==3,"Gimbal, sonuç başarısız");
  kok=new N("",new N("Safety").tik(()->kok=new N("",new N("Compass").tik(()->kok=new N("",new N("Start Calibration").tik(()->kok=new N("",new N("Rotate horizontally"))))))));kos(1,200,Map.of(90,(Runnable)()->kok=new N("",new N("Compass calibrated successfully"),new N("Calibration completed"))));bak(Boolean.TRUE.equals(son)&&bas.size()==3,"Pusula, ara adımlar yok");
  kok=new N("",new N("H 24.5 m"),new N("Güvenlik"));kos(0,20,Map.of());bak(Boolean.FALSE.equals(son)&&bas.isEmpty(),"Havadayken durur");
  kok=ucus();kos(0,60,Map.of());bak(son==null&&bas.isEmpty()&&soz.toString().contains("üç nokta"),"Menü kapalıyken hiçbir şeye basmaz, kullanıcıya söyler");
  N r=new N("",new N("Güvenlik").tik(()->kok=new N("",new N("Fabrika ayarları"),new N("Kalkış"))));kok=r;kos(0,60,Map.of());bak(bas.equals(List.of("Güvenlik"))&&soz.toString().contains("size ihtiyacım"),"Bulamazsa başka yere basmaz");
 }}
