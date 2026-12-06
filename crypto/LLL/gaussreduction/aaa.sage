from Crypto.Util.number import long_to_bytes
pub = (7638232120454925879231554234011842347641017888219021175304217358715878636183252433454896490677496516149889316745664606749499241420160898019203925115292257, 2163268902194560093843693572170199707501787797497998463462129592239973581462651622978282637513865274199374452805292639586264791317439029535926401109074800)
enc = 5605696495253720664142881956908624307570671858477482119657436163663663844731169035682344974286379049123733356009125671924280312532755241162267269123486523

q = pub[0]
h = pub[1]

#the main thing about this challenge is deriving the private keys f,g to use the decrypt funciton
#for practice sake can just use regular lll
#we want the vector to return (f,g), thus we need to find an equation where f and g are present

#as we an see from h = (inverse(f, q)*g) % q
#h = pow(f,-1,q) * g mod q or h = f**-1 * g mod q
#therefore we can also deduce that h * f = g mod q

#after this we want to remove the mod since we have no need for weighing so
#h*f - kq = g
#then we construct vector equations to return (f,g)
#specifically (1,h) + (-k)(0,q) = (f,g)


M = Matrix([
    [1, h],
    [0, -q]
])

def decrypt(q, h, f, g, e):
    a = (f*e) % q
    m = (a*pow(f, -1,g)) % g
    return m

a = M.LLL()
for i in a:
    print(decrypt(q,h,i[0], i[1],enc))

print(long_to_bytes(2681090278518926103596876336530260209472667687146599413889678415962493))