
# Frost16 — Mathematics

## Block Structure

- Block size: 16 bits
- Left half: 8 bits
- Right half: 8 bits
- Rounds: 4

## Key Schedule

K_i = (K + 61i) mod 256

## Round Function

F(R, K) = ROT8(
    ((R + K) mod 256)
    XOR
    ((3R + 7) mod 256),
    3
)

## Feistel Transformation

L_(i+1) = R_i

R_(i+1) = L_i XOR F(R_i, K_i)
