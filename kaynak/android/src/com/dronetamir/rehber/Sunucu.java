package com.dronetamir.rehber;
import java.io.*;import java.net.*;import java.nio.charset.StandardCharsets;import java.util.*;import java.util.concurrent.*;
/** Yalnız telefonun kendisine açık küçük dosya sunucusu: önce telefondaki, yoksa sitedeki dosya. */
public class Sunucu {
  final Depo depo;final ServerSocket ss;final ExecutorService ex=Executors.newCachedThreadPool(r->{Thread t=new Thread(r,"sunucu");t.setDaemon(true);return t;});
  public static final int KAPI=47823;
  public Sunucu(Depo d,int kapi) throws IOException{depo=d;ServerSocket s=null;InetAddress ev=InetAddress.getByName("127.0.0.1");for(int i=0;i<5&&s==null;i++){try{s=new ServerSocket();s.setReuseAddress(true);s.bind(new InetSocketAddress(ev,kapi+i),128);}catch(IOException e){try{s.close();}catch(Exception x){}s=null;}}if(s==null)s=new ServerSocket(0,128,ev);ss=s;Thread t=new Thread(()->{while(!ss.isClosed())try{Socket k=ss.accept();ex.execute(()->hizmet(k));}catch(IOException e){}},"kapi");t.setDaemon(true);t.start();}
  public String adres(){return "http://127.0.0.1:"+ss.getLocalPort()+"/";}
  public void kapat(){try{ss.close();}catch(IOException e){}ex.shutdownNow();}
  static final Map<String,String> TUR=new HashMap<>();static{String[] a={"html","text/html; charset=utf-8","js","text/javascript; charset=utf-8","css","text/css; charset=utf-8","json","application/json","webp","image/webp","jpg","image/jpeg","png","image/png","mp4","video/mp4","mp3","audio/mpeg","woff2","font/woff2","wasm","application/wasm","txt","text/plain; charset=utf-8"};for(int i=0;i<a.length;i+=2)TUR.put(a[i],a[i+1]);}
  static String tur(String y){String t=TUR.get(y.substring(y.lastIndexOf('.')+1).toLowerCase(Locale.ROOT));return t==null?"application/octet-stream":t;}
  static String satir(InputStream in) throws IOException{StringBuilder b=new StringBuilder();int c;while((c=in.read())>=0&&c!='\n'){if(c!='\r')b.append((char)c);if(b.length()>16000)throw new IOException("uzun");}return c<0&&b.length()==0?null:b.toString();}
  void hizmet(Socket k){try{k.setSoTimeout(20000);k.setTcpNoDelay(true);InputStream in=new BufferedInputStream(k.getInputStream());OutputStream o=new BufferedOutputStream(k.getOutputStream(),65536);
      while(true){String s=satir(in);if(s==null)return;if(s.isEmpty())continue;String[] a=s.split(" ");String ev="",ar=null;boolean kapa=false;String h;while((h=satir(in))!=null&&!h.isEmpty()){int i=h.indexOf(':');if(i<0)continue;String n=h.substring(0,i).toLowerCase(Locale.ROOT),v=h.substring(i+1).trim();if(n.equals("host"))ev=v;else if(n.equals("range"))ar=v;else if(n.equals("connection"))kapa=v.equalsIgnoreCase("close");}
        if(a.length<2||!(a[0].equals("GET")||a[0].equals("HEAD"))){hata(o,405);o.flush();return;}if(!ev.startsWith("127.0.0.1")){hata(o,403);o.flush();return;}
        String y=a[1];int q=y.indexOf('?');if(q>=0)y=y.substring(0,q);y=URLDecoder.decode(y.replace("+","%2B"),"UTF-8");while(y.startsWith("/"))y=y.substring(1);if(y.contains("..")){hata(o,400);o.flush();return;}if(y.isEmpty()||y.endsWith("/"))y+="index.html";
        boolean acik=ver(y,ar,a[0].equals("HEAD"),o);o.flush();if(!acik||kapa)return;}
    }catch(Exception e){}finally{try{k.close();}catch(IOException e){}}}
  static void hata(OutputStream o,int n) throws IOException{byte[] b=("Hata "+n).getBytes(StandardCharsets.UTF_8);o.write(("HTTP/1.1 "+n+" X\r\nContent-Type: text/plain; charset=utf-8\r\nCache-Control: no-store\r\nContent-Length: "+b.length+"\r\n\r\n").getBytes(StandardCharsets.US_ASCII));o.write(b);}
  /** bağlantı açık kalabilirse true */
  boolean ver(String y,String ar,boolean bas,OutputStream o) throws IOException{Depo.D d=depo.bul(y);if(d==null){hata(o,404);return true;}InputStream in=depo.ac(d);long boy=d.boy,b0=0,b1=boy-1;boolean par=false;
    if(ar!=null&&ar.startsWith("bytes=")&&ar.indexOf(',')<0){String[] r=ar.substring(6).split("-",-1);try{if(r[0].isEmpty()){b0=Math.max(0,boy-Long.parseLong(r[1]));}else{b0=Long.parseLong(r[0]);if(r.length>1&&!r[1].isEmpty())b1=Math.min(b1,Long.parseLong(r[1]));}par=true;}catch(NumberFormatException e){b0=0;b1=boy-1;}}
    if(par&&(b0>b1||b0>=boy)){if(in!=null)in.close();o.write(("HTTP/1.1 416 X\r\nContent-Range: bytes */"+boy+"\r\nContent-Length: 0\r\n\r\n").getBytes(StandardCharsets.US_ASCII));return true;}
    HttpURLConnection c=null;if(in==null&&!bas){try{c=depo.bag(y+"?h="+d.h,null,1);if(par)c.setRequestProperty("Range","bytes="+b0+"-"+b1);int kod=c.getResponseCode();if(kod!=200&&kod!=206){hata(o,502);return true;}in=c.getInputStream();if(par&&kod==200)atla(in,b0);}catch(IOException e){hata(o,504);return true;}}
    else if(in!=null&&par)atla(in,b0);
    long n=b1-b0+1;o.write(("HTTP/1.1 "+(par?"206 Partial Content":"200 OK")+"\r\nContent-Type: "+tur(y)+"\r\nAccept-Ranges: bytes\r\nCache-Control: no-cache\r\nX-Content-Type-Options: nosniff\r\n"+(par?"Content-Range: bytes "+b0+"-"+b1+"/"+boy+"\r\n":"")+"Content-Length: "+n+"\r\n\r\n").getBytes(StandardCharsets.US_ASCII));if(bas){if(in!=null)in.close();return true;}
    // siteden gelen küçük dosyayı bir sonraki sefere sakla
    boolean sakla=c!=null&&!par&&boy<60_000_000L;File g=sakla?new File(depo.dos,d.h+".s"+depo.sayac.incrementAndGet()):null;OutputStream f=null;java.security.MessageDigest m=Depo.sha();if(sakla)try{f=new FileOutputStream(g);}catch(IOException e){f=null;}
    long kal=n;byte[] t=new byte[65536];try{while(kal>0){int k=in.read(t,0,(int)Math.min(t.length,kal));if(k<0)break;if(f!=null){try{f.write(t,0,k);m.update(t,0,k);}catch(IOException e){f=null;}}o.write(t,0,k);kal-=k;}}finally{try{in.close();}catch(IOException e){}if(f!=null)f.close();if(g!=null&&(f==null||kal!=0||!Depo.ozet(m).equals(d.h)||!g.renameTo(depo.yer(d))))g.delete();}
    return kal==0;}
  static void atla(InputStream in,long n) throws IOException{while(n>0){long k=in.skip(n);if(k<=0){if(in.read()<0)throw new EOFException();k=1;}n-=k;}}
}
