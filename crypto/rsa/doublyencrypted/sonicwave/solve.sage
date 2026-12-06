p = 0xec5978da7a46c1326123bddc340f0b51710706df
E = EllipticCurve(GF(p),[0x60615c1fa2b1e46b7cace932800da122a7830729,0xb39616c08a7ef6848f9a9e69e02a8d241e431d1]) 

G = E.gen(0)

#run checks on the curve
n = E.order()
print(factor(p-1)) #check for smooth curve
print(factor(n)) #check for smoothness
print(n==p) #check if no of points on the curve == p
print(E.is_supersingular()) #check for supersingularity
print(G.order() < 2 ** 96)

'''
from checks, curve is not smooth, order is not smooth, no of points != p, and the curve is not supersingular
and G.order() > 2 ** 

so basically no easy way out lmao
'''

#however, it appears that there's a common factor in p-1 and n, which ig we'll refer to as q
#p-1 = 2 * 331 * 1304238619 * 238043417503331113 * 6565122100096804799
#n = 31306060063 * 6565122100096804799^2

q = 6565122100096804799