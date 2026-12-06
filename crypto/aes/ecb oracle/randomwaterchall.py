from Crypto.Cipher import AES
import os
import time

flag = b'NCO26{i_really_really_like_flags_uwu}'

def myAESEncryption(watermark, plaintext):
    AEScipher = AES.new(key, AES.MODE_ECB)
    ciphertext = b""
    while plaintext:
        block = watermark + plaintext[:16 - len(watermark)]
        while len(block) < 16:
            block += b'\x00'
        plaintext = plaintext[16 - len(watermark):]
        cipherblock = AEScipher.encrypt(block)
        ciphertext += cipherblock
    return ciphertext.hex()
key = os.urandom(16)

watermark = str(input("Enter your watermark!\n>> ")).encode()
if len(watermark) >= 16:
    print("Hey, that watermark's too long!")
print("Encrypted Flag:", myAESEncryption(watermark, flag))

#solve
ct = myAESEncryption(watermark, flag)
ct_split= []
while ct:
    ct_split.append(ct[:32])
    ct = ct[32:]

print(ct_split)
plain = b''
count = 0
for i in ct_split:
    alphanum = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*(){}_'
    for _ in alphanum:
        _ = _.encode()
        print(f'cmp: {myAESEncryption(watermark,_)} : {ct_split[count]}')
        
        if myAESEncryption(watermark,_) == ct_split[count]:
            plain += _
            count += 1
            print(plain)
            break

print(plain)