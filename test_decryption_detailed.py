"""
Detailed decryption verification test
Shows step-by-step encryption and decryption process
"""
import sys
sys.path.insert(0, '.')

from src.crypto.fnm509_core import FNM509

def test_case(name, message):
    """Test a single case with detailed output."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    
    fnm = FNM509()
    fnm.generate_keys()
    
    # Original
    print(f"\n📝 ORIGINAL MESSAGE:")
    print(f"   Text: '{message}'")
    print(f"   Length: {len(message)} characters")
    print(f"   Bytes: {len(message.encode('utf-8'))} bytes")
    print(f"   UTF-8: {message.encode('utf-8').hex()[:60]}...")
    
    # Encrypt
    print(f"\n🔒 ENCRYPTION:")
    ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(message)
    print(f"   ✓ NTRU coefficients: {len(ntru_ct.coeffs)}")
    print(f"   ✓ AES ciphertext: {len(aes_ct)} bytes")
    print(f"   ✓ Nonce: {nonce.hex()}")
    print(f"   ✓ AES preview: {aes_ct.hex()[:40]}...")
    
    # Decrypt
    print(f"\n🔓 DECRYPTION:")
    decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
    print(f"   Text: '{decrypted}'")
    print(f"   Length: {len(decrypted)} characters")
    print(f"   Bytes: {len(decrypted.encode('utf-8'))} bytes")
    
    # Verify
    print(f"\n✅ VERIFICATION:")
    if message == decrypted:
        print(f"   ✓ Perfect Match!")
        print(f"   ✓ Character-by-character: IDENTICAL")
        print(f"   ✓ Byte-by-byte: IDENTICAL")
        print(f"   ✓ Length: {len(message)} == {len(decrypted)}")
        return True
    else:
        print(f"   ✗ FAILED!")
        print(f"   ✗ Original: {len(message)} chars")
        print(f"   ✗ Decrypted: {len(decrypted)} chars")
        print(f"   ✗ Difference detected!")
        
        # Character comparison
        min_len = min(len(message), len(decrypted))
        for i in range(min_len):
            if message[i] != decrypted[i]:
                print(f"   ✗ First diff at position {i}:")
                print(f"      Original: '{message[i]}' (U+{ord(message[i]):04X})")
                print(f"      Decrypted: '{decrypted[i]}' (U+{ord(decrypted[i]):04X})")
                break
        return False

def main():
    print("╔" + "═"*58 + "╗")
    print("║" + " "*15 + "FNM-509 Decryption Test" + " "*20 + "║")
    print("╚" + "═"*58 + "╝")
    
    test_cases = [
        ("Simple ASCII", "Hello World!"),
        ("Turkish", "Merhaba! Çok güzel şifreleme sistemi. ğüşıöç"),
        ("Emojis", "Test 🔐🚀🇹🇷😀✅"),
        ("Mixed", "Şifreli mesaj: 🔐 çok güzel! 123"),
        ("Long Text", "A" * 500 + "Ğ" * 100 + "🔐" * 50),
        ("Special Chars", "!@#$%^&*()_+-=[]{}|;:'\",.<>?/\\"),
        ("Numbers", "0123456789 × 10 = Test"),
        ("Whitespace", "Tab:\t\nNewline:\nSpace: test"),
    ]
    
    results = []
    for name, message in test_cases:
        result = test_case(name, message)
        results.append((name, result))
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 SUMMARY")
    print(f"{'='*60}")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status} | {name}")
    
    print(f"\n{'='*60}")
    if passed == total:
        print(f"✅ ALL {total} TESTS PASSED - Decryption is 100% working!")
    else:
        print(f"⚠️ {passed}/{total} tests passed - {total-passed} failures")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
