"""
Test verification logic
"""
import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509

print("Testing verification logic...\n")

fnm = FNM509()
fnm.generate_keys()

# Original message
original = "Test mesajı 🔐"
print(f"Original: '{original}'")

# Encrypt
ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(original)
print(f"Encrypted: NTRU={len(ntru_ct.coeffs)} coeffs, AES={len(aes_ct)} bytes")

# Decrypt
decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
print(f"Decrypted: '{decrypted}'")

# Verify
if decrypted == original:
    print("\n✅ SUCCESS: Messages match!")
else:
    print(f"\n❌ FAILED:")
    print(f"  Original length: {len(original)}")
    print(f"  Decrypted length: {len(decrypted)}")
    print(f"  Original bytes: {original.encode('utf-8').hex()}")
    print(f"  Decrypted bytes: {decrypted.encode('utf-8').hex()}")
