import requests as r
from pwn import xor

#key used as IV, can be recovered through forging ciphertexts :D
#step 1: send a 16 byte block -> this results in pt ^ key --->(encryption) ---> c1
#step 2: forge a ciphertext to force out c1 ----> (decryption) ---> ^ 0x00 ----> decrypted(c1)
#to achieve step 2, we need the previous block to be 0x00 * 16, which we can forge in
#finally, xor the decrypted(null) block with the original plaintext to get the key :D

pt = '61' * 16
ct = r.get(f'https://aes.cryptohack.org/lazy_cbc/encrypt/{pt}').json()
print(ct['ciphertext'])
aa = ct['ciphertext']

aa = (b'\x00' * 16).hex() + aa
print(aa)
recieve = r.get(f'https://aes.cryptohack.org/lazy_cbc/receive/{aa}').json()
print(recieve['error'].split(' ')[2])

D_ct = recieve['error'].split(' ')[2][32:]
key = xor(bytes.fromhex(D_ct) , bytes.fromhex(pt))
flag = r.get(f'https://aes.cryptohack.org/lazy_cbc/get_flag/{key.hex()}').json()
print(bytes.fromhex(flag['plaintext']))

