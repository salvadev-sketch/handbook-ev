#!/bin/sh
# Build one task's check PDF:  sh module6/build.sh 8   ->  module6/out/task8_check.pdf
# Needs: pip install -r requirements.txt pymupdf, and the DejaVu fonts.
set -e
N=${1:?usage: build.sh TASK_NUMBER}
HERE=$(cd "$(dirname "$0")" && pwd)
B=$(mktemp -d)
mkdir -p "$B/module6" "$B/eq" "$B/img" "$HERE/out"
cp "$HERE"/../pipeline/*.py "$B/"
cp "$HERE"/*.py "$HERE"/*.md "$B/module6/"
python3 "$HERE/extract_images.py" "$B/img"
(cd "$B" && python3 "module6/task$N.py")
cp "$B/task${N}_check.pdf" "$HERE/out/"
rm -rf "$B"
