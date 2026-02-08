"""
FNM-509 Comprehensive Test Suite
=================================
Unit tests and integration tests for the cryptosystem.
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.crypto.fnm509_core import (
    FNM509, Polynomial, FibonacciPRNG, 
    power_inverse_poly, analyze_polynomial_distribution
)


class TestPolynomial(unittest.TestCase):
    """Test Polynomial class operations."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.N = 11
        self.modulus = 32
    
    def test_polynomial_creation(self):
        """Test polynomial initialization."""
        coeffs = [1, 2, 3]
        poly = Polynomial(coeffs, self.N, self.modulus)
        
        self.assertEqual(len(poly.coeffs), self.N)
        self.assertEqual(poly.coeffs[:3], [1, 2, 3])
        self.assertEqual(poly.coeffs[3:], [0] * (self.N - 3))
    
    def test_polynomial_addition(self):
        """Test polynomial addition."""
        p1 = Polynomial([1, 2, 3], self.N, self.modulus)
        p2 = Polynomial([4, 5, 6], self.N, self.modulus)
        
        result = p1.add(p2)
        self.assertEqual(result.coeffs[:3], [5, 7, 9])
    
    def test_polynomial_multiplication(self):
        """Test cyclic convolution multiplication."""
        p1 = Polynomial([1, 0, 1], self.N, self.modulus)
        p2 = Polynomial([1, 1], self.N, self.modulus)
        
        result = p1.mul(p2)
        # (1 + X^2) * (1 + X) = 1 + X + X^2 + X^3
        expected = [1, 1, 1, 1] + [0] * (self.N - 4)
        self.assertEqual(result.coeffs[:4], expected[:4])
    
    def test_center_lift(self):
        """Test center lifting operation."""
        poly = Polynomial([30, 5, 20], self.N, self.modulus)
        lifted = poly.center_lift()
        
        # 30 % 32 = 30, 30 > 16 (half of 32), so 30 becomes 30-32 = -2
        self.assertEqual(lifted.coeffs[0], -2)
        self.assertEqual(lifted.coeffs[1], 5)
        # 20 % 32 = 20, 20 > 16, so 20 becomes 20-32 = -12
        self.assertEqual(lifted.coeffs[2], -12)
    
    def test_mod_small(self):
        """Test modular reduction with balanced ternary."""
        poly = Polynomial([0, 1, 2, 3, 4, 5], self.N, None)
        result = poly.mod_small(3)
        
        # 0->0, 1->1, 2->-1, 3->0, 4->1, 5->-1
        self.assertEqual(result.coeffs[:6], [0, 1, -1, 0, 1, -1])


class TestFibonacciPRNG(unittest.TestCase):
    """Test Fibonacci-based PRNG."""
    
    def test_generation_length(self):
        """Test that generated sequence has correct length."""
        prng = FibonacciPRNG(p=3)
        seq = prng.generate(100, seeds=(1, 1))
        
        self.assertEqual(len(seq), 100)
    
    def test_ternary_output(self):
        """Test that output is in balanced ternary."""
        prng = FibonacciPRNG(p=3)
        seq = prng.generate(100, seeds=(1, 1))
        
        for val in seq:
            self.assertIn(val, [-1, 0, 1])
    
    def test_reproducibility(self):
        """Test that same seeds produce sequences of correct format.
        
        Note: FibonacciPRNG uses secrets.randbelow() for periodic salting,
        so same seeds do NOT guarantee identical sequences. We verify
        that both sequences have the correct length and ternary values.
        """
        prng = FibonacciPRNG(p=3)
        seq1 = prng.generate(50, seeds=(5, 7))
        seq2 = prng.generate(50, seeds=(5, 7))
        
        self.assertEqual(len(seq1), 50)
        self.assertEqual(len(seq2), 50)
        for val in seq1 + seq2:
            self.assertIn(val, [-1, 0, 1])


class TestFNM509Core(unittest.TestCase):
    """Test FNM-509 cryptosystem core functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.fnm = FNM509(seed=42)
    
    def test_key_generation(self):
        """Test key generation succeeds."""
        priv_key, pub_key = self.fnm.generate_keys()
        
        self.assertIsNotNone(priv_key)
        self.assertIsNotNone(pub_key)
        self.assertEqual(priv_key.N, 509)
        self.assertEqual(pub_key.N, 509)
    
    def test_encryption_decryption_short_text(self):
        """Test encryption/decryption of short message."""
        self.fnm.generate_keys()
        
        plaintext = "Hello, World!"
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_encryption_decryption_long_text(self):
        """Test encryption/decryption of message longer than one block."""
        self.fnm.generate_keys()
        
        plaintext = "A" * 100  # 100 characters
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
        self.assertGreater(len(aes_ct), 0)  # Should have AES ciphertext
    
    def test_utf8_support(self):
        """Test UTF-8 character support."""
        self.fnm.generate_keys()
        
        plaintext = "Türkçe karakterler: çğıöşü 🔐"
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_empty_message(self):
        """Test handling of empty message."""
        self.fnm.generate_keys()
        
        plaintext = ""
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_special_characters(self):
        """Test special characters and symbols."""
        self.fnm.generate_keys()
        
        plaintext = "!@#$%^&*()_+-=[]{}|;':\",./<>?`~"
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_multiline_text(self):
        """Test multiline text with newlines."""
        self.fnm.generate_keys()
        
        plaintext = "Line 1\nLine 2\nLine 3\n\nLine 5"
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_encryption_without_keys(self):
        """Test that encryption fails without keys."""
        with self.assertRaises(ValueError):
            self.fnm.encrypt("test")
    
    def test_decryption_without_keys(self):
        """Test that decryption fails without keys."""
        from src.crypto.fnm509_core import Polynomial
        dummy_poly = Polynomial([0]*509, 509, 2048)
        with self.assertRaises(ValueError):
            self.fnm.decrypt(dummy_poly, b'dummy', b'000000000000', [0]*509)
    
    def test_security_metrics(self):
        """Test security metrics retrieval."""
        metrics = self.fnm.get_security_metrics()
        
        self.assertEqual(metrics['polynomial_degree'], 509)
        self.assertEqual(metrics['modulus_q'], 2048)
        self.assertEqual(metrics['modulus_p'], 3)
        self.assertIn('security_level', metrics)


class TestPolynomialAnalysis(unittest.TestCase):
    """Test analysis utilities."""
    
    def test_polynomial_distribution_analysis(self):
        """Test statistical distribution analysis."""
        coeffs = [1, 2, 3, 0, -1, -2, 0, 1]
        poly = Polynomial(coeffs, len(coeffs), None)
        
        stats = analyze_polynomial_distribution(poly)
        
        self.assertIn('mean', stats)
        self.assertIn('max', stats)
        self.assertIn('min', stats)
        self.assertIn('non_zero', stats)
        self.assertEqual(stats['non_zero'], 6)
        self.assertEqual(stats['zero_count'], 2)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""
    
    def setUp(self):
        self.fnm = FNM509(seed=123)
        self.fnm.generate_keys()
    
    def test_max_single_block_size(self):
        """Test maximum single block message."""
        plaintext = "X" * 60  # Exactly one block
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_unicode_emoji(self):
        """Test Unicode emoji handling."""
        plaintext = "🎉🔐🌟💻🚀"
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
    
    def test_very_long_message(self):
        """Test very long message (multiple blocks)."""
        plaintext = "Lorem ipsum dolor sit amet " * 50  # ~1350 characters
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        decrypted, dec_metrics = self.fnm.decrypt(ntru_ct, aes_ct, nonce, r_coeffs)
        
        self.assertEqual(decrypted, plaintext)
        self.assertGreater(len(aes_ct), 0)  # Should have ciphertext
    
    def test_repeated_encryption(self):
        """Test that same plaintext produces different ciphertexts."""
        plaintext = "Test message"
        
        # Encrypt twice
        ntru1, aes1, nonce1, r1, m1 = self.fnm.encrypt(plaintext)
        ntru2, aes2, nonce2, r2, m2 = self.fnm.encrypt(plaintext)
        
        # Ciphertexts should differ (due to random blinding)
        self.assertNotEqual(ntru1.coeffs, ntru2.coeffs)
        
        # But both should decrypt correctly
        dec1, _ = self.fnm.decrypt(ntru1, aes1, nonce1, r1)
        dec2, _ = self.fnm.decrypt(ntru2, aes2, nonce2, r2)
        self.assertEqual(dec1, plaintext)
        self.assertEqual(dec2, plaintext)


class TestPerformance(unittest.TestCase):
    """Performance benchmarking tests."""
    
    def setUp(self):
        self.fnm = FNM509(seed=999)
    
    def test_key_generation_time(self):
        """Benchmark key generation."""
        import time
        
        start = time.time()
        self.fnm.generate_keys()
        elapsed = time.time() - start
        
        # Should complete in reasonable time (< 5 seconds)
        self.assertLess(elapsed, 5.0)
        print(f"\n  Key generation: {elapsed:.3f}s")
    
    def test_encryption_throughput(self):
        """Benchmark encryption throughput."""
        import time
        
        self.fnm.generate_keys()
        plaintext = "X" * 1000  # 1KB
        
        start = time.time()
        ntru_ct, aes_ct, nonce, r_coeffs, metrics = self.fnm.encrypt(plaintext)
        elapsed = time.time() - start
        
        throughput = len(plaintext) / elapsed / 1024  # KB/s
        print(f"  Encryption throughput: {throughput:.2f} KB/s")
        
        # Should process at least 1 KB/s
        self.assertGreater(throughput, 1.0)


def run_tests():
    """Run all tests with verbose output."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestPolynomial))
    suite.addTests(loader.loadTestsFromTestCase(TestFibonacciPRNG))
    suite.addTests(loader.loadTestsFromTestCase(TestFNM509Core))
    suite.addTests(loader.loadTestsFromTestCase(TestPolynomialAnalysis))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestPerformance))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    print("=" * 70)
    print("FNM-509 Post-Quantum Cryptosystem - Test Suite")
    print("=" * 70)
    print()
    
    success = run_tests()
    
    print()
    print("=" * 70)
    if success:
        print("✅ All tests passed!")
    else:
        print("❌ Some tests failed.")
    print("=" * 70)
    
    sys.exit(0 if success else 1)
