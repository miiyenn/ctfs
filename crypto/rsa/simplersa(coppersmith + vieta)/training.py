from Crypto.Util.number import bytes_to_long,getPrime

FLAG = b"sctf{hast@d's_br0adcast_is_the_way_2_go}"
m = bytes_to_long(FLAG)

#(remove later) start of interactive RSA
while True:
    n = getPrime(1024) * getPrime(1024)
    e = 3
    ct = pow(m,e,n)
    print(f'{e = }')
    user_input = int(input('enter 1 for a new ciphertext and modulus: '))
    if user_input == 1:
        print(f'{n = }')
        print(f'{ct = }')
    else:
        exit()