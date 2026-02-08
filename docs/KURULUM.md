# FNM-509 Kurulum Kılavuzu

## 📋 Sistem Gereksinimleri

- **Python:** 3.8 veya üzeri
- **İşletim Sistemi:** Windows, Linux, macOS
- **Hafıza:** Minimum 512 MB RAM
- **Disk:** 50 MB boş alan

---

## 🚀 Kurulum Adımları

### 1. Python Versiyonunu Kontrol Edin

```bash
python --version
```

Çıktı: `Python 3.8.x` veya üzeri olmalı.

Eğer Python kurulu değilse: https://www.python.org/downloads/

---

### 2. Projeyi İndirin

**GitHub'dan:**
```bash
git clone https://github.com/[username]/FNM509_Project.git
cd FNM509_Project
```

**ZIP olarak:**
- Proje dosyasını indirin ve çıkarın
- Terminal/CMD'de proje klasörüne gidin:
  ```bash
  cd C:\FNM509_Project
  ```

---

### 3. Gerekli Kütüphaneleri Kurun

#### Otomatik Kurulum (Önerilen):

```bash
pip install -r requirements.txt
```

#### Manuel Kurulum:

```bash
pip install cryptography>=41.0.0
```

**NOT:** `tkinter` Python ile birlikte gelir, ayrıca kurmanıza gerek yok!

---

### 4. Kurulumu Test Edin

```bash
python test_final.py
```

Beklenen Çıktı:
```
✅ Simple ASCII    |   12 chars →   28 bytes | OK
✅ Turkish UTF-8   |   21 chars →   44 bytes | OK
✅ Emojis          |    9 chars →   39 bytes | OK
✅ Mixed           |   22 chars →   43 bytes | OK
✅ Long message    | 1004 chars → 1020 bytes | OK

✅ ALL TESTS PASSED - System is fully functional!
```

---

## 🎨 GUI'yi Çalıştırın

```bash
python main.py
```

Menüden seçim yapın:
```
1. 🎨 3D GUI Uygulamasını Başlat  ← BU SEÇENEK
2. 🧪 Demo Uygulamasını Çalıştır
3. ✅ Test Suite'i Çalıştır
```

---

## ❓ Sık Karşılaşılan Hatalar ve Çözümleri

### Hata 1: `ModuleNotFoundError: No module named 'cryptography'`

**Çözüm:**
```bash
pip install cryptography
```

### Hata 2: `ModuleNotFoundError: No module named 'tkinter'`

**Çözüm:**

**Windows:**
- Python kurulumunu yeniden yapın, "tcl/tk and IDLE" seçeneğini işaretleyin

**Ubuntu/Debian Linux:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
```bash
brew install python-tk
```

### Hata 3: `ImportError: cannot import name 'FNM509' from 'src.crypto.fnm509_core'`

**Çözüm:**
Proje klasöründe olduğunuzdan emin olun:
```bash
cd C:\FNM509_Project
python main.py
```

### Hata 4: `PermissionError` (Windows)

**Çözüm:**
CMD/PowerShell'i "Yönetici olarak çalıştır"

---

## 🔧 Gelişmiş Kurulum (Sanal Ortam)

Projeyi izole bir ortamda çalıştırmak isterseniz:

### Windows:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

---

## 📦 Kullanılan Kütüphaneler

| Kütüphane | Versiyon | Amaç | Kurulum |
|-----------|----------|------|---------|
| `cryptography` | ≥41.0.0 | AES-256-GCM şifreleme | `pip install` |
| `tkinter` | (built-in) | GUI arayüzü | Python ile gelir |
| `secrets` | (built-in) | Güvenli rastgele sayı | Python ile gelir |
| `hashlib` | (built-in) | SHA-256 hash | Python ile gelir |
| `math` | (built-in) | Matematiksel işlemler | Python ile gelir |

**Toplam dış bağımlılık:** Sadece 1 paket! (`cryptography`)

---

## 🧪 Test Komutları

```bash
# Tam test suite
python test_final.py

# Şifreleme/deşifreleme detaylı test
python test_decryption_detailed.py

# Ciphertext demo
python demo_ciphertext.py

# Deşifreleme demo
python demo_decrypt.py

# GUI test
python test_gui.py
```

---

## 🐳 Docker ile Çalıştırma (Opsiyonel)

Eğer Docker kullanmak isterseniz:

**Dockerfile oluşturun:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

**Çalıştırma:**
```bash
docker build -t fnm509 .
docker run -it fnm509
```

---

## 📞 Destek

Sorun yaşıyorsanız:

1. **GitHub Issues:** [Proje repository]
2. **Email:** fnm509project@email.com
3. **TÜBİTAK 2204-A Danışman:** [Danışman adı]

---

## ✅ Kurulum Kontrol Listesi

- [ ] Python 3.8+ kurulu
- [ ] `pip` çalışıyor (`pip --version`)
- [ ] `cryptography` paketi kuruldu
- [ ] `tkinter` mevcut (GUI için)
- [ ] `test_final.py` başarıyla çalıştı
- [ ] `main.py` GUI açıldı

Tüm maddeler ✅ ise proje hazır! 🎉

---

**Son Güncelleme:** Aralık 2025  
**Proje Versiyonu:** 3.0  
**Python Desteği:** 3.8, 3.9, 3.10, 3.11, 3.12+
