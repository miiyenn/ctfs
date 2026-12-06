#define curve
p = 1331169830894825846283645180581
a = -35
b = 98
E = EllipticCurve(GF(p), [a,b])
G = E.gens()[0]

#check for pohlig
from Crypto.Util.number import isPrime
#P1 = n_a * G
#P2 = N_b * G

#check for smarts
print(E.order() == p)

a_pub = E(1110072782478160369250829345256, 800079550745409318906383650948)
b_pub = E(1290982289093010194550717223760, 762857612860564354370535420319)

iv = bytes.fromhex('eac58c26203c04f68d63dc2c58d79aca')
flag = bytes.fromhex('bb9ecbd3662d0671fd222ccb07e27b5500f304e3621a6f8e9c815bc8e4e6ee6ebc718ce9ca115cb4e41acb90dbcabb0d')

# n_a  = G.discrete_log(a_pub)
# assert n_a * G == a_pub
n_a = 29618469991922269
S = b_pub * n_a
print('s:', S.xy()[0])



