"""Test the Extended GCD polynomial inverse."""

import sys
sys.path.insert(0, '.')

from src.crypto.poly_inverse import poly_inverse_mod

# Test with simple polynomial mod 3
# f = 1 + x (coeffs = [1, 1])
# f^(-1) should exist mod 3
f = [1, 1, 0, 0, 0]
N = 5
p = 3

print("Testing polynomial inverse...")
print(f"f = {f} (represents 1 + x)")
print(f"N = {N}, modulus = {p}")

f_inv = poly_inverse_mod(f, N, p)

if f_inv:
    print(f"f^(-1) = {f_inv}")
    
    # Verify: f * f_inv = 1 mod (p, x^N-1)
    # Multiply manually
    product = [0] * (2 * N)
    for i, c1 in enumerate(f):
        for j, c2 in enumerate(f_inv):
            product[i+j] = (product[i+j] + c1 * c2) % p
    
    # Reduce mod x^N-1
    result = [0] * N
    for i, c in enumerate(product):
        result[i % N] = (result[i % N] + c) % p
    
    print(f"f * f^(-1) mod (p, x^N-1) = {result}")
    print(f"Is identity? {result[0] == 1 and all(c == 0 for c in result[1:])}")
else:
    print("Failed to find inverse!")

# Now test with a ternary polynomial like NTRU uses
print("\n--- Testing with ternary polynomial ---")
f_ternary = [2, 1, 0, 1, 1]  # -1, 1, 0, 1, 1 in ternary (2 = -1 mod 3)
f_inv2 = poly_inverse_mod(f_ternary, N, p)

if f_inv2:
    print(f"f = {f_ternary}")
    print(f"f^(-1) = {f_inv2}")
    
    # Verify
    product = [0] * (2 * N)
    for i, c1 in enumerate(f_ternary):
        for j, c2 in enumerate(f_inv2):
            product[i+j] = (product[i+j] + c1 * c2) % p
    
    result = [0] * N
    for i, c in enumerate(product):
        result[i % N] = (result[i % N] + c) % p
    
    print(f"f * f^(-1) = {result}")
    print(f"Is identity? {result[0] == 1 and all(c == 0 for c in result[1:])}")
else:
    print("Failed to find inverse!")
