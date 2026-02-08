#!/usr/bin/env python3
"""Detailed debugging of NTRU encryption/decryption."""

import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509, Polynomial

def test_manual():
    """Manually test NTRU with detailed output."""
    print("=== NTRU Decryption Debug ===\n")
    
    fnm = FNM509(seed=42)
    priv, pub = fnm.generate_keys()
    
    print(f"Parameters: N={fnm.N}, q={fnm.q}, p={fnm.p}")
    print(f"Private key f: coeffs[0:5] = {priv.coeffs[:5]}")
    print(f"Public key h: coeffs[0:5] = {pub.coeffs[:5]}")
    print(f"f_inv_p: coeffs[0:5] = {fnm.f_inv_p.coeffs[:5]}\n")
    
    # Test with single byte
    test_byte = ord('A')  # 65 = 0b01000001
    print(f"Test byte: {test_byte} = 0b{test_byte:08b}\n")
    
    # Manual encryption
    m_coeffs = []
    bits = format(test_byte, '08b')
    for bit in bits:
        m_coeffs.append(int(bit))
    
    print(f"Message coeffs (binary): {m_coeffs}")
    m_poly = Polynomial(m_coeffs, fnm.N, fnm.q)
    
    # Generate random r
    import secrets
    r_coeffs = fnm.prng.generate(fnm.N, seeds=(secrets.randbelow(50), secrets.randbelow(50)))
    r_poly = Polynomial(r_coeffs, fnm.N, fnm.q)
    
    # Encrypt: e = r*h + m mod q
    e_poly = r_poly.mul(pub).add(m_poly)
    print(f"Ciphertext e: coeffs[0:5] = {e_poly.coeffs[:5]}\n")
    
    # Decrypt step by step
    print("--- Decryption Steps ---")
    
    # Step 1: a = f * e mod q
    a_poly = priv.mul(e_poly)
    print(f"1. a = f*e: coeffs[0:5] = {a_poly.coeffs[:5]}")
    
    # Step 2: Center lift
    a_lifted = a_poly.center_lift()
    print(f"2. a_lifted: coeffs[0:5] = {a_lifted.coeffs[:5]}")
    
    # Step 3: Reduce mod p
    a_mod_p = a_lifted.mod_small(fnm.p)
    print(f"3. a mod p: coeffs[0:5] = {a_mod_p.coeffs[:5]}")
    
    # Step 4: Multiply by f_inv_p
    m_raw = fnm.f_inv_p.mul(a_mod_p)
    print(f"4. f_inv_p * a: coeffs[0:5] = {m_raw.coeffs[:5]}")
    
    # Step 5: Final mod p
    m_recovered = m_raw.mod_small(fnm.p)
    print(f"5. m recovered: coeffs[0:8] = {m_recovered.coeffs[:8]}")
    print(f"   Original m:  coeffs[0:8] = {m_coeffs}\n")
    
    # Convert back to bits
    recovered_bits = ""
    for i in range(8):
        c = m_recovered.coeffs[i] % fnm.p
        if c == 1:
            recovered_bits += "1"
        else:
            recovered_bits += "0"
    
    print(f"Recovered bits: {recovered_bits}")
    print(f"Original bits:  {bits}")
    print(f"Match: {recovered_bits == bits}")
    
    # Check if f*f_inv_p = 1 mod p
    print("\n--- Verification: f * f_inv_p mod p ---")
    f_mod_p = Polynomial(priv.coeffs, fnm.N, fnm.p)
    test_prod = f_mod_p.mul(fnm.f_inv_p).mod_small(fnm.p)
    print(f"(f * f_inv_p) mod p: coeffs[0:5] = {test_prod.coeffs[:5]}")
    print(f"Should be [1, 0, 0, ...]: {test_prod.coeffs[0] == 1 and all(c == 0 for c in test_prod.coeffs[1:10])}")

if __name__ == "__main__":
    test_manual()
