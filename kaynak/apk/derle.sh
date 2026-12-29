set -e
cd /home/claude/apk;B=$(ls -d sdk/android-14 sdk/android-34 2>/dev/null | while read d;do [ -f $d/aapt2 ]&&echo $d;done|head -1);P=$(find sdk -name android.jar|head -1);unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
rm -rf out;mkdir -p out/c out/d out/t;$B/aapt2 compile --dir res -o out/r.zip;$B/aapt2 link -o out/a.apk -I $P --manifest AndroidManifest.xml --min-sdk-version 26 --target-sdk-version 34 --version-code 1 --version-name 1.0 --java out/g out/r.zip
javac -encoding UTF-8 -nowarn --release 11 -cp $P -d out/c $(find src out/g -name '*.java');javac -encoding UTF-8 -cp out/c -d out/t test/Sina.java;java -Dstdout.encoding=UTF-8 -cp out/c:out/t Sina
java -cp lib/r8.jar com.android.tools.r8.D8 --release --min-api 26 --lib $P --output out/d $(find out/c -name '*.class');(cd out/d&&zip -qj ../a.apk classes.dex);$B/zipalign -f 4 out/a.apk out/b.apk
[ -f anahtar.jks ]||keytool -genkeypair -keystore anahtar.jks -storepass dronetamir -keypass dronetamir -alias k -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Drone Kalibrasyon" 2>/dev/null
$B/apksigner sign --ks anahtar.jks --ks-pass pass:dronetamir --out Drone-Kalibrasyon.apk out/b.apk;$B/apksigner verify -v Drone-Kalibrasyon.apk|head -4;$B/aapt2 dump badging Drone-Kalibrasyon.apk|grep -E "package|sdk|permission|label="|head;ls -la Drone-Kalibrasyon.apk
