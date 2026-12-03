
from .core import encrypt_block, decrypt_block


class FrostCipher:
    def __init__(self, key):
        if not isinstance(key, int) or not 0 <= key <= 0xFF:
            raise ValueError("Key must be an 8-bit integer.")

        self.key = key

def encrypt(self, block):
    if not isinstance(block, int) or not 0 <= block <= 0xFFFF:
        raise ValueError("Block must be a 16-bit integer.")
    return encrypt_block(block, self.key)

def decrypt(self, block):
    if not isinstance(block, int) or not 0 <= block <= 0xFFFF:
        raise ValueError("Block must be a 16-bit integer.")
    return decrypt_block(block, self.key)
