#!/bin/bash
# Build and sign CodeDefaut.apk with the Android SDK tools only. usage: ANDROID_HOME=... ./build.sh
# Needs build-tools 36.0.0, platforms/android-36 and com.android.tools:r8:8.7.18 saved as $ANDROID_HOME/r8.jar
set -euo pipefail; cd "$(dirname "$0")"
T=$ANDROID_HOME/build-tools/36.0.0 P=$ANDROID_HOME/platforms/android-36/android.jar B=build
rm -rf $B; mkdir -p $B/{gen,cls,dex}; cp -r ../app $B/assets
python3 -c "import json;json.dump(json.load(open('../faults.json')),open('$B/assets/faults.json','w'),ensure_ascii=False,separators=(',',':'))"
$T/aapt2 compile --dir res -o $B/res.zip
$T/aapt2 link -I $P --manifest AndroidManifest.xml -A $B/assets --java $B/gen --min-sdk-version 24 --target-sdk-version 36 --version-code 2 --version-name 0.2 -o $B/base.apk $B/res.zip
javac -nowarn -source 11 -target 11 -classpath $P -d $B/cls $(find src $B/gen -name '*.java')
java -cp $ANDROID_HOME/r8.jar com.android.tools.r8.D8 --release --min-api 24 --lib $P --output $B/dex $(find $B/cls -name '*.class')
(cd $B/dex && zip -q ../base.apk classes.dex); $T/zipalign -f 4 $B/base.apk $B/aligned.apk
# The trial key stays out of git. Without the same key, a new version cannot install over the old one.
[ -f trial.keystore ] || keytool -genkeypair -keystore trial.keystore -storepass codedefaut -alias trial -keyalg RSA -keysize 2048 -validity 9000 -dname "CN=Code Defaut trial"
$T/apksigner sign --min-sdk-version 23 --v1-signing-enabled true --ks trial.keystore --ks-pass pass:codedefaut --out ../CodeDefaut.apk $B/aligned.apk; rm -f ../CodeDefaut.apk.idsig
