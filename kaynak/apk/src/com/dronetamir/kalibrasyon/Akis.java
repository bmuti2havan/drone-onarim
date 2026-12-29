package com.dronetamir.kalibrasyon;
import java.util.*;
import java.util.regex.*;
/** Kalibrasyon akışı. Android'e bağlı değildir, sahte ekranla sınanır. Yalnız listedeki yazılara basar. */
public final class Akis {
  public interface Dugum { String yazi(); String tarif(); boolean gorunur(); boolean tik(); boolean kayar(); boolean kaydir(); List<Dugum> cocuklar(); }
  public interface Ekran { Dugum kok(); void goster(String baslik,String metin,boolean sesli); void bitti(boolean iyi); }
  static final class Adim { final String elle; final String[] e; final boolean istege,kay; Adim(String elle,boolean istege,boolean kay,String... e){this.elle=elle;this.istege=istege;this.kay=kay;this.e=e;} }
  public static final int IMU=0,PUSULA=1,GIMBAL=2;
  public static final String[] AD={"IMU","Pusula","Gimbal"};
  static final Adim GUV=new Adim("Uçuş ekranında sağ üstteki üç noktaya dokunun. Gerisini ben yaparım.",false,false,"Güvenlik","Emniyet","Safety");
  static final Adim SEN=new Adim("",true,false,"Sensörler","Sensör Durumu","Sensors","Sensor Status","Sensors Status");
  static final Adim BAS=new Adim("",true,false,"Başlat","Kalibrasyonu Başlat","Start","Start Calibration");
  static Adim kal(String n){return new Adim(n+" için “Kalibre et” düğmesine siz dokunun.",false,true,"Kalibre Et","Kalibrasyon","Kalibrasyonu Başlat","Calibrate","Calibration","Start Calibration","Başlat","Start");}
  static final Adim[][] AKIS={
    {GUV,SEN,new Adim("Listede “IMU Kalibrasyonu” satırını bulup dokunun.",false,true,"IMU Kalibrasyonu","IMU Kalibrasyon","IMU Calibration","IMU"),kal("IMU"),BAS},
    {GUV,SEN,new Adim("Listede “Pusula Kalibrasyonu” satırını bulup dokunun.",false,true,"Pusula Kalibrasyonu","Pusula Kalibrasyon","Compass Calibration","Pusula","Compass"),kal("Pusula"),BAS},
    {new Adim(GUV.elle,false,false,"Kontrol","Kumanda","Control"),new Adim("Listede “Gimbal Kalibrasyonu” satırını bulup dokunun.",false,true,"Gimbal Kalibrasyonu","Gimbal Kalibrasyon","Gimbal Calibration","Calibrate Gimbal"),new Adim("“Otomatik” düğmesine siz dokunun.",false,false,"Otomatik","Otomatik Kalibrasyon","Auto","Auto Calibration")}};
  static final String[] NASIL={
    "Drone’u düz ve sert bir yere koyun. DJI ekranı başka bir duruş gösterirse drone’u aynı öyle koyun ve kımıldatmayın.",
    "Drone’u elinize alın. Önce yatay tutup kendi çevrenizde bir tur dönün. Ekran isteyince burnunu aşağı çevirip bir tur daha dönün.",
    "Drone düz dursun, kameraya dokunmayın. Kamera kendi kendine oynayacak."};
  static final Pattern IYI=Pattern.compile("başarili|başariyla|tamamlandi|successful|completed|calibration complete"),
    KOTU=Pattern.compile("başarisiz|kalibrasyon hatasi|failed|calibration error"), HAVA=Pattern.compile("\\bh[: ]*(\\d+(?:[.,]\\d+)?) ?m\\b");
  final Ekran ek; final int tur; int i=0, kay=0; long bas=-1, hatir=0, dur=0; boolean izle=false,son=false; Set<String> once=new HashSet<>();
  public Akis(Ekran ek,int tur){this.ek=ek;this.tur=tur;}
  public static String duz(String s){return s==null?"":s.trim().replace('İ','i').replace('I','ı').toLowerCase(Locale.ROOT).replace("i̇","i").replace('ı','i').replaceAll("\\s+"," ");}
  static void yazilar(Dugum d,Collection<String> o,int k){if(d==null||k>60||!d.gorunur())return;String a=duz(d.yazi()),b=duz(d.tarif());if(!a.isEmpty())o.add(a);if(!b.isEmpty())o.add(b);for(Dugum c:d.cocuklar())yazilar(c,o,k+1);}
  static Dugum bul(Dugum k,String[] e){for(String s:e){Dugum r=ara(k,duz(s),0);if(r!=null)return r;}return null;}
  static Dugum ara(Dugum d,String s,int k){if(d==null||k>60||!d.gorunur())return null;if(duz(d.yazi()).equals(s)||duz(d.tarif()).equals(s))return d;for(Dugum c:d.cocuklar()){Dugum r=ara(c,s,k+1);if(r!=null)return r;}return null;}
  static Dugum kayan(Dugum d,int k){if(d==null||k>60||!d.gorunur())return null;for(Dugum c:d.cocuklar()){Dugum r=kayan(c,k+1);if(r!=null)return r;}return d.kayar()?d:null;}
  public boolean bittiMi(){return son;}
  void bitir(boolean iyi,String b,String m){son=true;ek.goster(b,m,true);ek.bitti(iyi);}
  void ilerle(long t){i++;kay=0;bas=t;hatir=0;dur=t+1300;}
  public void vur(long t){ // 500 ms'de bir çağrılır
    if(son||t<dur)return; if(bas<0)bas=t;
    Dugum k=ek.kok(); if(k==null){if(t-hatir>20000){hatir=t;ek.goster("DJI ekranını açın","Uçuş ekranına girin, bekliyorum.",true);}return;}
    List<String> y=new ArrayList<>();yazilar(k,y,0);
    if(!izle){StringBuilder b=new StringBuilder();for(String s:y)b.append(s).append(' ');Matcher m=HAVA.matcher(b);while(m.find())if(Double.parseDouble(m.group(1).replace(',','.'))>=1){bitir(false,"Durdum, drone havada görünüyor","Önce indirin, motorları kapatın ve yeniden başlatın.");return;}}
    if(izle){for(String s:y){if(once.contains(s))continue;if(KOTU.matcher(s).find()){bitir(false,AD[tur]+" olmadı","Metalden uzaklaşın, drone’u yeniden başlatıp bir daha deneyin. Yine olmazsa parça bozuk olabilir.");return;}if(IYI.matcher(s).find()){bitir(true,AD[tur]+" tamam","DJI ekranı kalibrasyonun bittiğini yazdı.");return;}}
      if(t-bas>360000)bitir(false,"Sonucu okuyamadım","DJI ekranında ne yazdığına siz bakın.");return;}
    Adim[] A=AKIS[tur];Adim a=A[i];Dugum d=bul(k,a.e);
    if(d==null&&a!=A[A.length-1]&&!a.istege){Adim n=A[i+1];if(n.istege&&i+2<A.length)n=A[i+2];if(i<A.length-2&&!n.istege&&bul(k,n.e)!=null){while(A[i]!=n)i++;ilerle(t);dur=t;return;}}
    if(d!=null){ek.goster(AD[tur]+" kalibrasyonu","“"+(d.yazi()==null||d.yazi().isEmpty()?d.tarif():d.yazi())+"” düğmesine basıyorum.",false);boolean son1=i>=A.length-1;boolean kalib=son1||A[i+1]==BAS;if(kalib){once=new HashSet<>(y);}
      if(d.tik()){if(son1)izlemeyeGec(t);else ilerle(t);return;}}
    if(a.istege){if(t-bas>2500){if(i>=A.length-1)izlemeyeGec(t);else ilerle(t);}return;}
    if(a.kay&&kay<10&&t-bas>900){Dugum s=kayan(k,0);kay++;if(s!=null&&s.kaydir()){dur=t+700;return;}kay=10;}
    if((i==0||kay>=10||t-bas>5000)&&(hatir==0||t-hatir>25000)){hatir=t;ek.goster(i==0?"Menüyü açın":"Burada size ihtiyacım var",a.elle,true);if(kay>=10)kay=0;}
  }
  void izlemeyeGec(long t){izle=true;bas=t;dur=t+800;ek.goster(AD[tur]+" kalibrasyonu sürüyor",NASIL[tur],true);}
}
