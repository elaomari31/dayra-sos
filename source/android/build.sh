#!/bin/bash
# Build and sign the APK with the Android SDK tools only. usage: ANDROID_HOME=... ./build.sh
# d8 in build-tools 34 crashes on classes from recent JDKs, so this uses com.android.tools:r8:8.7.18 from maven.google.com, saved as $ANDROID_HOME/r8.jar
set -euo pipefail; cd "$(dirname "$0")"
T=$ANDROID_HOME/build-tools/36.0.0 A=$ANDROID_HOME/platforms/android-36/android.jar M=app/src/main B=build
rm -rf $B; mkdir -p $B/{gen,cls,dex}
$T/aapt2 compile --dir $M/res -o $B/res.zip
sed 's/<manifest /<manifest package="app.dayra.sos" /' $M/AndroidManifest.xml > $B/AndroidManifest.xml
J=$M/java OUT=DayraSOS.apk
if [ -n "${TEST_RELAY:-}" ]; then # test build: debuggable, talks to a local stand-in for the relay
  cp -r $J $B/java; J=$B/java; OUT=$B/test.apk; sed -i "s#https://ntfy.sh#$TEST_RELAY#" $J/app/dayra/sos/AlertService.java
  sed -i 's/<application /<application android:debuggable="true" android:usesCleartextTraffic="true" /' $B/AndroidManifest.xml; fi
$T/aapt2 link -I $A --manifest $B/AndroidManifest.xml -A $M/assets --java $B/gen --min-sdk-version 26 --target-sdk-version 36 --version-code 4 --version-name 0.2 -o $B/base.apk $B/res.zip
javac -nowarn -source 11 -target 11 -classpath $A -d $B/cls $(find $J $B/gen -name '*.java')
java -cp ${R8_JAR:-$ANDROID_HOME/r8.jar} com.android.tools.r8.D8 --release --min-api 26 --lib $A --output $B/dex $(find $B/cls -name '*.class')
(cd $B/dex && zip -q ../base.apk classes.dex); $T/zipalign -f 4 $B/base.apk $B/aligned.apk
[ -f trial.keystore ] || keytool -genkeypair -keystore trial.keystore -storepass policeapp -alias trial -keyalg RSA -keysize 2048 -validity 9000 -dname "CN=Dayra SOS trial"
$T/apksigner sign --min-sdk-version 23 --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true --ks trial.keystore --ks-pass pass:policeapp --out $OUT $B/aligned.apk
