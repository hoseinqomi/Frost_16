
MASK = 0xFF
ROUNDS = 4


def rot8(value, shift):
    return ((value << shift) | (value >> (8 - shift))) & MASK


def round_function(right, key):
    a = (right + key) & MASK
    b = (3 * right + 7) & MASK
    return rot8(a ^ b, 3)


def round_keys(key):
    return [(key + 61 * i) & MASK
            for i in range(1, ROUNDS + 1)]


def encrypt_block(block, key):
    left = (block >> 8) & MASK
    right = block & MASK

    for rk in round_keys(key):
        left, right = right, left ^ round_function(right, rk)

    return (left << 8) | right


def decrypt_block(block, key):
    left = (block >> 8) & MASK
    right = block & MASK

    for rk in reversed(round_keys(key)):
        left, right = right ^ round_function(left, rk), left

    return (left << 8) | right
