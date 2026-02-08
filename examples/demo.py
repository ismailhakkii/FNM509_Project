"""
FNM-509 Interactive Demo Application
=====================================
Demonstrates all features of the cryptosystem with guided examples.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.crypto.fnm509_core import FNM509, analyze_polynomial_distribution, imo_compression_analysis
import time


def print_header(text):
    """Print styled header."""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_subheader(text):
    """Print styled subheader."""
    print(f"\n>>> {text}")
    print("-" * 70)


def demo_basic_encryption():
    """Demonstrate basic encryption/decryption."""
    print_header("DEMO 1: Basic Encryption & Decryption")
    
    # Initialize system
    print("Initializing FNM-509 cryptosystem...")
    fnm = FNM509(seed=42)
    
    # Generate keys
    print_subheader("Key Generation")
    start = time.time()
    priv_key, pub_key = fnm.generate_keys()
    elapsed = time.time() - start
    
    print(f"✓ Keys generated in {elapsed:.3f} seconds")
    print(f"  Private key: {priv_key}")
    print(f"  Public key:  {pub_key}")
    
    # Encrypt message
    print_subheader("Encryption")
    plaintext = "Hello, Quantum World!"
    print(f"Plaintext: '{plaintext}'")
    
    start = time.time()
    ciphertext = fnm.encrypt(plaintext)
    elapsed = time.time() - start
    
    print(f"✓ Encrypted in {elapsed:.4f} seconds")
    print(f"  Number of blocks: {len(ciphertext)}")
    print(f"  Block[0] coefficients (first 10): {ciphertext[0].coeffs[:10]}...")
    print(f"  Block[0] norm: {ciphertext[0].norm():.2f}")
    
    # Decrypt message
    print_subheader("Decryption")
    start = time.time()
    decrypted = fnm.decrypt(ciphertext)
    elapsed = time.time() - start
    
    print(f"✓ Decrypted in {elapsed:.4f} seconds")
    print(f"Decrypted: '{decrypted}'")
    
    # Verify
    if decrypted == plaintext:
        print("\n✅ SUCCESS: Decrypted message matches original!")
    else:
        print("\n❌ FAILURE: Decryption mismatch!")
    
    input("\nPress Enter to continue...")


def demo_utf8_support():
    """Demonstrate UTF-8 and international character support."""
    print_header("DEMO 2: UTF-8 & International Characters")
    
    fnm = FNM509(seed=123)
    fnm.generate_keys()
    
    test_messages = [
        "English: The quick brown fox",
        "Türkçe: Çok güzel bir gün",
        "Español: ¿Cómo estás?",
        "Deutsch: Äpfel, Öl, Über",
        "Emoji: 🔐 🌍 🚀 💻 ✨",
        "Mixed: Hello мир 世界 🌏"
    ]
    
    print("Testing various character encodings...\n")
    
    for i, plaintext in enumerate(test_messages, 1):
        print(f"{i}. Original:  {plaintext}")
        
        ciphertext = fnm.encrypt(plaintext)
        decrypted = fnm.decrypt(ciphertext)
        
        match = "✓" if decrypted == plaintext else "✗"
        print(f"   Decrypted: {decrypted} {match}")
        print()
    
    input("Press Enter to continue...")


def demo_long_messages():
    """Demonstrate handling of long messages with multiple blocks."""
    print_header("DEMO 3: Long Message Handling")
    
    fnm = FNM509(seed=456)
    fnm.generate_keys()
    
    # Generate increasingly long messages
    sizes = [10, 50, 100, 500, 1000]
    
    print("Testing messages of varying lengths:\n")
    print(f"{'Size':<10} {'Blocks':<10} {'Enc Time':<12} {'Dec Time':<12} {'Status'}")
    print("-" * 70)
    
    for size in sizes:
        plaintext = "X" * size
        
        # Encrypt
        start = time.time()
        ciphertext = fnm.encrypt(plaintext)
        enc_time = time.time() - start
        
        # Decrypt
        start = time.time()
        decrypted = fnm.decrypt(ciphertext)
        dec_time = time.time() - start
        
        status = "✓" if decrypted == plaintext else "✗"
        
        print(f"{size:<10} {len(ciphertext):<10} {enc_time:<12.4f} {dec_time:<12.4f} {status}")
    
    input("\nPress Enter to continue...")


def demo_polynomial_analysis():
    """Demonstrate polynomial analysis features."""
    print_header("DEMO 4: Polynomial & Security Analysis")
    
    fnm = FNM509(seed=789)
    priv_key, pub_key = fnm.generate_keys()
    
    # Analyze private key
    print_subheader("Private Key Analysis")
    priv_stats = analyze_polynomial_distribution(priv_key)
    
    print(f"Mean coefficient:    {priv_stats['mean']:.2f}")
    print(f"Max coefficient:     {priv_stats['max']}")
    print(f"Min coefficient:     {priv_stats['min']}")
    print(f"Non-zero count:      {priv_stats['non_zero']}")
    print(f"Zero count:          {priv_stats['zero_count']}")
    print(f"Euclidean norm:      {priv_stats['norm']:.2f}")
    
    # Analyze public key
    print_subheader("Public Key Analysis")
    pub_stats = analyze_polynomial_distribution(pub_key)
    
    print(f"Mean coefficient:    {pub_stats['mean']:.2f}")
    print(f"Max coefficient:     {pub_stats['max']}")
    print(f"Min coefficient:     {pub_stats['min']}")
    print(f"Non-zero count:      {pub_stats['non_zero']}")
    print(f"Euclidean norm:      {pub_stats['norm']:.2f}")
    
    # IMO compression analysis
    print_subheader("IMO-2023-C1 Compression Analysis")
    compression = imo_compression_analysis(priv_key)
    
    print(f"Non-zero coefficients:     {compression['non_zero_count']}")
    print(f"Standard storage (bits):   {compression['standard_storage_bits']}")
    print(f"Compressed storage (bits): {compression['compressed_storage_bits']}")
    print(f"Compression ratio:         {compression['compression_ratio']:.2%}")
    
    # Security metrics
    print_subheader("Security Metrics")
    metrics = fnm.get_security_metrics()
    
    for key, value in metrics.items():
        print(f"{key.replace('_', ' ').title():<30} {value}")
    
    input("\nPress Enter to continue...")


def demo_randomness_test():
    """Demonstrate randomness in encryption."""
    print_header("DEMO 5: Encryption Randomness Test")
    
    fnm = FNM509(seed=999)
    fnm.generate_keys()
    
    plaintext = "This is a test message"
    print(f"Plaintext: '{plaintext}'")
    print("\nEncrypting the same message 5 times...\n")
    
    ciphertexts = []
    for i in range(5):
        ct = fnm.encrypt(plaintext)
        ciphertexts.append(ct)
        
        # Show first few coefficients of first block
        preview = ct[0].coeffs[:8]
        print(f"Encryption {i+1}: {preview}...")
    
    # Verify all are different
    print("\nVerifying ciphertexts are different:")
    all_different = True
    for i in range(len(ciphertexts)):
        for j in range(i+1, len(ciphertexts)):
            if ciphertexts[i][0].coeffs == ciphertexts[j][0].coeffs:
                all_different = False
                break
    
    if all_different:
        print("✓ All ciphertexts are unique (proper randomization)")
    else:
        print("✗ Some ciphertexts match (randomization issue)")
    
    # Verify all decrypt correctly
    print("\nVerifying all decrypt to original:")
    for i, ct in enumerate(ciphertexts):
        decrypted = fnm.decrypt(ct)
        match = "✓" if decrypted == plaintext else "✗"
        print(f"  Ciphertext {i+1}: {match}")
    
    input("\nPress Enter to continue...")


def demo_error_handling():
    """Demonstrate error handling."""
    print_header("DEMO 6: Error Handling")
    
    fnm = FNM509()
    
    # Test encryption without keys
    print_subheader("Test 1: Encryption without key generation")
    try:
        fnm.encrypt("test")
        print("✗ Should have raised ValueError")
    except ValueError as e:
        print(f"✓ Correctly raised error: {e}")
    
    # Test decryption without keys
    print_subheader("Test 2: Decryption without key generation")
    try:
        fnm.decrypt([])
        print("✗ Should have raised ValueError")
    except ValueError as e:
        print(f"✓ Correctly raised error: {e}")
    
    # Test empty message
    print_subheader("Test 3: Empty message handling")
    fnm.generate_keys()
    try:
        ct = fnm.encrypt("")
        dec = fnm.decrypt(ct)
        print(f"✓ Empty message handled: '{dec}'")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    input("\nPress Enter to continue...")


def interactive_mode():
    """Interactive encryption/decryption mode."""
    print_header("INTERACTIVE MODE")
    
    fnm = FNM509()
    
    print("Generating keys...")
    fnm.generate_keys()
    print("✓ Keys ready!\n")
    
    while True:
        print("\nOptions:")
        print("  1. Encrypt a message")
        print("  2. Decrypt last ciphertext")
        print("  3. Generate new keys")
        print("  4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            plaintext = input("\nEnter message to encrypt: ")
            try:
                start = time.time()
                ciphertext = fnm.encrypt(plaintext)
                elapsed = time.time() - start
                
                print(f"\n✓ Encrypted in {elapsed:.4f}s")
                print(f"  Blocks: {len(ciphertext)}")
                print(f"  Total size: ~{len(ciphertext) * 509 * 2} bits")
                
                # Store for decryption
                fnm._last_ct = ciphertext
                
            except Exception as e:
                print(f"\n✗ Error: {e}")
        
        elif choice == "2":
            if not hasattr(fnm, '_last_ct'):
                print("\n✗ No ciphertext available. Encrypt a message first.")
            else:
                try:
                    start = time.time()
                    decrypted = fnm.decrypt(fnm._last_ct)
                    elapsed = time.time() - start
                    
                    print(f"\n✓ Decrypted in {elapsed:.4f}s")
                    print(f"  Message: '{decrypted}'")
                    
                except Exception as e:
                    print(f"\n✗ Error: {e}")
        
        elif choice == "3":
            print("\nGenerating new keys...")
            fnm.generate_keys()
            print("✓ New keys generated!")
            if hasattr(fnm, '_last_ct'):
                delattr(fnm, '_last_ct')
        
        elif choice == "4":
            print("\nExiting interactive mode...")
            break
        
        else:
            print("\n✗ Invalid option")


def main():
    """Main demo application."""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║         FNM-509 Post-Quantum Cryptosystem - Demo Suite           ║
║                                                                   ║
║  NTRU-based Lattice Encryption | N=509 | Security: 128-bit      ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
""")
    
    demos = [
        ("Basic Encryption & Decryption", demo_basic_encryption),
        ("UTF-8 & International Characters", demo_utf8_support),
        ("Long Message Handling", demo_long_messages),
        ("Polynomial & Security Analysis", demo_polynomial_analysis),
        ("Encryption Randomness Test", demo_randomness_test),
        ("Error Handling", demo_error_handling),
        ("Interactive Mode", interactive_mode),
    ]
    
    while True:
        print("\n" + "=" * 70)
        print("  Available Demos:")
        print("=" * 70)
        
        for i, (name, _) in enumerate(demos, 1):
            print(f"  {i}. {name}")
        print(f"  {len(demos) + 1}. Run all demos")
        print(f"  {len(demos) + 2}. Exit")
        
        try:
            choice = input(f"\nSelect demo (1-{len(demos) + 2}): ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(demos):
                demos[choice_num - 1][1]()
            elif choice_num == len(demos) + 1:
                # Run all (except interactive)
                for i in range(len(demos) - 1):
                    demos[i][1]()
                print_header("All Demos Complete!")
                break
            elif choice_num == len(demos) + 2:
                print("\nThank you for using FNM-509!")
                break
            else:
                print("✗ Invalid selection")
        
        except KeyboardInterrupt:
            print("\n\nInterrupted by user.")
            break
        except Exception as e:
            print(f"✗ Error: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
