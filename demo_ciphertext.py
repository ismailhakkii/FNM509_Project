"""
FNM-509 Ciphertext Display Demo
Demonstrates the new ciphertext viewing and copying features.
"""

import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509

def main():
    print("╔═══════════════════════════════════════════════════╗")
    print("║  FNM-509 Ciphertext Display Demo                 ║")
    print("╚═══════════════════════════════════════════════════╝\n")
    
    # Initialize and generate keys
    print("[1] Initializing system...")
    fnm = FNM509()
    fnm.generate_keys()
    print("    ✓ Keys generated\n")
    
    # Encrypt a message
    message = "Merhaba! Bu gizli bir mesajdır 🔐"
    print(f"[2] Original message:\n    '{message}'\n")
    
    ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(message)
    
    # Display ciphertext details
    print("[3] Encrypted Data:\n")
    print("═══════════════════════════════════════════════════")
    print("🔐 HYBRID CIPHERTEXT (NTRU + AES-256-GCM)")
    print("═══════════════════════════════════════════════════\n")
    
    print(f"[NTRU Key Encapsulation]")
    print(f"  Coefficients: {len(ntru_ct.coeffs)}")
    print(f"  Preview: {ntru_ct.coeffs[:10]}...")
    print(f"  Norm: {ntru_ct.norm():.2f}\n")
    
    print(f"[AES-256-GCM Ciphertext]")
    print(f"  Size: {len(aes_ct)} bytes")
    print(f"  Hex (first 64 chars): {aes_ct.hex()[:64]}...")
    print(f"  Full hex length: {len(aes_ct.hex())} characters\n")
    
    print(f"[Nonce]")
    print(f"  Size: {len(nonce)} bytes")
    print(f"  Hex: {nonce.hex()}\n")
    
    print("═══════════════════════════════════════════════════")
    
    # Decrypt and verify
    print("\n[4] Decryption test...")
    decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
    
    if decrypted == message:
        print(f"    ✅ SUCCESS! Decrypted: '{decrypted}'")
    else:
        print(f"    ❌ FAILED!")
    
    print("\n" + "="*53)
    print("💡 TIP: In the GUI, you can now:")
    print("   • See full ciphertext in the 'Encrypted Data' panel")
    print("   • Click 'Copy Ciphertext' to copy to clipboard")
    print("   • Click 'Export to File' to save as .fnm file")
    print("="*53)

if __name__ == "__main__":
    main()
