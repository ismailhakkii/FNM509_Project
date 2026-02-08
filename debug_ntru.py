"""
Debug NTRU encryption/decryption
"""

import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509, Polynomial

# Initialize
fnm = FNM509(seed=42)
priv, pub = fnm.generate_keys()

# Simple test: single byte
plaintext = "A"  # ASCII 65 = 01000001
print(f"Plaintext: {plaintext} (ASCII: {ord(plaintext)})")

byte_data = plaintext.encode('utf-8')
print(f"Bytes: {list(byte_data)}")

# Manual encryption
m_coeffs = []
for byte_val in byte_data:
    bits = format(byte_val, '08b')
    print(f"Bits: {bits}")
    for bit in bits:
        m_coeffs.append(int(bit))

print(f"Message coefficients: {m_coeffs[:16]}")

# Create polynomials
m_poly = Polynomial(m_coeffs, fnm.N, fnm.q)
print(f"Message polynomial (first 10): {m_poly.coeffs[:10]}")

# Check private key structure
print(f"\nPrivate key (first 10): {priv.coeffs[:10]}")
print(f"Private key mod 3 (first 10): {[c % 3 for c in priv.coeffs[:10]]}")

# Manual encryption step-by-step
from src.crypto.fnm509_core import FibonacciPRNG
import secrets

prng = FibonacciPRNG(fnm.p)
r_coeffs = prng.generate(fnm.N, seeds=(5, 7))
r_poly = Polynomial(r_coeffs, fnm.N, fnm.q)

print(f"\nBlinding polynomial (first 10): {r_poly.coeffs[:10]}")

# e = r*h + m
e_poly = r_poly.mul(pub).add(m_poly)
print(f"Ciphertext (first 10): {e_poly.coeffs[:10]}")

# Manual decryption
# a = f * e
a_poly = priv.mul(e_poly)
print(f"\na = f*e (first 10): {a_poly.coeffs[:10]}")

# Center lift
a_lifted = a_poly.center_lift()
print(f"Center lifted (first 10): {a_lifted.coeffs[:10]}")

# Mod p
m_recovered = a_lifted.mod_small(fnm.p)
print(f"Recovered message (first 10): {m_recovered.coeffs[:10]}")
print(f"Original message (first 10): {m_coeffs[:10]}")

# Check match
match = all(m_recovered.coeffs[i] % 3 == m_coeffs[i] % 3 for i in range(len(m_coeffs)))
print(f"\nCoefficients match (mod 3): {match}")

# Try to decode
temp_bits = ""
for i, c in enumerate(m_recovered.coeffs[:len(m_coeffs)]):
    if c == 1 or c == -2:
        temp_bits += "1"
    elif c == 0:
        temp_bits += "0"
    elif c == -1 or c == 2:
        temp_bits += "1"
    else:
        temp_bits += "0"

print(f"\nRecovered bits: {temp_bits[:8]}")
print(f"Original bits:  {format(byte_data[0], '08b')}")

# Decode byte
recovered_byte = int(temp_bits[:8], 2)
print(f"\nRecovered byte: {recovered_byte} (expected: {byte_data[0]})")
print(f"Recovered char: {chr(recovered_byte)} (expected: {plaintext})")
