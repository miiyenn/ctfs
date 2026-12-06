'''
basically,
if p is a prime, then for any integer a, the number a ** p - a is a multiple of p
ergo, (a ** p - a) mod p == 0
'''

#with reference to theorem, 3**17 mod 17 = 3 (because (3 ** 17 - 3) mod 17 == 0)
#check

# a = pow(3,17,17)
# print(f'{a = }') # yup correct!

#5 ** 17 mod 17 == 5

'''
common generalisation: a ** phi ≡ 1 mod n, where phi = n - 1 and n is a prime number
(euler's theorem)

so if 7 ** 16 mod 17, phi = 16 = 17 - 1 and n is the prime number 17
therefore in this case 7 ** 16 mod 17 = 1
'''

'''
#multiplicative inverse

for all elements g in the field, there exists a unique integer d such that g * d ≡ 1 mod p
ergo, g * d mod p == 1

### how to manipulate fermat's little theorem to suit this ###
a ** (M-1) ≡ 1 mod M
a ** (M-2) ≡ A ** -1 mod M ------> a ** (M-2) is the modular inverse

since a ** phi_M ≡ 1 mod M,
then a ** phi_M - 1 ≡ a ** -1 mod M
therefore a ** (M-2) ≡ a ** phi_M - 1 ≡ a ** M-2

alternatively, extended eucledian algo can be used
aM ≡ 1 mod N
therefore aX + YM = 1
X mod M is the modular inverse (use xgcd(a,M) in sagemath)
'''

#method
# b = pow(3,13-2)
# print(f'{b % 13}')

###### QUADRATIC RESIDUES #####
'''
taking integer a ** 2, if there exists a value a such that a ** 2 ≡ a mod p, then a is a square root of a ** 2
e.g. if a = 11, 121 = 5 mod 

or for simple terms
basically a value of x exists such that x ** 2 mod p gives a quadratic residue
 
x is a quadratic residue when it is possible to take the square root of x modulo an integer p


a way to test for quadratic residue is a^((p−1)/2) ≡ 1 mod p, basically if a ** (p-1)/2 mod p ≡ 1, it's a quadratic residue
'''

import math
inits = [14,6,11]
p =29
for i in range(len(inits)):
    test = pow(inits[i], (p-1)//2, p)
    print(f'{inits[i]} tested, result = {test}')

print(pow(6,2,p))
print(6 % p)
