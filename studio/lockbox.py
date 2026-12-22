"""ล็อก/ปลดล็อกไฟล์ด้วยกุญแจเดียว (AES-256-GCM) รูปแบบเดียวกับในเว็บ: b'SH1' + iv 12 ไบต์ + ข้อมูล"""
import base64,os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
def key():
    k=os.environ.get('STUDIO_KEY','').strip();k=base64.urlsafe_b64decode(k+'='*(-len(k)%4))
    if len(k)!=32: raise ValueError('bad key')
    return k
def lock(b): iv=os.urandom(12);return b'SH1'+iv+AESGCM(key()).encrypt(iv,b,None)
def unlock(b):
    if b[:3]!=b'SH1': raise ValueError('bad file')
    return AESGCM(key()).decrypt(b[3:15],b[15:],None)
