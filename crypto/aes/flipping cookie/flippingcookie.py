import requests as r
print(f"admin=False".encode())

#in cbc bit flipping, got formula to calculate the new byte
#usually it's checking for a specific aspect and not checking if the whole flag is readable, thus you can lwk just flip some bits oooh
#you need to know what to change too
#formula: desired byte = old ct byte ^ old pt byte ^ desired pt byte

#note: because admin=False is within the first block, it actually gets xored with the iv byte instead of the ct byte, so take note
#ensure that new and old are the same length if delimiters matter

cookie = r.get('https://aes.cryptohack.org/flipping_cookie/get_cookie/').json()
ct = cookie['cookie']
print(ct)

iv,ct = ct[:32], ct[32:]
iv = bytes.fromhex(iv)

false = b'False'
true = b'True;'

modified_iv = bytearray(iv)
print(modified_iv)
print(modified_iv[6+1])
for i in range(len(true)): #admin=, so start flipping at 6
    temp = iv[6+i] ^ false[i] ^ true[i]
    modified_iv[6+i] = temp
    
print(modified_iv)

sol = r.get(f'https://aes.cryptohack.org/flipping_cookie/check_admin/{ct}/{modified_iv.hex()}/')
print(sol.content)