from Crypto.Util.number import getPrime
from Crypto.Random import random
from Crypto.Cipher import AES
from Crypto.Util.number import inverse
from Crypto.Util.Padding import pad, unpad
import hashlib

# Elliptic Curve defined by y^2 = x^3 + x + 4 over Finite Field of size 99061670249353652702595159229088680425828208953931838069069584252923270946291
# Generator point: (43190960452218023575787899214023014938926631792651638044680168600989609069200 : 20971936269255296908588589778128791635639992476076894152303569022736123671173 : 1)

# Alice sends public key: 87360200456784002948566700858113190957688355783112995047798140117594305287669
# Bob sends public key: 6082896373499126624029343293750138460137531774473450341235217699497602895121

# Alice sends encrypted_flag: {'iv': 'ceb34a8c174d77136455971f08641cc5', 'encrypted_flag': 'b503bf04df71cfbd3f464aec2083e9b79c825803a4d4a43697889ad29eb75453'}
p = 99061670249353652702595159229088680425828208953931838069069584252923270946291
E = EllipticCurve(GF(p), [1,4])
G = E(43190960452218023575787899214023014938926631792651638044680168600989609069200,20971936269255296908588589778128791635639992476076894152303569022736123671173)

Ax = 87360200456784002948566700858113190957688355783112995047798140117594305287669
Bx = 6082896373499126624029343293750138460137531774473450341235217699497602895121

# A = E.lift_x(87360200456784002948566700858113190957688355783112995047798140117594305287669)
B = E.lift_x(6082896373499126624029343293750138460137531774473450341235217699497602895121)
#okay according to water TM except he's ragebaiting me, i need to manually calculate y fml

Ay_2 = Ax **3  + Ax + 4
#need to get modular sqrt of Ay_2
#try if p = 3 mod 4 -> easy formula
print(p % 4) #yep it is

root1 = pow(Ay_2, ((p+1)//4), p)
root2 = pow(-Ay_2, ((p+1)//4),p)

#assume A is root 2
#okay A was root2 fml - chris, after discovering that her n_a * G == A
A = E(Ax, root2)

print(root1)
print(root2)



iv = 'ceb34a8c174d77136455971f08641cc5'
ct = 'b503bf04df71cfbd3f464aec2083e9b79c825803a4d4a43697889ad29eb75453'

# print(factor(G.order() - 1)) #not smooth sadly 

#n being only 64 bits means that it can be brute forced
#sadly since the order isn't smooth we can't exactly use PH

# print((7 * 11 * 17 * 191 * 317 * 331 * 5221385621 * 5397618469).bit_length())
# print(factor(G.order()))

#fuck it let's try PH first and see if i remember lmao
#we wanna derive n_a

n = G.order()
mods = list(factor(n)[:-2])
rems = []

for b,e in mods:
    print(b**e)
    Gi = G * ZZ(n//int(b**e))
    Ai = A * ZZ(n//int(b**e))
    rems.append(discrete_log(Ai,Gi,operation='+'))

n_a = crt(rems[:-1], [b**e for b,e in mods[:-1]])
print(n_a.bit_length())

print(n_a * G)
print(A)

def gen_shared_secret(P, n):
	S = n*P #the shared secret is computed by point multiplying P by n 
	return S.xy()[0] #returns the point S

shared_secret = gen_shared_secret(B,n_a)
sha1 = hashlib.sha1()
sha1.update(str(shared_secret).encode('ascii'))
key = sha1.digest()[:16]
cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
pt = cipher.decrypt(bytes.fromhex(ct))

print(pt)