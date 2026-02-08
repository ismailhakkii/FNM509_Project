# 🔐 FNM-509 Ciphertext Görüntüleme ve Kopyalama Rehberi

## ✨ Yeni Özellikler

GUI'ye eklenen yeni ciphertext yönetimi özellikleri:

### 1. 🔐 Encrypted Data Panel

Şifreleme yaptığınızda, yeni bir panel otomatik olarak şifreli veriyi gösterir:

```
═══════════════════════════════════════════════════
🔐 ENCRYPTED DATA (Hybrid NTRU + AES-256-GCM)
═══════════════════════════════════════════════════

[NTRU Key Encapsulation] 509 coefficients
Preview: [321, 362, 475, ...]
Norm: 26452.17

[AES-256-GCM Ciphertext] 52 bytes
14c5c82d250b950507ec27765264edff...

[Nonce] 12 bytes
2c8979f84214e543babe6767
```

### 2. 📋 Copy Ciphertext Butonu

**Ne İşe Yarar:** Tüm şifreli veriyi panoya kopyalar

**Nasıl Kullanılır:**
1. Bir mesaj şifreleyin
2. "📋 Copy Ciphertext" butonuna tıklayın
3. Şifreli veri clipboard'a kopyalanır

**Kopyalanan Format:**
```
=== FNM-509 Encrypted Message ===

NTRU Ciphertext (509 coefficients):
[321, 362, 475, 574, ...]

AES-256-GCM Ciphertext (52 bytes, hex):
14c5c82d250b950507ec27765264edff...

Nonce (12 bytes, hex):
2c8979f84214e543babe6767

=== End of Encrypted Message ===
```

### 3. 💾 Export to File Butonu

**Ne İşe Yarar:** Şifreli veriyi `.fnm` dosyasına kaydeder

**Nasıl Kullanılır:**
1. Bir mesaj şifreleyin
2. "💾 Export to File" butonuna tıklayın
3. Dosya konumu seçin
4. Dosya kaydedilir (JSON formatında)

**Kaydedilen Dosya İçeriği:**
```json
{
  "version": "FNM-509 v3.0 Hybrid",
  "timestamp": "2025-12-09T...",
  "ntru_ciphertext": [321, 362, ...],
  "aes_ciphertext": "14c5c82d...",
  "nonce": "2c8979f84214e543babe6767",
  "metadata": {
    "ntru_degree": 509,
    "aes_bytes": 52,
    "ntru_norm": 26452.17
  }
}
```

## 📖 Kullanım Senaryoları

### Senaryo 1: Mesaj Paylaşımı
1. Mesajınızı şifreleyin
2. "Copy Ciphertext" ile kopyalayın
3. Email/chat üzerinden gönderin
4. Alıcı aynı private key ile deşifre eder

### Senaryo 2: Güvenli Saklama
1. Önemli veriyi şifreleyin
2. "Export to File" ile dosyaya kaydedin
3. Dosyayı güvenli bir yerde saklayın
4. İhtiyaç olduğunda import edip deşifre edin

### Senaryo 3: Test ve Demo
1. Demo mesaj şifreleyin
2. Ciphertext'i kopyalayın
3. Başka bir sistemde test edin
4. Cryptographic integrity doğrulayın

## 🎨 GUI Düzeni

```
┌─────────────────────────────────────────┐
│  📝 Message Input                       │
│  [Mesajınız buraya...]                  │
│  [🔒 Encrypt] [🔓 Decrypt] [🗑 Clear]   │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  🔐 Encrypted Data                      │
│  ═══════════════════════════════════    │
│  [NTRU] 509 coefficients                │
│  [AES] hex: 14c5c82d...                 │
│  [Nonce] 2c8979f8...                    │
│  ═══════════════════════════════════    │
│  [📋 Copy] [💾 Export]                  │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  📤 System Output                       │
│  ✅ Encryption complete...              │
│  🔒 Encrypting message...               │
└─────────────────────────────────────────┘
```

## 💡 İpuçları

1. **Hex Format:** AES ciphertext hex formatında gösterilir (kolay paylaşım)
2. **NTRU Coefficients:** 509 coefficient var, sadece preview gösteriliyor
3. **Copy All:** "Copy" butonu TÜM veriyi kopyalar
4. **File Format:** `.fnm` dosyası JSON - programatik erişim kolay
5. **Metadata:** Export dosyasında ek bilgiler var (norm, size, etc.)

## 🔧 Programatik Kullanım

Export edilmiş dosyayı Python'da okuma:

```python
import json

# Load encrypted file
with open('encrypted_20251209_120000.fnm', 'r') as f:
    data = json.load(f)

# Access components
ntru_ct = data['ntru_ciphertext']
aes_ct_hex = data['aes_ciphertext']
nonce_hex = data['nonce']

# Convert hex to bytes
aes_ct = bytes.fromhex(aes_ct_hex)
nonce = bytes.fromhex(nonce_hex)

# Decrypt (with proper keys)
# decrypted = fnm.decrypt(...)
```

## ✅ Özellik Listesi

| Özellik | Durum | Açıklama |
|---------|-------|----------|
| Ciphertext Display | ✅ | Şifreli veri görünüyor |
| NTRU Preview | ✅ | İlk 10 coefficient |
| AES Hex Display | ✅ | Full hex (chunked) |
| Nonce Display | ✅ | 12-byte nonce hex |
| Copy to Clipboard | ✅ | Tek tıkla kopyala |
| Export to File | ✅ | .fnm formatında kaydet |
| JSON Format | ✅ | Structured export |
| Metadata Include | ✅ | Norm, size, timestamp |
| Auto Clear | ✅ | Clear butonu ile temizle |

---

**Geliştirici:** FNM-509 Research Team  
**Versiyon:** 3.0 (Ciphertext Management Update)  
**Tarih:** Aralık 2025
