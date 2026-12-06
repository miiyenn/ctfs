#step up counter didn't have param True so it's probably + self.step right
#D(nonce) ^ pt --> ct
#in this case nonce is reused as False is treated like 0, so self.newIV = hex(int(self.value, 16) - self.stup) is still self.newIV
#in this case it's a png, so use magic bytes for the png



import requests as r
from pwn import xor

ciphertext = r.get(f'https://aes.cryptohack.org/bean_counter/encrypt/').json()
print(len(ciphertext['encrypted']))

cipher_split = [ciphertext['encrypted'][i :i+32] for i in range(0, len(ciphertext['encrypted']),32)]
print(cipher_split)

png_bytes = bytes.fromhex('89504e470d0a1a0a0000000d49484452')
keystream = xor(png_bytes, bytes.fromhex(cipher_split[0]))

plain = b''
for i in cipher_split:
    plain += xor(keystream[:len(i)], bytes.fromhex(i))
with open('bean.png', 'wb') as f:
    f.write(plain)

print('done')