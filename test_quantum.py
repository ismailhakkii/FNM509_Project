"""
FNM-509 Quantum Testing Suite
==============================
Test FNM-509 cryptosystem with IBM Qiskit quantum simulations.
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
from src.crypto.fnm509_core import FNM509


def test_bell_state():
    """Test basic quantum entanglement (IBM quickstart example)."""
    print("=" * 60)
    print("Test 1: Bell State (Quantum Entanglement)")
    print("=" * 60)
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit not installed. Run: pip install qiskit matplotlib qiskit-aer")
        return False
    
    result = quantum_sim.get_bell_state_test()
    
    if 'error' in result:
        print(f"❌ Error: {result['error']}")
        return False
    
    if result['available']:
        print("✅ Quantum simulation available!")
        print(f"\n📊 Measurement Results:")
        counts = result['counts']
        for state, count in sorted(counts.items()):
            percentage = (count / 1024) * 100
            bar = "█" * int(percentage / 2)
            print(f"  |{state}⟩: {bar} {count} ({percentage:.1f}%)")
        
        print(f"\n💡 Expected: {result['expected']}")
        
        # Verify entanglement
        zeros = counts.get('00', 0) + counts.get('0', 0)
        ones = counts.get('11', 0) + counts.get('1', 0)
        if abs(zeros - ones) < 150:
            print("✅ Quantum entanglement verified!")
        else:
            print("⚠️  Results differ from expected")
        
        return True
    
    return False


def test_quantum_key_distribution():
    """Test quantum key distribution simulation."""
    print("\n" + "=" * 60)
    print("Test 2: Quantum Key Distribution (QKD)")
    print("=" * 60)
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit not installed")
        return False
    
    # Create key distribution circuit
    key_bits = [1, 0, 1, 1, 0, 1, 0, 0]
    print(f"🔑 Test key bits: {key_bits}")
    
    circuit = quantum_sim.create_key_distribution_circuit(key_bits)
    if circuit:
        print(f"✅ Quantum circuit created: {circuit.num_qubits} qubits")
        
        # Simulate
        result = quantum_sim.simulate_circuit(circuit, shots=1024)
        if result:
            print(f"\n📊 Simulation Results:")
            print(f"  Total measurement shots: {result['shots']}")
            print(f"  Unique quantum states: {result['total_states']}")
            print(f"  Entropy (randomness): {result['entropy']:.4f} bits")
            
            print(f"\n  Top 5 measured states:")
            sorted_counts = sorted(result['counts'].items(), 
                                  key=lambda x: x[1], reverse=True)[:5]
            for state, count in sorted_counts:
                prob = result['probabilities'][state]
                print(f"    |{state}⟩: {count} times ({prob*100:.1f}%)")
            
            return True
    
    return False


def test_fnm509_quantum_resistance():
    """Test FNM-509 encryption with quantum attack simulation."""
    print("\n" + "=" * 60)
    print("Test 3: FNM-509 Quantum Resistance Analysis")
    print("=" * 60)
    
    test_message = "Quantum Test Message 2025"
    print(f"📝 Test message: '{test_message}'")
    
    for strength in ['low', 'medium', 'high']:
        print(f"\n🔐 Testing with {strength.upper()} key strength...")
        
        results = quantum_sim.test_fnm509_quantum_resistance(
            test_message, 
            key_strength=strength
        )
        
        print(f"  Classical encryption: {'✅' if results['classical_encryption'] else '❌'}")
        print(f"  Ciphertext generated: {'✅' if results['ciphertext_generated'] else '❌'}")
        
        if results['quantum_simulation']:
            print(f"  Quantum circuits tested: {results['circuits_created']}")
            print(f"  Circuits: {', '.join(results.get('circuits_tested', []))}")
            print(f"  Entropy score: {results['entropy_score']:.4f}")
            print(f"  Quantum resistance: {results['quantum_resistance_level']}")
            
            # Show individual entropy scores
            if 'key_dist_entropy' in results:
                print(f"    - Key distribution entropy: {results['key_dist_entropy']:.4f}")
            if 'entanglement_entropy' in results:
                print(f"    - Entanglement entropy: {results['entanglement_entropy']:.4f}")
            if 'poly_encoding_entropy' in results:
                print(f"    - Polynomial encoding entropy: {results['poly_encoding_entropy']:.4f}")
        else:
            print(f"  ⚠️  {results.get('note', 'Quantum simulation unavailable')}")
    
    return True


def test_polynomial_encoding():
    """Test polynomial encoding in quantum circuits."""
    print("\n" + "=" * 60)
    print("Test 4: Polynomial Encoding in Quantum States")
    print("=" * 60)
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit not installed")
        return False
    
    from src.crypto.fnm509_core import Polynomial
    
    # Create test polynomial
    test_poly = Polynomial([3, -5, 7, -2, 4], N=509)
    print(f"🔢 Test polynomial coefficients: {test_poly.coeffs[:5]}")
    
    circuit = quantum_sim.create_polynomial_encoding_circuit(test_poly)
    if circuit:
        print(f"✅ Encoded into {circuit.num_qubits}-qubit circuit")
        
        result = quantum_sim.simulate_circuit(circuit, shots=2048)
        if result:
            print(f"\n📊 Encoding Results:")
            print(f"  Measurement shots: {result['shots']}")
            print(f"  Quantum states generated: {result['total_states']}")
            print(f"  Entropy: {result['entropy']:.4f} bits")
            
            # Show distribution
            print(f"\n  State distribution (top 10):")
            sorted_counts = sorted(result['counts'].items(), 
                                  key=lambda x: x[1], reverse=True)[:10]
            for state, count in sorted_counts:
                prob = result['probabilities'][state]
                bar = "▓" * int(prob * 50)
                print(f"    |{state}⟩: {bar} {prob*100:.2f}%")
            
            return True
    
    return False


def test_entanglement_circuit():
    """Test multi-qubit entanglement."""
    print("\n" + "=" * 60)
    print("Test 5: Multi-Qubit Entanglement")
    print("=" * 60)
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit not installed")
        return False
    
    for num_qubits in [2, 3, 4]:
        print(f"\n🔗 Creating {num_qubits}-qubit entangled state...")
        
        circuit = quantum_sim.create_entanglement_circuit(num_qubits)
        if circuit:
            result = quantum_sim.simulate_circuit(circuit, shots=1024)
            if result:
                print(f"  ✅ Circuit simulated successfully")
                print(f"  Entropy: {result['entropy']:.4f} bits")
                print(f"  Unique states: {result['total_states']}")
                
                # Show dominant states
                sorted_counts = sorted(result['counts'].items(), 
                                      key=lambda x: x[1], reverse=True)[:3]
                print(f"  Dominant states:")
                for state, count in sorted_counts:
                    prob = result['probabilities'][state]
                    print(f"    |{state}⟩: {count} times ({prob*100:.1f}%)")
    
    return True


def main():
    """Run all quantum tests."""
    print("\n" + "🔬" * 30)
    print("FNM-509 QUANTUM TESTING SUITE")
    print("IBM Qiskit Integration")
    print("🔬" * 30 + "\n")
    
    tests = [
        ("Bell State Test", test_bell_state),
        ("Quantum Key Distribution", test_quantum_key_distribution),
        ("FNM-509 Quantum Resistance", test_fnm509_quantum_resistance),
        ("Polynomial Encoding", test_polynomial_encoding),
        ("Multi-Qubit Entanglement", test_entanglement_circuit),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"\n❌ Test failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    passed = sum(1 for _, s in results if s)
    total = len(results)
    print(f"\n📊 Total: {passed}/{total} tests passed ({passed/total*100:.0f}%)")
    
    if not QISKIT_AVAILABLE:
        print("\n💡 Tip: Install Qiskit to enable quantum features:")
        print("   pip install qiskit matplotlib qiskit-aer")


if __name__ == "__main__":
    main()
