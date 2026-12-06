import requests

def sign(username):
    a = requests.get(f'https://web.cryptohack.org/digestive/sign/{username}')
    return a.json()

def verify(msg, signature):
    a = requests.get(f'https://web.cryptohack.org/digestive/verify/{msg}/{signature}')
    return a.json()

a = bytes.fromhex(sign('meowmeow')['signature'])
b = verify("{'admin': True}", 'bd9d4faad087fe1f2480c1045419e025e6c4d9b378b54d804949b36a0920e8449512a6e831b767ca4534b5355f69f2cb')
print(b)