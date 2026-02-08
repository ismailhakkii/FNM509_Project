"""
FNM-509 Analytics Test
Test the new analytics and metrics functionality
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.crypto.fnm509_core import FNM509
import time

def test_analytics():
    """Test encryption/decryption with metrics."""
    print("=" * 70)
    print("FNM-509 Analytics Test")
    print("=" * 70)
    
    # Initialize system
    print("\n[1] Initializing FNM-509 cryptosystem...")
    fnm = FNM509(seed=42)
    
    # Generate keys
    print("[2] Generating keys...")
    start = time.time()
    priv_key, pub_key = fnm.generate_keys()
    elapsed = time.time() - start
    print(f"    ✓ Keys generated in {elapsed:.3f}s")
    
    # Test messages
    test_messages = [
        "Hello World!",
        "Short",
        "This is a longer message to test compression ratios and performance metrics.",
        "Türkçe karakterler: çğıöşü ÇĞIÖŞÜ",
        "Emoji test: 🔐 🌍 🚀 💻 ✨",
        "A" * 100,  # 100 characters
    ]
    
    print("\n[3] Testing encryption/decryption with analytics...\n")
    
    for i, plaintext in enumerate(test_messages, 1):
        print(f"\n--- Test {i} ---")
        print(f"Message: {plaintext[:50]}{'...' if len(plaintext) > 50 else ''}")
        print(f"Length: {len(plaintext)} chars")
        
        # Encrypt
        ntru_ct, aes_ct, nonce, ephemeral, enc_metrics = fnm.encrypt(plaintext)
        
        print(f"\n📊 Encryption Metrics:")
        print(f"  Total time:        {enc_metrics['encryption_time_ms']:.2f} ms")
        print(f"  NTRU time:         {enc_metrics['ntru_time_ms']:.2f} ms")
        print(f"  AES time:          {enc_metrics['aes_time_ms']:.2f} ms")
        print(f"  Plaintext size:    {enc_metrics['plaintext_size_bytes']} bytes")
        print(f"  Ciphertext size:   {enc_metrics['total_ciphertext_size_bytes']} bytes")
        print(f"  Compression ratio: {enc_metrics['compression_ratio_percent']:.2f}%")
        print(f"  Expansion factor:  {enc_metrics['expansion_factor']:.2f}x")
        print(f"  Overhead:          {enc_metrics['overhead_bytes']} bytes")
        
        # Decrypt
        decrypted, dec_metrics = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
        
        print(f"\n📊 Decryption Metrics:")
        print(f"  Total time:        {dec_metrics['decryption_time_ms']:.2f} ms")
        print(f"  AES decryption:    {dec_metrics['aes_decryption_time_ms']:.2f} ms")
        
        # Verify
        if decrypted == plaintext:
            print("\n✅ SUCCESS: Decryption matches original!")
        else:
            print("\n❌ FAILURE: Decryption mismatch!")
            print(f"Expected: {plaintext}")
            print(f"Got:      {decrypted}")
    
    print("\n" + "=" * 70)
    print("✅ Analytics test completed!")
    print("=" * 70)

if __name__ == "__main__":
    test_analytics()
