from Crypto.Util.number import *

flag = 'IYCEP{FAKE_FLAG}'
assert all((ch.isalnum() or ch == '_') for ch in flag[6:-1])

P = getPrime(140)
hint = bytes_to_long(flag.encode()) % P

# print(f"{len(flag) = }")
# print(f"{hint = }")
# print(f"{P = }")

l = 23
hint = 439591936421914993838879725514043093760033
P = 1236384866629332708282627189761817425988751

from Crypto.Util.number import bytes_to_long
from fpylll import IntegerMatrix, LLL
from fpylll.fplll.gso import MatGSO
from fpylll.fplll.enumeration import Enumeration

# p_x = 1 << 24 * 8
# M_X = 2 << 8

p = bytes_to_long(b'IYCEP{') << 24 * 8
s = bytes_to_long(b'}') 
'''
since we know that all the unknown characters are strictly alphanumeric or _, 
our search space is decreased by a lot 

ascii ranges from 48 - 122, can centre around middle (check again why later)

let us treat each unknown bit as x1, x2, x3 ... x23

therefore, 
x1 * 256 ** 24 + x2 * 256 ** 23 + ... = hint - p - s mod p
each x is restricted to at max +/- 32 from the centre, which is slightly more than 6 bits

thus when we check for the total unknown size (also check what this means), we take 23 * 6.something which is q close to 140

thus instead of using .LLL() we can also use something known as BKZ(.BKZ()) since the total unknown space compared to P are q close


matrix is still constructed in a similar way
'''

B = 37
W = P

base = 85
naive_flag = b'IYCEP{' + bytes([base] * 23)+b'}'
print(naive_flag)


a = ['1'] + ['0' for i in range(22)]
a = [int(i) for i in a]
m = Matrix([
    a
])

for r in range(22):
    a = ['0' for i in range(r+1)] + ['1'] + ['0' for i in range(21-r)]
    a = [int(i) for i in a]
    print(a)
    m = m.stack(vector(a))

print(m.nrows())
print(m.ncols())


m = m.stack(vector([0 for i in range(23)]))
print(m.nrows())
a = ['0' for i in range(23)] + [str(B)]
m = m.augment(vector([int(i) for i in a]))

a = [256 ** (i+1) * W for i in range(23)]
a.append(-((hint - bytes_to_long(naive_flag)) % P)*W)
m = m.augment(vector(a))

a = [0 for i in range(24)]
a.append(P * W)
print(a)
m = m.stack(vector(a))
print()
print(m.nrows())
print(m.ncols())


print(m)
M = m.LLL()#needed cuz it defaults to a small block
# M = a.BKZ(block_size=30)
# print(a)

# possible = []
# #check
# for i in a:
#     if i[24] == 0:
#         if i[23] == 37 or i[23] == -37:
#             possible.append(i)
# print()
# print(possible)


# count = 1
# for i in possible:   
#     sign = 1 if i[23] == 37 else -1
#     temp = 0
#     count = 1
#     for val in list(i)[:23]:
#         temp += (95 + sign * val) * 256**count
#         flag = p + s +temp
#         count += 1
#     if flag % P == hint:
#         print(flag)
#     print(long_to_bytes(flag)) 
        
#see that doesn't work because fuck you so you gotta enumerate your lattice
#copied code from solve i can't be assed anymore

sols = []

A = IntegerMatrix.from_matrix(M.change_ring(ZZ))
LLL.reduction(A)
MG = MatGSO(A)
MG.update_gso()
sol_cnt = 10 ** 6 #more sols
bound = 37
enum = Enumeration(MG, sol_cnt)
answers = enum.enumerate(0, l+2, 125**2, 0, pruning=None) #smaller bound
for _, coeffs in answers:
    v = IntegerMatrix.from_iterable(1, A.nrows, map(int, coeffs))
    sv = v * A
    if abs(sv[0, -2]) == B: # sv[0,-2] == 0 is already guaranteed by the bound
        print(sv)
        sign = 1 if sv[0,2] == B else -1
        out = [sign * sv[0, i] for i in range(l)]

        flag = bytes([x + base for x in reversed(out)])
        if bytes_to_long(b'IYCEP{' + flag + b'}') % P != hint:
            continue
        if all(chr(x).isalnum() or chr(x) == '_' for x in flag):
            flag = b'IYCEP{'+flag+b'}'
            print(flag.decode())
            break