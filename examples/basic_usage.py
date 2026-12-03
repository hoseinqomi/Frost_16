
from frost16 import FrostCipher

cipher = FrostCipher(key=0xEE)

plaintext = 0x1234
encrypted = cipher.encrypt(plaintext)
decrypted = cipher.decrypt(encrypted)

print(f"Plaintext:  0x{plaintext:04X}")
print(f"Encrypted:  0x{encrypted:04X}")
print(f"Decrypted:  0x{decrypted:04X}")
