#!/bin/sh
# লেকচার শীট: PDF → পাতার ছবি (www/pdf/lec/<নাম>/p01.jpg …)। অ্যাপে শুধু দেখা যায়, ডাউনলোডের ব্যবস্থা নেই।
# মূল PDF রাখুন src/lecture/pdf/ এ — এটি .gitignore এ, তাই পাবলিক রিপোজিটরি বা ওয়েবসাইটে যায় না। নতুন শীট যোগ করলে এটি চালিয়ে app-source.html এর LECTURES এ যোগ করুন।
set -e
cd "$(dirname "$0")/../.."
for f in src/lecture/pdf/*.pdf; do
  n=$(basename "$f" .pdf); d=www/pdf/lec/$n; rm -rf "$d"; mkdir -p "$d"
  pdftoppm -r 130 -jpeg -jpegopt quality=78 "$f" "$d/p"
  for x in "$d"/p-*.jpg; do i=$(basename "$x" .jpg | sed 's/^p-0*//'); mv "$x" "$d/p$(printf %02d "$i").jpg"; done
  echo "$n: $(ls "$d" | wc -l) পাতা"
done
python3 "$(dirname "$0")/make_wm_masks.py"   # প্রো শীটের জলছাপ-মাস্ক (wm.png) আবার তৈরি
