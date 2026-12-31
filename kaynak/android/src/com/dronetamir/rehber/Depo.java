package com.dronetamir.rehber;
import java.io.*;import java.net.*;import java.nio.charset.StandardCharsets;import java.security.*;import java.util.*;import java.util.concurrent.*;import java.util.concurrent.atomic.*;
/** Dosya listesi, telefona inenler ve indirme. Android'e bağlı değildir. */
public class Depo {
  public interface Paket{InputStream ac(String yol) throws IOException;}
  public static class D{final String h,yol;final long boy;final String g;D(String h,long boy,String g,String yol){this.h=h;this.boy=boy;this.g=g;this.yol=yol;}boolean var(String x){return (","+g+",").contains(","+x+",");}}
  final File kok,dos;final Paket paket;final String site;volatile Map<String,D> icinde,liste;volatile Map<String,D> yeni;final Set<String> kurulu=new TreeSet<>();
  public volatile Runnable degisti=()->{};
  public static class Is{public final String g;public volatile long inen,toplam;public volatile boolean dur;public volatile String hata;Is(String g){this.g=g;}}
  final Map<String,Is> isler=new ConcurrentHashMap<>();final Set<String> hatalar=ConcurrentHashMap.newKeySet();
  public Depo(File kok,Paket p,String site) throws IOException{this.kok=kok;paket=p;this.site=site;dos=new File(kok,"d");dos.mkdirs();icinde=oku(p.ac("dosyalar.txt"));liste=icinde;
    File a=new File(kok,"liste.txt");if(a.exists())try{Map<String,D> m=oku(new FileInputStream(a));if(surum(m)>surum(icinde)&&cekirdekTam(m))liste=m;else a.delete();}catch(Exception e){a.delete();}
    File k=new File(kok,"kurulu.txt");if(k.exists())try(BufferedReader r=new BufferedReader(new InputStreamReader(new FileInputStream(k),StandardCharsets.UTF_8))){String s;while((s=r.readLine())!=null)if(!s.isEmpty())kurulu.add(s);}
    supur();}
  static Map<String,D> oku(InputStream in) throws IOException{Map<String,D> m=new LinkedHashMap<>();try(BufferedReader r=new BufferedReader(new InputStreamReader(in,StandardCharsets.UTF_8))){String s;boolean son=false;while((s=r.readLine())!=null){if(s.equals("#son")){son=true;continue;}String[] a=s.split(" ",4);if(a.length<4)continue;if(a[3].contains("..")||!a[0].matches("[0-9a-f]{20}|surum"))throw new IOException("liste bozuk");m.put(a[3],new D(a[0],Long.parseLong(a[1]),a[2],a[3]));}if(!son)throw new IOException("liste yarım");}return m;}
  static long surum(Map<String,D> m){D d=m.get("#surum");return d==null?0:d.boy;}
  public long surum(){return surum(liste);}
  File yer(D d){return new File(dos,d.h);}
  boolean inmis(D d){File f=yer(d);return f.length()==d.boy&&f.exists();}
  boolean paketli(D d){D p=icinde.get(d.yol);return p!=null&&p.var("c")&&p.h.equals(d.h);}
  boolean hazir(D d){return d.h.equals("surum")||paketli(d)||inmis(d);}
  boolean cekirdekTam(Map<String,D> m){for(D d:m.values())if(d.var("c")&&!hazir(d))return false;return true;}
  public D bul(String yol){return liste.get(yol);}
  public InputStream ac(D d) throws IOException{return inmis(d)?new FileInputStream(yer(d)):paketli(d)?paket.ac(d.yol):null;}
  /** Artık hiçbir listede olmayan dosyaları siler. */
  void supur(){Set<String> k=new HashSet<>();for(D d:liste.values())k.add(d.h);File[] L=dos.listFiles();if(L!=null)for(File f:L)if(!k.contains(f.getName()))f.delete();}
  static String ozet(MessageDigest m){StringBuilder b=new StringBuilder();for(byte x:m.digest())b.append(String.format("%02x",x&255));return b.substring(0,20);}
  static MessageDigest sha(){try{return MessageDigest.getInstance("SHA-256");}catch(NoSuchAlgorithmException e){throw new RuntimeException(e);}}
  static String url(String yol){StringBuilder b=new StringBuilder();for(String p:yol.split("/",-1)){if(b.length()>0)b.append('/');try{b.append(URLEncoder.encode(p,"UTF-8").replace("+","%20"));}catch(UnsupportedEncodingException e){throw new RuntimeException(e);}}return b.toString();}
  HttpURLConnection bag(String yol,String aralik) throws IOException{HttpURLConnection c=(HttpURLConnection)new URL(site+url(yol)).openConnection();c.setConnectTimeout(12000);c.setReadTimeout(25000);c.setRequestProperty("Accept-Encoding","identity");if(aralik!=null)c.setRequestProperty("Range",aralik);return c;}
  final AtomicInteger sayac=new AtomicInteger();
  /** Dosyayı indirir, özetini doğrular, sonra yerine koyar. */
  void indir(D d,Is is) throws IOException{if(hazir(d))return;IOException son=null;
    for(int t=0;t<4;t++){if(is!=null&&is.dur)return;File g=new File(dos,d.h+".p"+sayac.incrementAndGet());long n=0;
      try{HttpURLConnection c=bag(d.yol+"?h="+d.h,null,1);if(c.getResponseCode()!=200)throw new IOException("sunucu "+c.getResponseCode());MessageDigest m=sha();
        try(InputStream in=c.getInputStream();OutputStream o=new FileOutputStream(g)){byte[] b=new byte[65536];int k;while((k=in.read(b))>0){if(is!=null&&is.dur){g.delete();is.inen-=n;return;}o.write(b,0,k);m.update(b,0,k);n+=k;if(is!=null)synchronized(is){is.inen+=k;}}}
        if(n!=d.boy||!ozet(m).equals(d.h))throw new IOException("dosya eksik geldi");if(!g.renameTo(yer(d))&&!inmis(d))throw new IOException("telefona yazılamadı");return;
      }catch(IOException e){son=e;g.delete();if(is!=null)synchronized(is){is.inen-=n;}try{Thread.sleep(700L*(t+1)*(t+1));}catch(InterruptedException x){return;}}}
    throw son;}
  HttpURLConnection bag(String yolSorgu,String aralik,int x) throws IOException{int i=yolSorgu.indexOf('?');HttpURLConnection c=(HttpURLConnection)new URL(site+url(yolSorgu.substring(0,i))+yolSorgu.substring(i)).openConnection();c.setConnectTimeout(12000);c.setReadTimeout(25000);c.setRequestProperty("Accept-Encoding","identity");return c;}
  void hepsi(List<D> L,Is is) throws IOException{ExecutorService e=Executors.newFixedThreadPool(5);final AtomicReference<IOException> h=new AtomicReference<>();for(D d:L)e.execute(()->{if(h.get()!=null||is.dur)return;try{indir(d,is);}catch(IOException x){h.compareAndSet(null,x);}});e.shutdown();try{while(!e.awaitTermination(300,TimeUnit.MILLISECONDS))degisti.run();}catch(InterruptedException x){is.dur=true;}if(h.get()!=null)throw h.get();}
  public long boy(String g){long n=0;for(D d:liste.values())if(d.var(g))n+=d.boy;return n;}
  public long inen(String g){long n=0;for(D d:liste.values())if(d.var(g)&&hazir(d))n+=d.boy;return n;}
  public synchronized boolean basla(String g){if(isler.containsKey(g))return false;Is is=new Is(g);is.toplam=boy(g);if(is.toplam==0)return false;is.inen=inen(g);long bos=kok.getUsableSpace();hatalar.removeIf(x->x.startsWith(g+"|"));
    if(bos>0&&bos<is.toplam-is.inen+30_000_000L){hatalar.add(g+"|Telefonda yer yok. "+((is.toplam-is.inen)/1000000+30)+" MB boş yer gerekir.");degisti.run();return false;}
    isler.put(g,is);new Thread(()->{try{List<D> L=new ArrayList<>();for(D d:liste.values())if(d.var(g)&&!hazir(d))L.add(d);hepsi(L,is);if(!is.dur){synchronized(this){kurulu.add(g);yaz();}}}catch(IOException e){hatalar.add(g+"|"+(e instanceof UnknownHostException||e instanceof ConnectException||e instanceof SocketTimeoutException?"İnternet kesildi. Kaldığı yerden devam edebilirsiniz.":"İndirme durdu: "+e.getMessage()));}finally{isler.remove(g);degisti.run();}},"indir-"+g).start();degisti.run();return true;}
  public void dur(String g){Is i=isler.get(g);if(i!=null)i.dur=true;}
  public boolean mesgul(){return !isler.isEmpty();}
  synchronized void yaz(){try(Writer w=new OutputStreamWriter(new FileOutputStream(new File(kok,"kurulu.txt")),StandardCharsets.UTF_8)){for(String s:kurulu)w.write(s+"\n");}catch(IOException e){}}
  public synchronized void sil(String g){if(isler.containsKey(g))return;kurulu.remove(g);yaz();for(D d:liste.values())if(d.var(g)&&!d.var("c")){boolean k=false;for(String s:kurulu)if(d.var(s))k=true;for(String s:isler.keySet())if(d.var(s))k=true;if(!k)yer(d).delete();}degisti.run();}
  /** Site güncellendiyse yalnız değişen dosyaları indirir; hepsi inince bir sonraki açılışta geçerli olur. */
  public String guncelle(boolean bol) throws IOException{HttpURLConnection c=bag("dosyalar.txt?t="+System.currentTimeMillis(),null,1);if(c.getResponseCode()!=200)throw new IOException("sunucu "+c.getResponseCode());ByteArrayOutputStream o=new ByteArrayOutputStream();try(InputStream in=c.getInputStream()){byte[] b=new byte[65536];int k;while((k=in.read(b))>0)o.write(b,0,k);}
    Map<String,D> m=oku(new ByteArrayInputStream(o.toByteArray()));if(surum(m)<=surum(liste))return "guncel";List<D> L=new ArrayList<>();long n=0;Set<String> ku;synchronized(this){ku=new HashSet<>(kurulu);}
    for(D d:m.values()){boolean al=d.var("c");for(String g:ku)if(d.var(g))al=true;if(al&&!hazir(d)){L.add(d);n+=d.boy;}}if(!bol&&n>12_000_000L)return "bekliyor "+n;
    Is is=new Is("*");is.toplam=n;hepsi(L,is);File t=new File(kok,"liste.yeni");try(OutputStream w=new FileOutputStream(t)){w.write(o.toByteArray());}if(!t.renameTo(new File(kok,"liste.txt")))throw new IOException("telefona yazılamadı");yeni=m;return "hazir";}
  static String js(String s){StringBuilder b=new StringBuilder("\"");for(char c:s.toCharArray()){if(c=='"'||c=='\\')b.append('\\').append(c);else if(c<32)b.append(' ');else b.append(c);}return b.append('"').toString();}
  public String durum(){Set<String> G=new LinkedHashSet<>();for(D d:liste.values())for(String g:d.g.split(","))if(!g.equals("c")&&!g.equals("-"))G.add(g);StringBuilder b=new StringBuilder("{\"surum\":"+surum()+",\"yeni\":"+(yeni!=null)+",\"bos\":"+kok.getUsableSpace()+",\"g\":{");boolean ilk=true;for(String g:G){Is i=isler.get(g);String h=null;for(String x:hatalar)if(x.startsWith(g+"|"))h=x.substring(g.length()+1);long t=boy(g),v=i!=null?i.inen:inen(g);if(!ilk)b.append(',');ilk=false;b.append(js(g)).append(":{\"boy\":"+t+",\"inen\":"+Math.max(0,Math.min(t,v))+",\"is\":"+(i!=null)+",\"tam\":"+(i==null&&v>=t)+(h!=null?",\"hata\":"+js(h):"")+"}");}return b.append("}}").toString();}
}
