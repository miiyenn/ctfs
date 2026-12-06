from Crypto.Util.number import getPrime, isPrime, bytes_to_long, long_to_bytes

'''
findings:
- int() everything lest you want the horrible e+somenumber popping up
- for square root use math.isqrt, import math first
'''

n = 294312631336817645497301082322154554240169094802464958727391665069791072117766147688663795779102482415529910414666073067471219835152624493177079306762140706831
a = 35317
b = 66854
c = 207223624788194872360942285358435084695571853530695552156870002418526375800472563533912325138458477569873878816555043575388996977720183144666404444478261365640
e = 65537
# check = True
# p = getPrime(256)

# while check:
#     if (n)/(p) == (a*p + b):
#         print(f'the value of p is {p}')
#         check = False
#     else:
#         p = getPrime(256)
#         print(p)


#n = ap**2 + bp

#therefore ap**2 + bp - n = 0
 
import cmath
import math

A = a
B = b
C = n * -1
print(f'{C = }')

disc = int(B**2 - (4*A*C))
print(f'{disc = }')

sqrt_disc = int(math.isqrt(disc))
print(f'{sqrt_disc = }')

p = int(((B*-1) + sqrt_disc)//(2*A))
print(f'{p = }')

q = int(A*p + B)
print(f'{q = }')

N = int(p*q)
print(f'{N = }')
print(f'{n = }')

phi_n = (p-1)*(q-1)
d = (pow(e,-1,phi_n))
message = pow(c,d,n)

flag = long_to_bytes(message)
print(flag)