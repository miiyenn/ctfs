# ZX-TAPE CRYPT v1.2  (c) 1984  -- "unbreakable", fits on one screen
import sys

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

if __name__ == "__main__":
    seed = int(sys.argv[1], 16)          # the seed was written on a sticky note. it is gone.
    flag = open("flag.txt", "rb").read().strip()
    open("flag.enc", "wb").write(crypt(flag, seed))
 