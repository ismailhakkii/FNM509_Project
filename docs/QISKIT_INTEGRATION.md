# IBM Qiskit Entegrasyonu - Kurulum ve Kullanım

## 🎯 Genel Bakış

FNM-509 projesi artık IBM Qiskit ile entegre! Quantum circuit simülasyonları, quantum key distribution testleri ve FNM-509 şifreleme algoritmasının quantum dayanıklılık analizini yapabilirsiniz.

## 📦 Kurulum

### Adım 1: Gerekli Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

Veya manuel olarak:

```bash
pip install qiskit matplotlib qiskit-aer
```

### Adım 2: Kurulumu Doğrulayın

```bash
python demo_qiskit.py
```

Bu komut:
- ✅ Qiskit kurulumunu kontrol eder
- ✅ Modülleri yükler
- ✅ Hızlı bir Bell state testi çalıştırır

## 🚀 Kullanım

### 1. GUI ile Kullanım (Önerilen)

```bash
python main.py
```

veya

```bash
python src/gui/quantum_gui.py
```

GUI'de **"🔬 Quantum Tests"** sekmesine gidin.

#### Mevcut Testler:

1. **🔬 Bell State Test**
   - IBM quickstart örneği
   - 2-qubit entanglement
   - Expected output: 50/50 split between |00⟩ and |11⟩

2. **🔑 Key Distribution**
   - Quantum key distribution simülasyonu
   - 8-qubit circuit
   - Entropy analizi

3. **📊 Polynomial Encoding**
   - FNM-509 polynomial coefficients'ı quantum state'lere encode eder
   - 5-qubit circuit
   - State distribution analizi

4. **🔐 FNM509 Quantum Test**
   - Tam quantum dayanıklılık analizi
   - Low, Medium, High key strength testleri
   - Multiple quantum circuits
   - Entropy scoring

5. **⚛️ Multi-Qubit Entanglement**
   - 2, 3, 4-qubit entanglement testleri
   - GHZ state generation
   - State probability analysis

6. **📈 Visualize Circuit**
   - Son çalıştırılan circuit'in görselleştirilmesi
   - Histogram of measurement results
   - Popup windows

7. **🚀 Run All Tests**
   - Tüm testleri sırayla çalıştırır
   - Comprehensive output

### 2. Komut Satırı Testleri

```bash
python test_quantum.py
```

Tüm quantum testlerini çalıştırır ve detaylı raporlama yapar.

## 📊 Test Çıktıları

### Bell State Test Örneği:
```
🔬 BELL STATE TEST - IBM Quickstart
============================================================
✅ Quantum simulation available!

📊 Circuit:
        ┌───┐     ┌─┐   
   q_0: ┤ H ├──■──┤M├───
        └───┘┌─┴─┐└╥┘┌─┐
   q_1: ─────┤ X ├─╫─┤M├
             └───┘ ║ └╥┘
meas: 2/═══════════╩══╩═

📊 Measurement Results (1024 shots):
  |00⟩: ████████████████████ 505 ( 49.3%)
  |11⟩: ████████████████████ 519 ( 50.7%)

💡 Expected: Near 50/50 split between 00 and 11
✅ Bell state entanglement verified!
```

### FNM509 Quantum Resistance Örneği:
```
🔐 FNM509 QUANTUM RESISTANCE ANALYSIS
============================================================
📝 Test message: 'Quantum Security Test 2025'

🔐 Testing with MEDIUM key strength...
  Classical encryption: ✅
  Ciphertext generated: ✅
  Quantum circuits tested: 3
  Circuits: key_distribution, entanglement, polynomial_encoding
  Overall entropy: 0.9234
  Quantum resistance: High
    • Key distribution: 0.9156
    • Entanglement: 0.9421
    • Polynomial encoding: 0.9125
```

## 🎨 Görselleştirme Özellikleri

### Circuit Diagram
- Quantum circuit yapısını gösterir
- Gate-level visualization
- Measurement operations

### Histogram
- Ölçüm sonuçlarının dağılımı
- Bar chart format
- Probability percentages

**Not:** Görselleştirme için `pillow` gereklidir:
```bash
pip install pillow
```

## 🔬 Quantum Simulator Özellikleri

### `quantum_simulator.py` Modülü

#### Ana Sınıf: `QuantumFNM509Simulator`

**Metodlar:**

1. `create_entanglement_circuit(num_qubits)` - Entanglement circuit oluşturur
2. `create_key_distribution_circuit(key_bits)` - QKD simülasyonu
3. `create_polynomial_encoding_circuit(poly)` - Polynomial encoding
4. `simulate_circuit(circuit, shots)` - Circuit simülasyonu çalıştırır
5. `visualize_circuit(circuit)` - Circuit diagram oluşturur
6. `visualize_results(counts)` - Results histogram
7. `test_fnm509_quantum_resistance(message, key_strength)` - Full test suite
8. `get_bell_state_test()` - Quick Bell state test

## 📈 Performans Metrikleri

Her test için aşağıdaki metrikler hesaplanır:

- **Entropy Score**: Quantum randomness measure (0-1 range, higher is better)
- **State Count**: Unique quantum states generated
- **Probability Distribution**: State occurrence percentages
- **Quantum Resistance Level**: Low / Medium / High

## 🐛 Sorun Giderme

### "Qiskit not installed" hatası:
```bash
pip install qiskit matplotlib qiskit-aer
```

### "PIL not installed" uyarısı (görseller için):
```bash
pip install pillow
```

### Import hataları:
Proje kök dizininden çalıştırın:
```bash
cd C:/FNM509_Project
python main.py
```

### Qiskit versiyonu çok eski:
```bash
pip install --upgrade qiskit qiskit-aer
```

Minimum versiyon: qiskit>=1.0.0

## 📚 Ek Kaynaklar

- [IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs)
- [Qiskit Tutorials](https://qiskit.org/documentation/tutorials.html)
- [FNM-509 Technical Report](docs/TECHNICAL_REPORT.md)

## 🎯 Sonraki Adımlar

1. ✅ Qiskit kurulumu
2. ✅ GUI üzerinden testleri çalıştırın
3. 📊 Sonuçları analiz edin
4. 🔬 Kendi quantum circuit'lerinizi oluşturun
5. 📈 Rapor oluşturun

---

**Not:** Bu versiyon sadece local quantum simülasyonları yapar. Gerçek IBM Quantum hardware kullanımı için IBM Quantum hesabı ve API key gereklidir.
