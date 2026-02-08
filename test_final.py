"""
FNM-509 v3.0 Hybrid Encryption - Complete Test Suite
"""

import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509

def main():
    print("╔══════════════════════════════════════════════════════╗")
    print("║  FNM-509 v3.0 Hybrid Encryption - Full Test Suite   ║")
    print("╚══════════════════════════════════════════════════════╝\n")
    
    # Initialize
    print("[1] Initializing FNM-509...")
    fnm = FNM509()
    print("    ✓ System initialized\n")
    
    # Generate keys
    print("[2] Generating NTRU key pair...")
    priv, pub = fnm.generate_keys()
    print(f"    ✓ Private key: {len(priv.coeffs)} coefficients")
    print(f"    ✓ Public key: {len(pub.coeffs)} coefficients\n")
    
    # Test cases
    test_cases = [
        ("Simple ASCII", "Hello World!"),
        ("Turkish UTF-8", "Merhaba dünya! çğıöşü"),
        ("Emojis", "🚀 🔒 💻 🌌 ✅"),
        ("Mixed", "Test-123: çok güzel! 🎉"),
        ("Long message", "A" * 1000 + " End"),
    ]
    
    print("[3] Running encryption/decryption tests...\n")
    
    all_passed = True
    for name, message in test_cases:
        try:
            # Encrypt
            ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(message)
            
            # Decrypt
            decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
            
            # Verify
            if decrypted == message:
                print(f"    ✅ {name:15} | {len(message):4} chars → {len(aes_ct):4} bytes | OK")
            else:
                print(f"    ❌ {name:15} | FAILED")
                all_passed = False
        except Exception as e:
            print(f"    ❌ {name:15} | ERROR: {str(e)}")
            all_passed = False
    
    print("\n" + "="*58)
    if all_passed:
        print("✅ ALL TESTS PASSED - System is fully functional!")
    else:
        print("❌ SOME TESTS FAILED")
    print("="*58)

if __name__ == "__main__":
    main()
