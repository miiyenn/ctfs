from Crypto.Cipher import AES
from Crypto.Util.number import inverse
from Crypto.Util.Padding import pad, unpad
from collections import namedtuple
import random
import hashlib

#chall is pollig hellman, for S = n * B, buuuuut we don't know what S or n is
#we also know public = n * G 

#our pub key
Point = namedtuple("Point", "x y")
Point(x=280810182131414898730378982766101210916, y=291506490768054478159835604632710368904)


#aes stuff
{'iv': '07e2628b590095a5e332d397b8a59aa7', 'encrypted_flag': '8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af'}

#generator
g_x = 179210853392303317793440285562762725654
g_y = 105268671499942631758568591033409611165
G = Point(g_x, g_y)

# Bob's public key
b_x = 272640099140026426377756188075937988094
b_y = 51062462309521034358726608268084433317
B = Point(b_x, b_y)

#elliptic curve params
p = 310717010502520989590157367261876774703
a = 2
b = 3

E = EllipticCurve(GF(p), [a, b])
print(E)
G = E(g_x, g_y)
B = E(b_x, b_y) 
Pub = E(280810182131414898730378982766101210916,291506490768054478159835604632710368904)

#we also know public = n * G 
#implementation

#first get factors of G.order() -> no of elements in G like phi ooooooh
factors = str(factor(G.order())).replace(' *', '').split(' ')
print(factors)
print(3 ** 7)
factors[1] = 2187

#then implement pohlig algorithm stuff to get CRT to get n: https://gist.github.com/jproney/7e6cb7a40a8bf342e978a900a32e4dfc
moduli = []
remainders = []
for i in factors:
    print(i)
    t = int(G.order()) // int(i)
    remainder = discrete_log(t*Pub, t*G, operation='+')
    remainders += [remainder]
    moduli += [int(i)]
print(remainders)
print(moduli)

n = crt(remainders, moduli)
print('n:', n)


#n = 99387664239849983682601840870344908
