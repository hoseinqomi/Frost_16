
import unittest
from frost16 import FrostCipher


class TestFrost16(unittest.TestCase):

    def test_encrypt_decrypt(self):
        cipher = FrostCipher(0xEE)
        plaintext = 0x1234

        encrypted = cipher.encrypt(plaintext)
        decrypted = cipher.decrypt(encrypted)

        self.assertEqual(decrypted, plaintext)

    def test_known_vector(self):
        cipher = FrostCipher(0xEE)
        self.assertEqual(cipher.encrypt(0x1234), 0x9744)

    def test_zero_block(self):
        cipher = FrostCipher(0x00)
        self.assertEqual(cipher.decrypt(cipher.encrypt(0x0000)), 0x0000)


if __name__ == "__main__":
    unittest.main()
