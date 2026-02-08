# FNM-509 Analiz Özellikleri Güncelleme

## 📊 Yeni Özellikler

### 1. **Gerçek Zamanlı Performans Metrikleri**

Artık her şifreleme ve deşifreleme işlemi için detaylı performans metrikleri toplanıyor:

#### Şifreleme Metrikleri:
- ⏱️ **Toplam şifreleme süresi** (ms)
- 🔐 **NTRU şifreleme süresi** (ms)
- 🔒 **AES-256-GCM şifreleme süresi** (ms)
- 📏 **Düz metin boyutu** (byte)
- 📦 **Şifreli metin boyutu** (byte)
- 📊 **Sıkıştırma oranı** (%)
- 📈 **Genişleme faktörü** (x)
- 💾 **Overhead** (byte)

#### Deşifreleme Metrikleri:
- ⏱️ **Toplam deşifreleme süresi** (ms)
- 🔓 **AES deşifreleme süresi** (ms)
- 📝 **Kurtarılan mesaj uzunluğu**

### 2. **Analiz Sekmesi**

GUI'ye yeni bir **"📊 Analiz"** sekmesi eklendi:

#### Özet İstatistikler:
- **Toplam İşlem Sayısı**: Kaç kez şifreleme yapıldığı
- **Ortalama Şifreleme Süresi**: Tüm işlemlerin ortalaması
- **Ortalama Deşifreleme Süresi**: Tüm deşifrelamelerin ortalaması
- **Ortalama Sıkıştırma Oranı**: Sıkıştırma performansı

#### Detaylı Metrikler Tablosu:
Her işlem için:
- 🕐 Zaman damgası
- 📝 Mesaj uzunluğu (karakter)
- 📏 Plaintext boyutu (byte)
- 🔐 Ciphertext boyutu (byte)
- 📊 Sıkıştırma oranı (%)
- ⏱️ Şifreleme süresi (ms)
- 🔓 Deşifreleme süresi (ms)
- 📈 Genişleme faktörü (x)

### 3. **Veri Yönetimi**

#### Analiz İşlemleri:
- 🔄 **Yenile**: Metrikleri güncel verilere göre yeniler
- 🗑️ **Geçmişi Temizle**: Tüm analiz geçmişini siler
- 💾 **CSV'ye Aktar**: Tüm metrikleri CSV dosyasına kaydeder

## 🚀 Kullanım

### GUI Üzerinden:

1. **Ana Pencereyi Başlat:**
   ```bash
   python src/gui/quantum_gui.py
   ```

2. **Şifreleme Sekmesi:**
   - Anahtar oluştur
   - Mesaj gir ve şifrele
   - Metrikler otomatik olarak toplanır

3. **Analiz Sekmesi:**
   - "📊 Analiz" sekmesine tıkla
   - Tüm işlem geçmişini ve metrikleri gör
   - İstatistikleri CSV'ye aktar

### Python API:

```python
from src.crypto.fnm509_core import FNM509

# Sistem oluştur
fnm = FNM509()
fnm.generate_keys()

# Şifreleme (metrikler ile)
plaintext = "Test mesajı"
ntru_ct, aes_ct, nonce, ephemeral, metrics = fnm.encrypt(plaintext)

# Metriklere erişim
print(f"Şifreleme süresi: {metrics['encryption_time_ms']:.2f} ms")
print(f"Sıkıştırma oranı: {metrics['compression_ratio_percent']:.2f}%")
print(f"Genişleme faktörü: {metrics['expansion_factor']:.2f}x")

# Deşifreleme (metrikler ile)
decrypted, dec_metrics = fnm.decrypt(ntru_ct, aes_ct, nonce, ephemeral)
print(f"Deşifreleme süresi: {dec_metrics['decryption_time_ms']:.2f} ms")
```

## 📈 Örnek Çıktılar

### Test Sonuçları:

```
Message: "Hello World!" (12 chars)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Total time:        28.70 ms
  NTRU time:         26.88 ms
  AES time:          1.42 ms
  Plaintext size:    12 bytes
  Ciphertext size:   1058 bytes
  Compression ratio: 1.13%
  Expansion factor:  88.17x
  Overhead:          1046 bytes

Message: "100 karakter" (100 chars)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Total time:        37.10 ms
  NTRU time:         36.72 ms
  AES time:          0.04 ms
  Plaintext size:    100 bytes
  Ciphertext size:   1146 bytes
  Compression ratio: 8.73%
  Expansion factor:  11.46x
  Overhead:          1046 bytes
```

## 🔍 Metrik Açıklamaları

### Sıkıştırma Oranı (Compression Ratio)
```
Sıkıştırma % = (Plaintext / Ciphertext) × 100
```
- **Düşük değer**: Küçük mesajlar için normal (overhead baskın)
- **Yüksek değer**: Büyük mesajlar için iyi (veri/overhead oranı)

### Genişleme Faktörü (Expansion Factor)
```
Genişleme = Ciphertext / Plaintext
```
- NTRU'nun sabit overhead'i nedeniyle küçük mesajlarda yüksek
- Büyük mesajlarda azalır

### Overhead
```
Overhead = Ciphertext - Plaintext
```
- NTRU kısmı: ~1018 bytes (509 × 2)
- Nonce: 12 bytes
- AES overhead: 16 bytes (GCM tag)
- **Toplam sabit overhead**: ~1046 bytes

## 🎯 Performans Gözlemleri

1. **NTRU İşlemi**: ~25-35 ms (N=509 için normal)
2. **AES İşlemi**: <1 ms (çok hızlı)
3. **Deşifreleme**: <1 ms (çok hızlı)
4. **Bottleneck**: NTRU polinom çarpımı (O(N²))

## 💡 İyileştirme Önerileri

Üretim ortamı için:
- NTT (Number Theoretic Transform) ile O(N log N) polinom çarpımı
- Multi-threading paralel işleme
- Hardware acceleration (AVX2/AVX-512)

## 📊 CSV Export Formatı

Export edilen CSV dosyası şu sütunları içerir:
```csv
ID,Timestamp,Message_Length,Plaintext_Bytes,Ciphertext_Bytes,
Compression_Percent,Encryption_ms,Decryption_ms,Expansion_Factor,
NTRU_Time_ms,AES_Time_ms,Overhead_Bytes
```

Dosya adı: `fnm509_analytics_YYYYMMDD_HHMMSS.csv`

## ✅ Değişiklik Listesi

### `src/crypto/fnm509_core.py`
- ✅ `encrypt()` fonksiyonu artık metrik dictionary döndürüyor
- ✅ `decrypt()` fonksiyonu artık metrik dictionary döndürüyor
- ✅ Tüm timing ve boyut ölçümleri eklendi

### `src/gui/quantum_gui.py`
- ✅ Yeni "Analiz" sekmesi eklendi
- ✅ Özet istatistik paneli eklendi
- ✅ Detaylı metrik tablosu (Treeview) eklendi
- ✅ CSV export fonksiyonu eklendi
- ✅ Geçmişi temizleme fonksiyonu eklendi
- ✅ Encryption/Decryption fonksiyonları metrikleri kaydediyor

### Yeni Dosyalar:
- ✅ `test_analytics.py`: Analytics özelliklerini test eden script
- ✅ `ANALYTICS_FEATURES.md`: Bu dosya

## 🎉 Sonuç

FNM-509 artık profesyonel bir kriptografi aracı olarak:
- ✅ Performans izleme
- ✅ Veri analizi
- ✅ Karşılaştırmalı metrikler
- ✅ Export/Import özellikleri

ile donatılmıştır!
