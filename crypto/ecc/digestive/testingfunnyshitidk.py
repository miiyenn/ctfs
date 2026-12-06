from ecdsa import SigningKey

SK = SigningKey.generate()
VK = SK.verifying_key

print(SK)
print(VK)