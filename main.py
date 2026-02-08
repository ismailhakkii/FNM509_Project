"""
FNM-509 Quick Launcher
======================
Easy launcher script for all FNM-509 applications.
"""

import sys
import os

def print_banner():
    """Print application banner."""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║         🌌 FNM-509 Post-Quantum Cryptosystem v3.0 🌌              ║
║                                                                   ║
║         Hybrid Encryption: NTRU + AES-256-GCM                     ║
║           Security Level: 256-bit | Post-Quantum                  ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
""")

def main_menu():
    """Display main menu and handle user selection."""
    print_banner()
    
    print("\n" + "=" * 70)
    print("  Lütfen bir seçenek seçin:")
    print("=" * 70)
    print()
    print("  1. 🎨 3D GUI Uygulamasını Başlat")
    print("  2. 🧪 Demo Uygulamasını Çalıştır")
    print("  3. ✅ Test Suite'i Çalıştır")
    print("  4. 📚 Dokümantasyonu Aç")
    print("  5. 🔧 Sistem Kontrolü")
    print("  6. ❌ Çıkış")
    print()
    
    while True:
        try:
            choice = input("Seçiminiz (1-6): ").strip()
            
            if choice == "1":
                launch_gui()
                break
            elif choice == "2":
                launch_demo()
                break
            elif choice == "3":
                run_tests()
                break
            elif choice == "4":
                open_docs()
                break
            elif choice == "5":
                system_check()
                break
            elif choice == "6":
                print("\n👋 Güle güle!")
                sys.exit(0)
            else:
                print("❌ Geçersiz seçim. Lütfen 1-6 arası bir sayı girin.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Güle güle!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Hata: {e}")


def launch_gui():
    """Launch the 3D GUI application."""
    print("\n🎨 3D GUI uygulaması başlatılıyor...")
    print("Pencere açılmazsa, terminal çıktılarını kontrol edin.\n")
    
    try:
        import tkinter as tk
        from src.gui.quantum_gui import FNM509QuantumGUI
        
        root = tk.Tk()
        app = FNM509QuantumGUI(root)
        root.mainloop()
    
    except ImportError as e:
        print(f"❌ Import hatası: {e}")
        print("\n💡 İpucu:")
        print("  - tkinter yüklü mü kontrol edin")
        print("  - Linux: sudo apt-get install python3-tk")
        sys.exit(1)
    
    except Exception as e:
        print(f"❌ GUI başlatma hatası: {e}")
        sys.exit(1)


def launch_demo():
    """Launch the demo application."""
    print("\n🧪 Demo uygulaması başlatılıyor...\n")
    
    try:
        os.system(f"{sys.executable} examples/demo.py")
    except Exception as e:
        print(f"❌ Demo başlatma hatası: {e}")
        sys.exit(1)


def run_tests():
    """Run the test suite."""
    print("\n✅ Test suite çalıştırılıyor...\n")
    
    try:
        os.system(f"{sys.executable} tests/test_fnm509.py")
    except Exception as e:
        print(f"❌ Test çalıştırma hatası: {e}")
        sys.exit(1)
    
    input("\nDevam etmek için Enter'a basın...")


def open_docs():
    """Open documentation."""
    print("\n📚 Dokümantasyon")
    print("=" * 70)
    print()
    print("Mevcut dokümantasyon:")
    print("  1. README.md - Genel bakış ve hızlı başlangıç")
    print("  2. TECHNICAL_REPORT.md - Teknik detaylar ve analiz")
    print("  3. USER_GUIDE.md - Kullanım klavuzu")
    print()
    
    docs = {
        "1": "README.md",
        "2": "docs/TECHNICAL_REPORT.md",
        "3": "docs/USER_GUIDE.md"
    }
    
    choice = input("Açmak istediğiniz doküman (1-3) veya Enter ile geri: ").strip()
    
    if choice in docs:
        filepath = docs[choice]
        if os.path.exists(filepath):
            print(f"\n📖 {filepath} açılıyor...")
            
            # Platform-specific open command
            if sys.platform == "win32":
                os.system(f"start {filepath}")
            elif sys.platform == "darwin":
                os.system(f"open {filepath}")
            else:
                os.system(f"xdg-open {filepath}")
        else:
            print(f"❌ Dosya bulunamadı: {filepath}")
    
    input("\nDevam etmek için Enter'a basın...")


def system_check():
    """Perform system compatibility check."""
    print("\n🔧 Sistem Kontrolü")
    print("=" * 70)
    print()
    
    # Python version
    print(f"Python Versiyonu: {sys.version}")
    if sys.version_info >= (3, 8):
        print("  ✅ Python 3.8+ gereksinimi karşılanıyor")
    else:
        print("  ❌ Python 3.8 veya üzeri gerekli!")
    print()
    
    # tkinter check
    print("tkinter Kontrolü:")
    try:
        import tkinter as tk
        print("  ✅ tkinter yüklü")
        root = tk.Tk()
        root.withdraw()
        root.destroy()
        print("  ✅ tkinter çalışıyor")
    except ImportError:
        print("  ❌ tkinter yüklü değil")
        print("     Linux: sudo apt-get install python3-tk")
    except Exception as e:
        print(f"  ⚠️ tkinter hatası: {e}")
    print()
    
    # Module imports
    print("Modül Kontrolü:")
    modules = [
        ("src.crypto.fnm509_core", "FNM509 çekirdek"),
        ("src.gui.quantum_gui", "GUI modülü"),
        ("src.gui.visualization", "Görselleştirme")
    ]
    
    for module_name, description in modules:
        try:
            __import__(module_name)
            print(f"  ✅ {description}")
        except ImportError as e:
            print(f"  ❌ {description}: {e}")
    print()
    
    # File structure
    print("Dosya Yapısı Kontrolü:")
    required_files = [
        "src/crypto/fnm509_core.py",
        "src/gui/quantum_gui.py",
        "src/gui/visualization.py",
        "tests/test_fnm509.py",
        "examples/demo.py",
        "README.md"
    ]
    
    all_ok = True
    for filepath in required_files:
        if os.path.exists(filepath):
            print(f"  ✅ {filepath}")
        else:
            print(f"  ❌ {filepath} eksik!")
            all_ok = False
    print()
    
    # Quick functionality test
    print("Hızlı Fonksiyonellik Testi:")
    try:
        from src.crypto.fnm509_core import FNM509
        
        fnm = FNM509(seed=42)
        priv, pub = fnm.generate_keys()
        
        test_msg = "Test 🔐"
        ct = fnm.encrypt(test_msg)
        dec = fnm.decrypt(ct)
        
        if dec == test_msg:
            print("  ✅ Şifreleme/deşifreleme çalışıyor")
        else:
            print("  ❌ Deşifreleme hatası")
    except Exception as e:
        print(f"  ❌ Fonksiyonellik testi başarısız: {e}")
    print()
    
    # Summary
    print("=" * 70)
    if all_ok:
        print("✅ Sistem kontrolü tamamlandı. Tüm bileşenler hazır!")
    else:
        print("⚠️ Bazı sorunlar tespit edildi. Lütfen eksik dosyaları kontrol edin.")
    print("=" * 70)
    
    input("\nDevam etmek için Enter'a basın...")


if __name__ == "__main__":
    try:
        # Change to project root directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)
        
        # Add src to path
        sys.path.insert(0, script_dir)
        
        main_menu()
    
    except KeyboardInterrupt:
        print("\n\n👋 Güle güle!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
