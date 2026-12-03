
# Frost16 — Architecture

Frost16 uses a simplified Feistel Network.

Each 16-bit block is divided into two 8-bit halves:

- L: Left half
- R: Right half

Each round performs two operations:

1. The right half becomes the new left half.
2. The old left half is XORed with the round function output.

The process is repeated four times.

Decryption reverses the round-key order.
