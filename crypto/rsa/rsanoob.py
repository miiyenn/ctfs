from Crypto.Util.number import long_to_bytes

e = 1
c = 9327565722767258308650643213344542404592011161659991421
n = 245841236512478852752909734912575581815967630033049838269083


sum = 0

'''
for x in range(len(n)):
    sum += int(x)
if sum%3 == 0:
    print("n is divisible by 3")
elif sum%2 == 0:
    print('n is divisible by 2')

print(sum)
'''


p = 3
q = int(int(n)/3)

phi_n = (p-1)*(q-1)
d = pow(e, -1, phi_n)

message = pow(c, d, int(n))
flag = long_to_bytes(message)
print(flag)