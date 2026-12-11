#!/bin/sh
# অনুশীলনীভিত্তিক শীট প্রকাশ: পাতার ছবি + জলছাপ-মাস্ক + এনক্রিপ্ট করা Word। ব্যবহার: sh src/lecture/h11_publish.sh lecture-h11-1A lecture-h11-1B ...
set -e
cd "$(dirname "$0")/../.."
for n in "$@"; do
  d=www/pdf/lec/$n; rm -rf "$d"; mkdir -p "$d"
  pdftoppm -r 130 -jpeg -jpegopt quality=78 "src/lecture/pdf/$n.pdf" "$d/p"
  for x in "$d"/p-*.jpg; do i=$(basename "$x" .jpg | sed 's/^p-0*//'); mv "$x" "$d/p$(printf %02d "$i").jpg"; done
  echo "$n: $(ls "$d" | wc -l) পাতা, $(du -k "src/lecture/pdf/$n.pdf" | cut -f1) KB"
done
python3 src/lecture/make_wm_masks.py "$@" 2>&1 | grep -v "agent-proxy\|fonts.goo\|If you\|Allowed\|Use the"
python3 src/lecture/docx_pub.py "$@"
