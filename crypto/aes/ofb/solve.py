from Crypto.Cipher import AES
ciphertext = '03b3a83de0348fa6279a9c9756b53f36ecb07cde0012f93468446d49c385b0e224af908ad9fb49539ea30a8a22ac303faa'
iv, ct = ciphertext[:32], ciphertext[32:]

print(iv)
print(ct)

#sent ct as the pt, gets xored w D(IV), since pt ^ D(IV) --> ct, then ct ^ D(IV) --> pt

print(bytes.fromhex('63727970746f7b3066625f31355f35796d6d3337723163346c5f2121213131217d'))