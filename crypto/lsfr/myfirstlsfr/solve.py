from hashlib import sha256
from random import getrandbits


Ciphertext = '34b2d6602577030d84a268f8d11db4e12e23d4c9f9a207d5126c64b169c8fc7113cfe5064f7c02739ff343a09f'
Hint = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1]
state = [int(i) for i in format(10, '048b')]
taps = [2, 7, 11, 19, 26, 31, 47]

print(state)

#i assume the primitive(haha) here is to recover the secret key using the hints provided

#reverse the secret

for i in range(48):
    x = Hint[-1]
    print(x)
    for i in taps:
        x ^= Hint[i-1]
    Hint = [x] + Hint[:-1]

print(Hint)
secret = ''.join(str(i) for i in Hint)
secret = int(secret, 2)

class LFSR:
    def __init__(self, seed): # 48-bit integer
        self.taps = [2, 7, 11, 19, 26, 31, 47] #creates the taps at these bit locations
        self.state = [int(i) for i in format(seed, "048b")] #splits the seed into its bits 

    def next(self):
        x = self.state[0] #x becomes the msb in state
        for i in self.taps: #x gets xored with the bits in position 2, 7, 11, 19, 26, 31, 47 in self.state
            x ^= self.state[i]
        res = self.state[0] #res becomes the msb in self.state and gets returned
        self.state = self.state[1:] + [x] #the x that was xored with all the bits in self.state gets yeeted to the back
        return res

    def __str__(self):
        return str(self.state)
ct = bytes.fromhex(Ciphertext)
print(len(ct))

def encrypt(msg, secret):
    hsh = sha256(str(secret).encode()).digest() #encodes the 48 bits of secret
    ct = []
    for i in range(len(msg)): #for i in len msg -> which i am assuming now is longer than 48 bits due to the mod
        ct.append(msg[i] ^ hsh[i % len(hsh)]) #for each btye in the flag, it gets xored with hsh[i] which i assume i > 48
    return bytes(ct)

print(encrypt(ct, secret))