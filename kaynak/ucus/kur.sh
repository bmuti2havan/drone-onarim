set -e; cd /home/claude/sim; H=${1:-/home/claude/drone-onarim/ucus}; Z=/home/claude/hel; Y=/home/claude/degirmen/yayin; rm -rf $H; mkdir -p $H/degirmen $H/basis $H/draco; cp node_modules/three/examples/jsm/libs/draco/gltf/* $H/draco/
cp $Y/*.glb $Y/*.bin $Y/*.webp $Y/*.ktx2 $H/degirmen/; cp node_modules/three/examples/jsm/libs/basis/basis_transcoder.{js,wasm} $H/basis/
mkdir -p $H/helsinki; cp $Z/cik/*.b3dm $Z/yakin.json $Z/genis.json $H/helsinki/; V2=$(cat $Z/yakin.json $Z/genis.json | md5sum | cut -c1-8)
N=$(ls $Y/k*.ktx2 | wc -l); V=$(cat $Y/* | md5sum | cut -c1-8); sed "s/__SAYFA__/$N/;s/__SURUM__/$V/" src/main.js > src/_ana.js; cp src/sehir.js /tmp/sehir.yedek; sed -i "s/__SURUM2__/$V2/" src/sehir.js
npx esbuild src/_ana.js --bundle --format=esm --minify --target=es2022 --legal-comments=none --outfile=$H/ucus.js --log-level=warning; cp /tmp/sehir.yedek src/sehir.js
cp src/index.html src/ucus.css $H/; cp cikti/s-*.mp3 cikti/ses.json $H/ 2>/dev/null || true
S=$(cat $H/ucus.js $H/ucus.css | md5sum | cut -c1-8); sed -i "s/ucus\.js\"/ucus.js?s=$S\"/;s/ucus\.css\"/ucus.css?s=$S\"/" $H/index.html; du -sh $H
