from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

'''
KEY = ?
FLAG = ?


@chal.route('/ecb_oracle/encrypt/<plaintext>/')
def encrypt(plaintext):
    plaintext = bytes.fromhex(plaintext)

    padded = pad(plaintext + FLAG.encode(), 16)
    cipher = AES.new(KEY, AES.MODE_ECB)
    try:
        encrypted = cipher.encrypt(padded)
    except ValueError as e:
        return {"error": str(e)}

    return {"ciphertext": encrypted.hex()}
'''

valid = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'

print('a' * 18)
print(hex(int.from_bytes(b'crypto{')))

print('a' * 32 )
print(hex(int.from_bytes(b'c')))

print(bytes.fromhex('63727970746f7b70336e3675316e355f6834'))

#flag: crypto{p3nc
#63727970746f7b70336e63
print('ca4645c8c90467da71c012b4a649fb1e4cc6da38c3328ab3f95598cff24b4ecaf38ab6d75cd0531684215f9593224958'[32:])
print('a'*32)
print(len('aaaaaaaaaaaaaaaaaaaaaaaaaaaa63727970746f7b70336e3675316e355f6834'))