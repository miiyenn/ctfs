import sys
from pwn import xor

TAPS = 0xE10000          # feedback mask for x^24 + x^23 + x^22 + x^17 + 1
MASK = 0xFFFFFF

def keystream(seed):
    s = seed & MASK
    while True:
        out = s & 1
        s >>= 1
        if out:
            s ^= TAPS
        yield out

def crypt(data, seed):
    ks = keystream(seed)
    return bytes(b ^ sum(next(ks) << (7 - i) for i in range(8)) for b in data)

ct = open('flag.enc', 'rb').read()
ks = (a ^ b for a,b in zip(ct, b'HNF{')) #gets the keystream for the first 4 bits cuz like- that part is known b'HNF{'

#first 16 bits (from right to left) of the seed are unaffected dur to the nature of the feedback mask -> 
#when out == 1, the entire stream gets XORed with TAPS, so the 16th, 21nd, 22rd and 23th bits get targetted 


bits = [b >> (7 - i) & 1 for b in ks for i in range(8)]
#current sum of low 16 bits from seed
low_bits = sum(bits[i] << i for i in range(17))

print(low_bits + (1 << 17))

#to deduce the 17th-23rd bits, gotta brute the 128 possible numbers
for i in range(128):
    pt = crypt(ct, low_bits + (i << 17))
    # print(pt)
    if b'{' in pt:
        print(pt)