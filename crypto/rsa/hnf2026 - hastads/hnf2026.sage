from Crypto.PublicKey import RSA

c1 = 0x22e1dbaa50876e65abe887e50f5bf14d009719109c61b02f861880749a423c68dcfd798851f42ba4dd8179bbec064033cac2aadd654dcbbb0755fd488de0f0a7c8a0a03e7c5e900e51b2d59251a516e4fc90953dea4734f16cf7d4f070dd88e427751f46e29fd6594a7e62aa850a257e7fb524bf82d26a785bbe8bfc4c89fce2
c2 = 0x442a8286476b2fac0cba6ab61b5fc1570970eb46bf533776c2a3a797a1f280c9a37fb34ec65407de26b66e7962c1f4d9bd0be06eef0ebfff5df4d15a4e0f59634bfd8223b25473bbb05c6491c4297ac5c1a5c9c3074aa8533d95c402612e47355e2aacbeddcd2476f85c0b19f2e6a18f3768bda39d4cd0e43dd10d2212e2c8fb
c3 = 0x649b1da74969ea362d0745f8baef40651f194b80b0e6fc9e133807cbb51e58717cfb18a22daddcb939714d636bdf944ab1dd59583c43769d246405b382c814063603f7706130e62c07befa45e3fef30cbdebf4207af5c66caa3a968f4fec1acd32b1220c36d1d005ce5868407a1299bc81833bf1ff7203d699864f3556c090c7

p1 = open('pub1.pem', 'r')
p2 = open('pub2.pem', 'r')
p3 = open('pub3.pem', 'r')

pub1 = RSA.importKey(p1.read())
e1 = pub1.e
n1 = pub1.n

pub2 = RSA.importKey(p2.read())
e2 = pub2.e
n2 = pub2.n

pub3 = RSA.importKey(p3.read())
e3 = pub3.e
n3 = pub3.n

aaa = crt([c1,c2,c3], [n1,n2,n3])
print(aaa)

from gmpy2 import iroot
from Crypto.Util.number import long_to_bytes

print(long_to_bytes(iroot(aaa, 3)[0]))