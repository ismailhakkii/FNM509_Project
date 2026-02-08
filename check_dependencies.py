"""
FNM-509 Dependency Checker
Quick installation verification script
"""

import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.8+"""
    print("=" * 60)
    print("PYTHON VERSION CHECK")
    print("=" * 60)
    
    version = sys.version_info
    print(f"Current Python: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ FAILED: Python 3.8+ required!")
        print("   Download: https://www.python.org/downloads/")
        return False
    
    print("✅ PASSED: Python version is compatible\n")
    return True

def check_module(module_name, package_name=None, import_test=None):
    """Check if a module is installed"""
    if package_name is None:
        package_name = module_name
    
    try:
        if import_test:
            exec(import_test)
        else:
            __import__(module_name)
        print(f"✅ {package_name:20s} - Installed")
        return True
    except ImportError:
        print(f"❌ {package_name:20s} - NOT FOUND")
        return False

def check_dependencies():
    """Check all required dependencies"""
    print("=" * 60)
    print("DEPENDENCY CHECK")
    print("=" * 60)
    
    results = {}
    
    # External dependencies
    print("\n📦 External Packages:")
    results['cryptography'] = check_module('cryptography')
    
    # Standard library (should always be present)
    print("\n📚 Standard Library Modules:")
    results['tkinter'] = check_module('tkinter', import_test="import tkinter as tk")
    results['secrets'] = check_module('secrets')
    results['hashlib'] = check_module('hashlib')
    results['math'] = check_module('math')
    results['random'] = check_module('random')
    results['time'] = check_module('time')
    results['sys'] = check_module('sys')
    results['os'] = check_module('os')
    results['typing'] = check_module('typing')
    results['unittest'] = check_module('unittest')
    
    print("\n" + "=" * 60)
    return results

def install_missing():
    """Offer to install missing packages"""
    print("\n" + "=" * 60)
    print("INSTALLATION")
    print("=" * 60)
    
    response = input("\nDo you want to install missing packages? (y/n): ")
    
    if response.lower() == 'y':
        print("\nInstalling dependencies...")
        try:
            subprocess.check_call([
                sys.executable, 
                "-m", 
                "pip", 
                "install", 
                "-r", 
                "requirements.txt"
            ])
            print("\n✅ Installation complete!")
            return True
        except subprocess.CalledProcessError as e:
            print(f"\n❌ Installation failed: {e}")
            return False
    else:
        print("\nSkipping installation.")
        return False

def test_import():
    """Test importing FNM509 core modules"""
    print("\n" + "=" * 60)
    print("MODULE IMPORT TEST")
    print("=" * 60)
    
    try:
        sys.path.insert(0, '.')
        from src.crypto.fnm509_core import FNM509, Polynomial
        print("✅ FNM509 core modules - OK")
        
        from src.gui.quantum_gui import FNM509QuantumGUI
        print("✅ GUI modules - OK")
        
        print("\n✅ All modules imported successfully!")
        return True
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        print("\nMake sure you're in the project root directory:")
        print("  cd C:\\FNM509_Project")
        return False

def run_quick_test():
    """Run a quick encryption/decryption test"""
    print("\n" + "=" * 60)
    print("QUICK FUNCTIONALITY TEST")
    print("=" * 60)
    
    try:
        sys.path.insert(0, '.')
        from src.crypto.fnm509_core import FNM509
        
        print("\nInitializing FNM-509...")
        fnm = FNM509()
        
        print("Generating keys...")
        fnm.generate_keys()
        
        msg = "Test 🔐"
        print(f"Encrypting: '{msg}'")
        ntru_ct, aes_ct, nonce, ephemeral = fnm.encrypt(msg)
        
        print("Decrypting...")
        decrypted = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
        
        if decrypted == msg:
            print(f"✅ SUCCESS: '{decrypted}' matches original!")
            return True
        else:
            print(f"❌ FAILED: Got '{decrypted}' instead of '{msg}'")
            return False
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main checker function"""
    print("\n" + "╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "FNM-509 INSTALLATION CHECKER" + " " * 20 + "║")
    print("╚" + "═" * 58 + "╝\n")
    
    # Step 1: Python version
    if not check_python_version():
        sys.exit(1)
    
    # Step 2: Dependencies
    results = check_dependencies()
    
    missing = [pkg for pkg, status in results.items() if not status]
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        
        if 'cryptography' in missing:
            if install_missing():
                # Re-check after installation
                print("\nRe-checking dependencies...")
                results = check_dependencies()
    
    # Step 3: Import test
    if not test_import():
        print("\n❌ Module import failed!")
        print("\nTroubleshooting:")
        print("1. Make sure you're in the project directory")
        print("2. Run: pip install -r requirements.txt")
        print("3. Check KURULUM.md for detailed instructions")
        sys.exit(1)
    
    # Step 4: Quick test
    if not run_quick_test():
        print("\n❌ Functionality test failed!")
        sys.exit(1)
    
    # Final summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("✅ All checks passed!")
    print("✅ FNM-509 is ready to use!")
    print("\nNext steps:")
    print("  • Run GUI: python main.py")
    print("  • Run tests: python test_final.py")
    print("  • View docs: README.md, KURULUM.md")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
