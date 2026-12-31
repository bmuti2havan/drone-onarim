package com.dronetamir.rehber;
import android.app.*;import android.content.*;import android.content.pm.ActivityInfo;import android.net.*;import android.os.*;import android.provider.MediaStore;import android.util.Base64;import android.view.*;import android.webkit.*;import android.widget.*;import java.io.*;
public class AnaEkran extends Activity {
  static final String SITE="https://bmuti2havan.github.io/drone-onarim/";
  static Depo depo;static Sunucu sunucu;WebView w;FrameLayout kok;ValueCallback<Uri[]> sec;volatile boolean ucus,acik;
  @Override protected void onCreate(Bundle b){super.onCreate(b);kok=new FrameLayout(this);kok.setBackgroundColor(0xFFA9DAD4);setContentView(kok);
    try{if(depo==null){AssetFac a=new AssetFac(getApplicationContext());depo=new Depo(getFilesDir(),a,SITE);}if(sunucu==null)sunucu=new Sunucu(depo,Sunucu.KAPI);}catch(IOException e){TextView t=new TextView(this);t.setPadding(60,120,60,60);t.setTextSize(18);t.setText("Uygulama dosyaları okunamadı. Uygulamayı silip yeniden kurun.\n\n"+e.getMessage());kok.addView(t);return;}
    kur(b);final boolean bol=bolInternet();new Thread(()->{try{Thread.sleep(6000);depo.guncelle(bol);}catch(Exception e){}},"guncelle").start();}
  static class AssetFac implements Depo.Paket{final Context c;AssetFac(Context c){this.c=c;}public InputStream ac(String y) throws IOException{return c.getAssets().open("s/"+y);}}
  boolean bolInternet(){try{ConnectivityManager m=(ConnectivityManager)getSystemService(CONNECTIVITY_SERVICE);return m.getActiveNetwork()!=null&&!m.isActiveNetworkMetered();}catch(Exception e){return false;}}
  void kur(Bundle b){w=new WebView(this);w.setBackgroundColor(0xFFA9DAD4);WebSettings s=w.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setMediaPlaybackRequiresUserGesture(false);s.setAllowFileAccess(false);s.setAllowContentAccess(true);s.setUseWideViewPort(true);s.setLoadWithOverviewMode(true);s.setTextZoom(100);s.setSupportZoom(true);s.setBuiltInZoomControls(true);s.setDisplayZoomControls(false);
    w.setOverScrollMode(View.OVER_SCROLL_NEVER);w.addJavascriptInterface(new Kopru(),"Cihaz");
    w.setWebViewClient(new WebViewClient(){
      @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){Uri u=r.getUrl();String a=u.toString();if(a.startsWith(sunucu.adres())){if(!a.contains(".apk"))return false;u=Uri.parse(SITE+a.substring(sunucu.adres().length()));}disari(u);return true;}
      @Override public boolean onRenderProcessGone(WebView v,RenderProcessGoneDetail d){kok.removeAllViews();v.destroy();w=null;ucus=false;ekran();setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);Toast.makeText(AnaEkran.this,"Telefonun belleği yetmedi, uygulama yeniden açıldı.",Toast.LENGTH_LONG).show();kur(null);return true;}
      @Override public void onPageStarted(WebView v,String u,android.graphics.Bitmap f){ucus=false;acik=false;ekran();setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);}});
    w.setWebChromeClient(new WebChromeClient(){
      @Override public boolean onShowFileChooser(WebView v,ValueCallback<Uri[]> c,FileChooserParams p){if(sec!=null)sec.onReceiveValue(null);sec=c;try{Intent i=new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*");startActivityForResult(i,7);}catch(ActivityNotFoundException e){sec=null;return false;}return true;}});
    kok.addView(w,new FrameLayout.LayoutParams(-1,-1));if(b==null||w.restoreState(b)==null)w.loadUrl(sunucu.adres());}
  void disari(Uri u){try{startActivity(new Intent(Intent.ACTION_VIEW,u).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));}catch(ActivityNotFoundException e){Toast.makeText(this,"Bu bağlantıyı açacak uygulama yok",Toast.LENGTH_LONG).show();}}
  /** Uçuşta bütün ekran, öbür sayfalarda normal çubuklar. */
  void ekran(){Window p=getWindow();if(Build.VERSION.SDK_INT>=28){WindowManager.LayoutParams a=p.getAttributes();a.layoutInDisplayCutoutMode=ucus?WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES:WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_DEFAULT;p.setAttributes(a);}
    p.getDecorView().setSystemUiVisibility(ucus?View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_LAYOUT_STABLE:View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
    if(acik||ucus||(depo!=null&&depo.mesgul()))p.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);else p.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);}
  @Override public void onWindowFocusChanged(boolean f){super.onWindowFocusChanged(f);if(f)ekran();}
  @Override protected void onActivityResult(int k,int s,Intent i){super.onActivityResult(k,s,i);if(k==7&&sec!=null){sec.onReceiveValue(s==RESULT_OK&&i!=null&&i.getData()!=null?new Uri[]{i.getData()}:null);sec=null;}}
  @Override public void onBackPressed(){if(w==null){super.onBackPressed();return;}w.evaluateJavascript("(window.geriTus&&geriTus())?1:0",r->{if("1".equals(r)||w==null)return;if(w.canGoBack())w.goBack();else moveTaskToBack(true);});}
  @Override protected void onSaveInstanceState(Bundle b){super.onSaveInstanceState(b);if(w!=null)w.saveState(b);}
  @Override protected void onPause(){super.onPause();if(w!=null)w.onPause();}
  @Override protected void onResume(){super.onResume();if(w!=null)w.onResume();}
  @Override protected void onDestroy(){if(w!=null){kok.removeAllViews();w.destroy();w=null;}super.onDestroy();}
  public class Kopru{
    @JavascriptInterface public String durum(){return depo.durum();}
    @JavascriptInterface public void indir(String g){depo.basla(g);runOnUiThread(AnaEkran.this::ekran);}
    @JavascriptInterface public void durdur(String g){depo.dur(g);}
    @JavascriptInterface public void sil(String g){depo.sil(g);}
    @JavascriptInterface public boolean olculu(){return !bolInternet();}
    @JavascriptInterface public void yenidenBasla(){runOnUiThread(()->{try{if(depo.mesgul())return;Depo d=new Depo(getFilesDir(),new AssetFac(getApplicationContext()),SITE);sunucu.kapat();Sunucu s=new Sunucu(d,Sunucu.KAPI);depo=d;sunucu=s;w.clearCache(true);w.loadUrl(s.adres());}catch(IOException e){}});}
    @JavascriptInterface public void tam(boolean a){runOnUiThread(()->{ucus=a;ekran();});}
    @JavascriptInterface public void yan(boolean a){runOnUiThread(()->setRequestedOrientation(a?ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE:ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED));}
    @JavascriptInterface public void uyanik(boolean a){runOnUiThread(()->{acik=a;ekran();});}
    @JavascriptInterface public void kaydet(String ad,String tur,String b64){final String m;String s;try{byte[] v=Base64.decode(b64,Base64.DEFAULT);boolean r=tur.startsWith("image/");if(Build.VERSION.SDK_INT>=29){ContentValues c=new ContentValues();c.put(MediaStore.MediaColumns.DISPLAY_NAME,ad);c.put(MediaStore.MediaColumns.MIME_TYPE,tur);c.put(MediaStore.MediaColumns.RELATIVE_PATH,r?"Pictures/Drone Rehberi":"Download/Drone Rehberi");Uri u=getContentResolver().insert(r?MediaStore.Images.Media.EXTERNAL_CONTENT_URI:MediaStore.Downloads.EXTERNAL_CONTENT_URI,c);try(OutputStream o=getContentResolver().openOutputStream(u)){o.write(v);}s=r?"Fotoğraf galeriye kaydedildi":"Dosya İndirilenler klasörüne kaydedildi";}
        else{File f=new File(getExternalFilesDir(null),ad);try(OutputStream o=new FileOutputStream(f)){o.write(v);}s="Kaydedildi: "+f.getPath();}}catch(Exception e){s="Kaydedilemedi";}m=s;runOnUiThread(()->Toast.makeText(AnaEkran.this,m,Toast.LENGTH_LONG).show());}
  }
}
