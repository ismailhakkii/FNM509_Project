# 📊 Quantum Test Report Generator - Kullanım Kılavuzu

## 🎯 Genel Bakış

FNM-509 Quantum Test Report Generator, tüm quantum testlerini otomatik olarak çalıştırıp **görsel raporlar**, **grafikler** ve **tablolar** oluşturur.

## ✨ Özellikler

### 📈 Grafikler ve Görselleştirmeler

1. **Entropy Comparison Chart**
   - Tüm testlerin entropy karşılaştırması
   - Yatay bar chart
   - Renk kodlu (Yeşil: High, Turuncu: Medium, Kırmızı: Low)

2. **State Distribution Charts**
   - 4 farklı entanglement testinin pie chart'ları
   - Her quantum state'in yüzde dağılımı
   - 2x2 grid layout

3. **Entanglement Scaling Chart**
   - Qubit sayısı vs unique states
   - Qubit sayısı vs entropy
   - Teorik maximum karşılaştırması

4. **FNM509 Resistance Chart**
   - Key strength (LOW/MEDIUM/HIGH) entropy skorları
   - Test edilen circuit sayıları
   - Side-by-side bar charts

### 📄 Rapor Dosyaları

1. **HTML Report** (`test_report_TIMESTAMP.html`)
   - İnteraktif web sayfası
   - Özet istatistikler (card'lar)
   - Detaylı test tablosu
   - Tüm grafikler gömülü
   - Modern dark theme
   - Responsive design

2. **JSON Data** (`test_results_TIMESTAMP.json`)
   - Ham test verileri
   - Machine-readable format
   - Timestamp bilgisi
   - Özet istatistikler

3. **PNG Charts** (4 adet)
   - Yüksek çözünürlük (300 DPI)
   - Dark theme (#0a0e27 background)
   - Her biri ayrı kullanılabilir

## 🚀 Kullanım

### Basit Kullanım:
```bash
python generate_quantum_report.py
```

Bu komut:
1. ✅ 13 farklı quantum testi çalıştırır
2. ✅ 4 grafik oluşturur
3. ✅ HTML rapor oluşturur
4. ✅ JSON data kaydeder
5. ✅ Otomatik klasör oluşturur (`test_reports/`)

### Çıktılar:

```
test_reports/
├── test_report_20251220_042452.html       # Ana rapor
├── test_results_20251220_042452.json      # Ham data
├── entropy_comparison_20251220_042452.png  # Grafik 1
├── state_distributions_20251220_042452.png # Grafik 2
├── entanglement_scaling_20251220_042452.png # Grafik 3
└── fnm509_resistance_20251220_042452.png   # Grafik 4
```

### HTML Raporunu Açma:

**Windows:**
```bash
Start-Process test_reports/test_report_TIMESTAMP.html
```

**Linux/Mac:**
```bash
xdg-open test_reports/test_report_TIMESTAMP.html  # Linux
open test_reports/test_report_TIMESTAMP.html       # Mac
```

Veya dosyayı direkt tarayıcınıza sürükleyip bırakın.

## 📊 Test Senaryoları

Rapor şu testleri içerir:

### 1. Bell State Test (1 test)
- 2-qubit entanglement
- 1024 shots
- Expected: 50/50 split

### 2. Key Distribution Tests (2 test)
- 8-qubit circuits
- Farklı key bit patterns
- 1024 shots each
- Entropy analysis

### 3. Polynomial Encoding Tests (3 test)
- 5-qubit circuits
- Farklı polynomial coefficients
- 2048 shots each
- Rotation-based encoding

### 4. Multi-Qubit Entanglement Tests (4 test)
- 2, 3, 4, 5 qubit
- GHZ states
- 1024 shots each
- Scaling analysis

### 5. FNM509 Resistance Tests (3 test)
- LOW, MEDIUM, HIGH strengths
- Multiple circuit types
- Comprehensive entropy scoring

**Toplam: 13 test, ~15,000 quantum measurements**

## 📈 Metrikler ve İstatistikler

### Özet Kartlar (Summary Cards):
- **Total Tests**: Çalıştırılan test sayısı
- **Success Rate**: Başarılı/Toplam
- **Avg Entropy**: Ortalama entropy skoru
- **Total Shots**: Toplam measurement sayısı

### Test Tablosu Kolonları:
- **#**: Test numarası
- **Test Name**: Test adı
- **Type**: Test tipi (badge)
- **Qubits**: Qubit sayısı
- **Shots**: Measurement sayısı
- **Entropy**: Entropy skoru (renkli)
- **Status**: Başarı durumu (badge)

### Renk Kodları:
- 🟢 **Yeşil** (Entropy > 0.9): High quality
- 🟠 **Turuncu** (Entropy 0.7-0.9): Medium quality
- 🔴 **Kırmızı** (Entropy < 0.7): Low quality

## 🎨 HTML Rapor Özellikleri

### Design:
- **Dark theme** (#0a0e27 background)
- **Neon accents** (#00ff88, #00d4ff, #ffa500)
- **Glassmorphism** effects
- **Responsive** layout
- **Shadows** and **glows**

### Sections:
1. **Header** - Başlık ve timestamp
2. **Summary Stats** - 4 stat card
3. **Test Results Table** - Detaylı tablo
4. **Visual Analysis** - 4 grafik
5. **Footer** - Meta bilgiler

### Interactive:
- Tabloda hover efektleri
- Badge'ler
- Smooth scrolling
- Print-friendly

## 💾 JSON Data Formatı

```json
{
  "timestamp": "2025-12-20T04:24:52",
  "tests": [
    {
      "name": "Bell State",
      "type": "entanglement",
      "qubits": 2,
      "shots": 1024,
      "counts": {"00": 514, "11": 510},
      "success": true
    },
    ...
  ],
  "summary": {
    "total_tests": 13,
    "successful": 13,
    "total_shots": 14336,
    "avg_entropy": 0.9234
  }
}
```

## 🔧 Özelleştirme

### Output Directory Değiştirme:
```python
reporter = QuantumTestReport(output_dir="my_reports")
reporter.generate_full_report()
```

### Sadece Belirli Grafikleri Oluşturma:
```python
reporter = QuantumTestReport()
reporter.run_all_tests()
reporter.generate_entropy_comparison_chart()
reporter.generate_summary_table()
```

### Programmatik Kullanım:
```python
from generate_quantum_report import QuantumTestReport

reporter = QuantumTestReport()
if reporter.generate_full_report():
    print("Rapor hazır!")
```

## 📸 Örnek Çıktılar

### Entropy Comparison:
```
[Yatay bar chart, 13 test için entropy skorları]
- Bell State: 0.9998
- 2-Qubit Entanglement: 0.9998
- 3-Qubit Entanglement: 0.9981
- 4-Qubit Entanglement: 0.9999
- 5-Qubit Entanglement: 0.9993
- FNM509 (LOW): 0.9234
- ...
```

### State Distributions:
```
[4 adet pie chart, 2x2 grid]
- Bell State: |00⟩ 50%, |11⟩ 50%
- 3-Qubit GHZ: |000⟩ 50%, |111⟩ 50%
- ...
```

### Entanglement Scaling:
```
[2 line chart, side-by-side]
- Left: Unique States vs Qubits (exponential growth)
- Right: Entropy vs Qubits (stability analysis)
```

### FNM509 Resistance:
```
[2 bar charts, side-by-side]
- Left: Entropy scores for LOW/MEDIUM/HIGH
- Right: Circuits tested for each strength
```

## ⚠️ Gereksinimler

```bash
# Python packages
pip install qiskit matplotlib numpy

# Zaten yüklüyse:
pip install -r requirements.txt
```

## 🐛 Sorun Giderme

### "Qiskit not installed":
```bash
pip install qiskit matplotlib qiskit-aer
```

### "Permission denied" (Windows):
- Proje klasörünü administrator olarak aç
- Veya başka bir output_dir kullan

### Grafik gösterilmiyor:
- HTML dosyasının **aynı klasörde** olduğundan emin ol
- Göreli yol kullanılıyor (test_reports/ içinde olmalı)

### JSON parse hatası:
- Dosya tam oluşmamış olabilir
- Script'i tekrar çalıştır

## 💡 İpuçları

1. **Düzenli Raporlar**: Cron job veya Task Scheduler ile otomatik çalıştır
2. **Versiyon Kontrolü**: JSON dosyalarını git'e commit et
3. **Karşılaştırma**: Farklı zamanlardaki raporları karşılaştır
4. **Paylaşım**: HTML raporunu email/Slack ile paylaş
5. **Analiz**: JSON data'yı pandas ile analiz et

## 📚 Ek Özellikler (İsteğe Bağlı)

Report generator'ı genişletmek için:

### PDF Export:
```bash
pip install pdfkit
# HTML'den PDF oluştur
```

### Excel Export:
```bash
pip install openpyxl
# Tabloları Excel'e aktar
```

### Dashboard:
```bash
pip install streamlit
# İnteraktif dashboard oluştur
```

## 🎯 Kullanım Senaryoları

### 1. Performans Tracking:
- Günlük/haftalık rapor oluştur
- Trend analizi yap
- Regresyon tespit et

### 2. Sunum/Demo:
- HTML raporunu projector'a yansıt
- Grafikleri PowerPoint'e ekle
- JSON data'yı tabloya dönüştür

### 3. Araştırma:
- Test sonuçlarını makaleye ekle
- Grafikler yüksek DPI (300)
- Bilimsel format

### 4. CI/CD Integration:
- GitHub Actions ile otomatik rapor
- Test başarısızlıklarını detect et
- Artifact olarak kaydet

## ✅ Checklist

Rapor oluştururken:
- [x] Qiskit yüklü mü?
- [x] test_reports/ klasörü yazılabilir mi?
- [x] Yeterli disk alanı var mı? (~5MB per report)
- [x] Browser HTML5 destekliyor mu?
- [x] JSON valid mi? (online validator kullan)

## 🌟 Sonuç

**Quantum Test Report Generator** ile FNM-509 testlerinizi profesyonel, görsel ve detaylı raporlara dönüştürebilirsiniz!

**🚀 Kullanıma hazır!**

---

**Oluşturulan:** 20 Aralık 2025  
**Versiyon:** 1.0  
**Lisans:** FNM-509 Project
