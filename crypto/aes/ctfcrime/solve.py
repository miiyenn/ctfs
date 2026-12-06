import requests

random = bytes.fromhex('70784a9d40ad9fa7bb32cbcc9b1ca4285d612d7256f8d3b99f95440b99ffdab0eb')
ct_len = len(random)

allowed = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890(){}_'
flag = 'crypto{'
length = 0


while '}' not in flag:
    for i in allowed:
        print((flag + i).encode().hex())
        a = requests.get(f'https://aes.cryptohack.org/ctrime/encrypt/{i.encode().hex()}')
        print('sent')
        b = bytes.fromhex(a.json()['ciphertext'])
        if len(b) > length:
            length = len(b)
        if len(b) < length:
            flag += i
print(flag)