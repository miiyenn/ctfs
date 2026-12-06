from Crypto.Util.number import isPrime, long_to_bytes

p = 4368590184733545720227961182704359358435747188309319510520316493183539079703
print(isPrime(p))


#pub = G * d -> d being the FLAG
gx = 8742397231329873984594235438374590234800923467289367269837473862487362482
gy = 225987949353410341392975247044711665782695329311463646299187580326445253608
pubx=2582928974243465355371953056699793745022552378548418288211138499777818633265
puby=2421683573446497972507172385881793260176370025964652384676141384239699096612


#compute a
lhs = puby ** 2 - pubx ** 3 - gy ** 2 + gx ** 3
# print(lhs)

div = pow(pubx - gx, -1, p)
# print(div)

a = lhs * div
# print(a)

b = gy ** 2 - gx ** 3 - a * gx
# print(b)

print((4 * (a ** 3) + 27 * (b **2)) % p)
#curve is singular

x = GF(p)['x'].gen()
f = x ** 3 + a * x + b
roots = f.roots()

if roots[0][1] == 2:
    double_root = roots[0][0]
    single_root = roots[1][0]
else:
    double_root = roots[1][0]
    single_root = roots[0][0]

print("double root:", double_root)
print("single root:", single_root)

# map G and Q to the new "shifted" curve -> translate x
gx = (gx - double_root)
pubx = (pubx - double_root)

t = double_root - single_root
t_sqrt = t.square_root()

def transform(x, y, t_sqrt):
    return (y + t_sqrt * x) / (y - t_sqrt * x)

g = transform(gx, gy, t_sqrt)
pub = transform(pubx, puby, t_sqrt)

print('g:' ,g)
print('pub:', pub)

factors_p = factor(p-1)
print('factors of p:', factors_p)

d = discrete_log(pub, g)
print('flag:', long_to_bytes(d))