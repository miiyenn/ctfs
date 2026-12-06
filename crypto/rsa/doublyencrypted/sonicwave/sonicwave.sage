from secrets import randbits
import signal
import os

# FLAG = os.environ.get('FLAG','sctf{test_flag}')
with open('flag.txt', 'r') as f:
    FLAG = f.read()

p = 0xec5978da7a46c1326123bddc340f0b51710706df
E = EllipticCurve(GF(p),[0x60615c1fa2b1e46b7cace932800da122a7830729,0xb39616c08a7ef6848f9a9e69e02a8d241e431d1]) 

#p = 0xec5978da7a46c1326123bddc340f0b51710706df
#a = 0x60615c1fa2b1e46b7cace932800da122a7830729
#b = 0xb39616c08a7ef6848f9a9e69e02a8d241e431d1

G = E.gen(0)

'''
considering ecdlp, check for vuln in params
- check for smooth curve -> check if p/p.order() is relatively small to be solvable within 90 secomds -> p.bitlength()
- check for smoothness -> if factors of order of curve are small primes, can implement ECCPH algo to recover secret k
- check if the number of points on the curve is equal to the modulus p
- check for supersingular curves 
'''

for i in range(5):
    signal.alarm(90) #exits after 90 seconds
    k = randbits(96)
    P = k*G
    print(P.xy())
    if input('>> ') != str(k):
        exit()
print(FLAG)
