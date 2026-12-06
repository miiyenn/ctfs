import random
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

S = 57514367079882430785803122958
iv = bytes.fromhex('eac58c26203c04f68d63dc2c58d79aca')
flag = bytes.fromhex('bb9ecbd3662d0671fd222ccb07e27b5500f304e3621a6f8e9c815bc8e4e6ee6ebc718ce9ca115cb4e41acb90dbcabb0d')


sha1 = hashlib.sha1()
sha1.update(str(S).encode('ascii'))
key = sha1.digest()[:16]
cipher = AES.new(key, AES.MODE_CBC, iv)
pt = unpad(cipher.decrypt(flag), AES.block_size)
print(pt)