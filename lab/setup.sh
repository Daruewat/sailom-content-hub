#!/bin/bash
# เตรียมเครื่อง Claude ใหม่ให้ทำการ์ตูนร้านป้าแจ๋วได้ (โคลน repo ไว้ที่ /home/claude/sailom-content-hub ก่อน)
R=/home/claude/sailom-content-hub; mkdir -p /tmp/g3 /tmp/py /mnt/user-data/outputs/pcs/pack /mnt/user-data/outputs/pcs/g3
cp $R/lab/*.py $R/lab/*.json /tmp/g3/
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q bpy==5.3.1 || pip install --break-system-packages -q bpy
python3 -c "import cv2" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless
python3 -c "import resvg_py" 2>/dev/null || pip install --break-system-packages -q resvg_py
python3 -c "import pythainlp,scipy,PIL" 2>/dev/null || pip install --break-system-packages -q pythainlp scipy pillow
cd /tmp/g3 && python3 -c "import bpy,cv2,scipy;print('พร้อม bpy',bpy.app.version_string)"; which ffmpeg || echo "ไม่มี ffmpeg"
