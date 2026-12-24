#!/bin/bash
# prep.sh <renderer> <data.json> <tag> [slides e.g. "1 3"]  ->  render (3x) + QA (abort on ERROR) + upload dir /tmp/up_<tag>/<tag>_NN.jpg
# Then: sign the printed public_ids, run bin/signed.py, bin/bundle.sh /tmp/up_<tag>
set -e
cd "$(dirname "$0")/../templates/meta-carousel"; R=$1; D=$2; T=$3; S=${4:-}
grep -q "__BRx" render.py && { echo "NAME FILTER OFF (tokens in working copy) - run: bash bin/vault.sh unlock"; exit 1; }
O=/tmp/out_$T; U=/tmp/up_$T; rm -rf $O $U; mkdir -p $U
python3 -c "import spellchecker, cv2" 2>/dev/null || pip install -q --break-system-packages pyspellchecker opencv-python-headless >/dev/null 2>&1
# images with baked-in logos/watermarks never go on a slide (incident 28.11.; list in img_blocklist.txt)
B=$(grep -oE '"[^"]*\.(png|jpe?g|webp)"' $D | tr -d '"' | xargs -r -n1 basename | grep -Ef <(grep -v '^#' img_blocklist.txt) || true); [ -z "$B" ] || { echo "BLOCKED IMAGE (baked-in logo): $B - stop"; exit 1; }
# Never-list sources (vendor shops / leak sites) must not appear in the data file (13.12.2026: 2 vendor citations in one week)
BS=$(grep -oiEf <(grep -v "^#" source_blocklist.txt) $D | sort -u | tr "\n" " " || true); [ -z "$BS" ] || { echo "BLOCKED SOURCE (Never list): $BS- stop"; exit 1; }
python3 topic_check.py $D || { echo "TOPIC OVERLAP - stop"; exit 1; }
# uniform weapon images: no grey gunsmith photos next to cut-outs, no tiny guns from a canvas of another tile aspect (repeated 05.12.)
# rules of 09.12.2026 (anatomy builds, CTA v2 + standing operator, wallpaper, caption lint) - hard gate
python3 rules_check.py $R $D || { echo "RULES ERROR - stop"; exit 1; }
python3 uniform_check.py $D || { echo "NOT UNIFORM - stop"; exit 1; }
python3 dupcheck.py $D | sed 's/^/dup: /' || echo "dup: WARNING - cover hero image was already used in an earlier post (pick another unless intended)"
python3 $R.py $D $O >/dev/null 2>&1
python3 qa.py $O > $O.qa 2>/dev/null && rc=0 || rc=$?; grep -E "^QA|ERROR|contrast|unknown words" $O.qa; [ $rc = 0 ] || { echo "QA ERROR - stop"; exit 1; }
# OCR read-back (Tesseract, 11.12.2026): every build code and every text line must be readable on the rendered slides
python3 ocr_check.py $D $O > $O.ocr && rc=0 || rc=$?; cat $O.ocr; [ $rc = 0 ] || { echo "OCR ERROR - stop"; exit 1; }
# faces/heads cut by an image crop + blurry upscales (weekly review 20.12.2026: 3 posts in one week - Makarov tile, movement cover, DMZ keep gear)
python3 crop_check.py $O > $O.crop 2>/dev/null && rc=0 || rc=$?; grep -E "^(ERROR|WARN|NOTE|CROP)" $O.crop; [ $rc = 0 ] || { echo "CROP ERROR - stop"; exit 1; }
i=0; for f in $(ls $O/*.jpg | sort); do i=$((i+1)); if [ -z "$S" ] || [[ " $S " == *" $i "* ]]; then cp $f $U/${T}_$(basename $f | cut -c1-2).jpg; fi; done
echo "to sign:"; ls $U | sed "s#^#__BRx08__/tmp/#; s#\.jpg##"
