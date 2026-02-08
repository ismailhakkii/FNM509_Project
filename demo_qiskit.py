"""
FNM-509 Qiskit Integration Demo
================================
Quick demo to verify Qiskit installation and FNM-509 integration.
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def check_qiskit():
    """Check if Qiskit is installed."""
    try:
        import qiskit
        print(f"✅ Qiskit version: {qiskit.__version__}")
        return True
    except ImportError:
        print("❌ Qiskit not installed!")
        print("   Install with: pip install qiskit matplotlib qiskit-aer")
        return False

def check_modules():
    """Check if all required modules exist."""
    print("\n📦 Checking modules...")
    
    try:
        from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
        print("✅ quantum_simulator module loaded")
        print(f"   Qiskit available: {QISKIT_AVAILABLE}")
        return True
    except ImportError as e:
        print(f"❌ Failed to import quantum_simulator: {e}")
        return False

def run_quick_test():
    """Run a quick Bell state test."""
    print("\n" + "="*60)
    print("🔬 QUICK BELL STATE TEST")
    print("="*60)
    
    from src.crypto.quantum_simulator import quantum_sim, QISKIT_AVAILABLE
    
    if not QISKIT_AVAILABLE:
        print("❌ Qiskit not available, skipping test")
        return False
    
    result = quantum_sim.get_bell_state_test()
    
    if 'error' in result:
        print(f"❌ Error: {result['error']}")
        return False
    
    print("✅ Bell state test successful!")
    print(f"\nMeasurement results:")
    for state, count in sorted(result['counts'].items()):
        print(f"  |{state}⟩: {count} times")
    
    return True

def main():
    print("🚀 FNM-509 Qiskit Integration Check")
    print("="*60)
    
    # Step 1: Check Qiskit
    qiskit_ok = check_qiskit()
    
    # Step 2: Check modules
    modules_ok = check_modules()
    
    if qiskit_ok and modules_ok:
        # Step 3: Run quick test
        test_ok = run_quick_test()
        
        if test_ok:
            print("\n" + "="*60)
            print("✅ ALL CHECKS PASSED!")
            print("="*60)
            print("\n💡 Next steps:")
            print("   1. Run GUI: python main.py")
            print("   2. Or run full tests: python test_quantum.py")
        else:
            print("\n⚠️  Basic checks passed but test failed")
    else:
        print("\n" + "="*60)
        print("❌ SETUP INCOMPLETE")
        print("="*60)
        print("\n📝 Installation steps:")
        print("   1. pip install -r requirements.txt")
        print("   2. Or: pip install qiskit matplotlib qiskit-aer")

if __name__ == "__main__":
    main()
