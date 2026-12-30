set -e; cd /home/claude/sim; H=${1:-/home/claude/drone-onarim/ucus}; mkdir -p $H
npx esbuild src/main.js --bundle --format=esm --minify --target=es2022 --legal-comments=none --outfile=$H/ucus.js --log-level=warning
cp src/index.html src/ucus.css $H/; cp cikti/* $H/; du -sh $H
npx esbuild src/veri.js --bundle --format=esm --minify --outfile=$H/veri.js --log-level=warning; cp src/veri.html $H/
cp sehir.json $H/
S=$(cat $H/ucus.js $H/ucus.css $H/veri.js | md5sum | cut -c1-8); sed -i "s/ucus\.js\"/ucus.js?s=$S\"/;s/ucus\.css\"/ucus.css?s=$S\"/;s/veri\.js\"/veri.js?s=$S\"/" $H/index.html $H/veri.html
