#!/bin/sh
# ประกอบโฟลเดอร์โปรแกรม: sh local/build.sh <ปลายทาง> [ไฟล์เสียง]
set -e; cd "$(dirname "$0")/.."; D="$1"; mkdir -p "$D/studio" "$D/jobs" "$D/voice"
cp local/make.py local/requirements.txt local/*.bat local/*.url "$D/"; cp studio/boot.bat "$D/studio/"; cp -r studio/fonts "$D/studio/"; for f in render rider wide thai sfx tuppa_style clone_cpu hub cover people cine repaint motion film fish fish2 watch real yt fb away draw; do cp studio/$f.py "$D/studio/"; done
cp studio/projects/*.json "$D/jobs/"; [ -z "$2" ] || cp "$2" "$D/voice/"
