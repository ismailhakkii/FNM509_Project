"""
FNM-509 Complete Encryption/Decryption Demo
Shows both encrypted and decrypted messages.
"""

import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509

def print_box(title, content, color_code=""):
    """Print content in a box."""
    width = 55
    print("\n" + "═" * width)
    print(f"{title:^{width}}")
    print("═" * width)
    if isinstance(content, list):
        for line in content:
            print(line)
    else:
        print(content)
    print("═" * width)

def main():
    print("\n╔════════════════════════════════════════════════════╗")
    print("║  FNM-509 Encryption ↔ Decryption Demo             ║")
    print("╚════════════════════════════════════════════════════╝")
    
    # Initialize
    print("\n[1] System initialization...")
    fnm = FNM509()
    fnm.generate_keys()
    print("    ✓ Keys generated")
    
    # Original message
    message = "Merhaba! Bu çok gizli bir mesajdır. 🔐🚀"
    print_box("📝 ORIGINAL MESSAGE", message)
    
    # Encrypt
    print("\n[2] Encrypting...")
    ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(message)
    
    encrypted_info = [
        f"NTRU Coefficients: {len(ntru_ct.coeffs)}",
        f"NTRU Preview: {ntru_ct.coeffs[:8]}...",
        f"",
        f"AES Ciphertext ({len(aes_ct)} bytes):",
        f"{aes_ct.hex()[:64]}...",
        f"",
        f"Nonce: {nonce.hex()}"
    ]
    print_box("🔐 ENCRYPTED DATA", encrypted_info)
    
    # Decrypt
    print("\n[3] Decrypting...")
    decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
    
    # Show decrypted
    decrypted_info = [
        decrypted,
        "",
        f"Length: {len(decrypted)} characters",
        f"Bytes: {len(decrypted.encode('utf-8'))} bytes",
        "",
        f"Turkish chars: {'Yes 🇹🇷' if any(c in 'çğıöşüÇĞİÖŞÜ' for c in decrypted) else 'No'}",
        f"Emojis: {'Yes 😀' if any(ord(c) > 127 for c in decrypted) else 'No'}"
    ]
    print_box("🔓 DECRYPTED MESSAGE", decrypted_info)
    
    # Verification
    print("\n[4] Verification...")
    if message == decrypted:
        print("    ✅ SUCCESS: Messages match perfectly!")
        print(f"    ✓ Original:  '{message}'")
        print(f"    ✓ Decrypted: '{decrypted}'")
    else:
        print("    ❌ FAILED: Messages differ!")
    
    print("\n" + "="*55)
    print("💡 In the GUI:")
    print("   • Original message → Message Input panel")
    print("   • Encrypted data → Encrypted Data panel")
    print("   • Decrypted result → Decrypted Message panel")
    print("   • All three visible at once!")
    print("="*55 + "\n")

if __name__ == "__main__":
    main()
