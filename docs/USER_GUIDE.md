# FNM-509 Kullanım Klavuzu

## Hızlı Başlangıç

### Sistem Gereksinimleri

- **Python:** 3.8 veya üzeri
- **İşletim Sistemi:** Windows 10/11, Linux, macOS
- **RAM:** Minimum 4 GB
- **Disk:** 100 MB boş alan

### Kurulum

```bash
# Projeyi indirin
git clone https://github.com/yourusername/FNM509_Project.git
cd FNM509_Project

# Hiçbir ek bağımlılık gerekmez! Saf Python implementasyonu.
```

---

## GUI Uygulamasını Başlatma

### Windows

```powershell
python src\gui\quantum_gui.py
```

### Linux/macOS

```bash
python3 src/gui/quantum_gui.py
```

### İlk Kullanım

1. **Anahtar Üret** butonuna tıklayın
   - Bekleyin (1-2 saniye)
   - "Anahtarlar: AKTİF" mesajını görmelisiniz

2. **Mesaj Girin**
   - Sol üst paneldeki metin kutusuna mesajınızı yazın
   - UTF-8 destekli: Türkçe, emoji, her şey çalışır!

3. **Şifrele**
   - 🔒 Encrypt butonuna tıklayın
   - Sağdaki 3D görselleştirmede animasyon göreceksiniz
   - Alt panelde şifreleme detayları görünecek

4. **Deşifrele**
   - 🔓 Decrypt butonuna tıklayın
   - Orijinal mesajınız geri dönecek

---

## Komut Satırı Kullanımı

### Basit Örnek

```python
from src.crypto.fnm509_core import FNM509

# Sistem başlat
fnm = FNM509()

# Anahtar üret
private_key, public_key = fnm.generate_keys()
print("✓ Anahtarlar oluşturuldu")

# Şifrele
plaintext = "Gizli mesajım! 🔐"
ciphertext = fnm.encrypt(plaintext)
print(f"✓ {len(ciphertext)} blok şifrelendi")

# Deşifrele
decrypted = fnm.decrypt(ciphertext)
print(f"✓ Çözüldü: {decrypted}")

# Doğrula
assert decrypted == plaintext
print("✅ Başarılı!")
```

### Demo Uygulaması

```bash
python examples/demo.py
```

**Menü seçenekleri:**
1. Temel şifreleme demo
2. UTF-8 karakter testi
3. Uzun mesaj testi
4. Güvenlik analizi
5. Rastgelelik testi
6. Hata yönetimi
7. İnteraktif mod

---

## Test Çalıştırma

```bash
# Tüm testleri çalıştır
python tests/test_fnm509.py
```

**Beklenen çıktı:**
```
======================================================================
FNM-509 Post-Quantum Cryptosystem - Test Suite
======================================================================

test_polynomial_addition ... ok
test_encryption_decryption_short_text ... ok
test_utf8_support ... ok
...

----------------------------------------------------------------------
Ran 25 tests in 8.432s

OK

✅ All tests passed!
```

---

## İleri Seviye Kullanım

### Blok Boyutu Ayarlama

```python
fnm = FNM509()
fnm.BLOCK_SIZE_BYTES = 30  # Daha küçük bloklar

# Not: Küçük blok = daha fazla şifreleme işlemi
# Varsayılan 60 byte optimal bir dengedir
```

### Güvenlik Metrikleri

```python
metrics = fnm.get_security_metrics()

print(f"Güvenlik seviyesi: {metrics['security_level']}")
print(f"Kafes boyutu: {metrics['lattice_dimension']}")
print(f"Kuantum güvenlik: {metrics['quantum_security']}")
```

### Polinom Analizi

```python
from src.crypto.fnm509_core import analyze_polynomial_distribution

priv, pub = fnm.generate_keys()

# Özel anahtar analizi
stats = analyze_polynomial_distribution(priv)
print(f"Sıfırdan farklı: {stats['non_zero']}/{fnm.N}")
print(f"Norm: {stats['norm']:.2f}")
```

### IMO Sıkıştırma Analizi

```python
from src.crypto.fnm509_core import imo_compression_analysis

compression = imo_compression_analysis(priv)
print(f"Standart depolama: {compression['standard_storage_bits']} bit")
print(f"Sıkıştırılmış: {compression['compressed_storage_bits']} bit")
print(f"Tasarruf: {compression['compression_ratio']:.1%}")
```

---

## Performans İpuçları

### 1. Uzun Mesajlar İçin

```python
# Büyük dosya şifreleme
with open('document.txt', 'r', encoding='utf-8') as f:
    plaintext = f.read()

# Bloklar halinde otomatik olarak işlenir
ciphertext = fnm.encrypt(plaintext)
print(f"{len(ciphertext)} blok oluşturuldu")
```

### 2. Batch İşleme

```python
messages = ["Mesaj 1", "Mesaj 2", "Mesaj 3"]

# Her mesaj için yeni blinding kullanılır
for i, msg in enumerate(messages):
    ct = fnm.encrypt(msg)
    print(f"Mesaj {i+1}: {len(ct)} blok")
```

### 3. Deterministik Test

```python
# Test için tekrarlanabilir sonuçlar
fnm = FNM509(seed=42)
fnm.generate_keys()

# Aynı seed, aynı anahtarlar
# UYARI: Üretimde seed kullanmayın!
```

---

## Sorun Giderme

### "ValueError: Public key not generated"

**Çözüm:** Şifrelemeden önce `generate_keys()` çağırın.

```python
fnm = FNM509()
fnm.generate_keys()  # Bunu unutmayın!
fnm.encrypt("mesaj")
```

### "UnicodeDecodeError"

**Neden:** Yanlış anahtar ile deşifreleme girişimi.

**Çözüm:** Şifreleme ve deşifrelemede aynı anahtar çiftini kullanın.

### Yavaş Performans

**Neden:** Python yorumlaması, O(N²) çarpma.

**Çözümler:**
1. Kısa mesajlar kullanın (< 1 KB)
2. PyPy kullanın (JIT compiler)
3. Gelecek: C uzantısı (50-100x hızlı)

### GUI Açılmıyor

**Kontrol:**
```python
import tkinter as tk
root = tk.Tk()
root.mainloop()
```

**Hata alırsanız:**
- Windows: tkinter genelde yüklü
- Linux: `sudo apt-get install python3-tk`
- macOS: tkinter genelde yüklü

---

## En İyi Uygulamalar

### ✅ Yapılması Gerekenler

- Her şifreleme oturumu için yeni anahtar üretin
- UTF-8 encoding kullanın
- Hassas veriler için güvenli bellek temizliği yapın
- Testlerde seed kullanın, üretimde asla

### ❌ Yapılmaması Gerekenler

- Aynı anahtarları tekrar tekrar kullanmayın
- Şifreli metni elle değiştirmeyin
- Özel anahtarları plain text olarak saklamayın
- Seed parametresini üretimde kullanmayın

---

## Örnek Uygulamalar

### Dosya Şifreleme

```python
import pickle

# Şifrele
fnm = FNM509()
priv, pub = fnm.generate_keys()

with open('secret.txt', 'r', encoding='utf-8') as f:
    plaintext = f.read()

ciphertext = fnm.encrypt(plaintext)

# Kaydet
with open('secret.enc', 'wb') as f:
    pickle.dump(ciphertext, f)

# Deşifrele
with open('secret.enc', 'rb') as f:
    loaded_ct = pickle.load(f)

recovered = fnm.decrypt(loaded_ct)
print(recovered)
```

### Mesaj İmzalama (Basit)

```python
import hashlib

# Hash + Encrypt = Simple signature
message = "Bu mesajı ben yazdım"
msg_hash = hashlib.sha256(message.encode()).hexdigest()

signature = fnm.encrypt(msg_hash)

# Verify
decrypted_hash = fnm.decrypt(signature)
expected_hash = hashlib.sha256(message.encode()).hexdigest()

if decrypted_hash == expected_hash:
    print("✓ İmza geçerli")
else:
    print("✗ İmza geçersiz")
```

### Güvenli İletişim Protokolü

```python
# Alice
alice = FNM509()
alice_priv, alice_pub = alice.generate_keys()

# Bob
bob = FNM509()
bob_priv, bob_pub = bob.generate_keys()

# Alice -> Bob mesaj gönderir
alice.public_key = bob_pub  # Bob'un açık anahtarını kullan
message = "Merhaba Bob!"
ciphertext = alice.encrypt(message)

# Bob mesajı alır
bob.private_key = bob_priv
decrypted = bob.decrypt(ciphertext)
print(f"Bob aldı: {decrypted}")
```

---

## Sık Sorulan Sorular

**S: FNM-509 ne kadar güvenli?**  
C: ~128-bit klasik güvenlik, NIST Seviye 1 standardında. Shor algoritmasına karşı dirençli.

**S: Maksimum mesaj uzunluğu nedir?**  
C: Sınırsız! Blok şifreleme modu kullanılır.

**S: Üretimde kullanabilir miyim?**  
C: Eğitim/araştırma için mükemmel. Üretim için:
- C/C++ implementasyon
- Constant-time guarantee
- Kriptografik PRNG (SHAKE-256)
- Profesyonel güvenlik denetimi

**S: RSA/ECC'den ne kadar hızlı?**  
C: Şifreleme 10-100x daha hızlı. Anahtar üretimi benzer.

**S: Anahtar boyutu ne kadar?**  
C: ~1 KB (509 katsayı × 11 bit). RSA-2048'den küçük!

---

## Destek

**Dokümantasyon:** `docs/TECHNICAL_REPORT.md`  
**Örnek Kodlar:** `examples/`  
**Test Dosyaları:** `tests/`  

**Sorun bildirimi:** GitHub Issues  
**Email:** security@fnm509.example.com

---

**Son güncelleme:** Aralık 2025  
**Versiyon:** 2.0
