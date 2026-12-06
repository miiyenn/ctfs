import requests as r

aasgjskgjsdgh = 'aaaaaaaaaaaaaa63727970746f7b70336e3675316e355f683437335f3363627d'
print(len(aasgjskgjsdgh))
print(bytes.fromhex(aasgjskgjsdgh))
valid = '_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*(){}'


FIRSTCHECK = r.get(f'https://aes.cryptohack.org/ecb_oracle/encrypt/aaaaaaaaaaaaaa/')
print(FIRSTCHECK.content)
check = '91baef45ec866d13fee20247bcedf881551a7286812e002d28b28188296ad1ca1fd3439a7f4caf08747b538cfa79a6ec'
print(check[32:36])

for i in valid:
    print(hex(int.from_bytes(i.encode()))[2:])
    payload = aasgjskgjsdgh + hex(int.from_bytes(i.encode()))[2:]
    sc = r.get(f'https://aes.cryptohack.org/ecb_oracle/encrypt/{payload}/')
    if check[32:36] in str(sc.content):
        print(f'{i} is the next part of the plaintext')
        print(hex(int.from_bytes(i.encode()))[2:])
        break