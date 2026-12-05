from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key = RSA.generate(2048)
private_key = key.export_key()
public_key = key.publickey().export_key()

print("Private Key:", private_key)
print("\nPublic Key:", public_key)

private_cipher = PKCS1_OAEP.new(RSA.import_key(private_key))
public_cipher = PKCS1_OAEP.new(RSA.import_key(public_key))

plaintext = b"Ali Mohamed - RSA Test"
print("\nPlaintext:", plaintext)

ciphertext = public_cipher.encrypt(plaintext)
print("\nCiphertext:", ciphertext)

decrypted_text = private_cipher.decrypt(ciphertext)
print("\nDecrypted:", decrypted_text)
