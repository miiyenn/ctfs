from Crypto.Util.number import bytes_to_long,getPrime

FLAG = b'sctf{xxxxxx}'
m = bytes_to_long(FLAG)

def get_ciphertexts(i):
    p = getPrime(1024)
    q = getPrime(1024)
    n = p*q
    e = 3
    ct = pow(m,e,n)
    print(f'c{i+1} = {ct}')
    print(f'n{i+1} = {n}\n')

for i in range(3):
    get_ciphertexts(i)
