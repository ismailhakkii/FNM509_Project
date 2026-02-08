# 🎯 GUI Kullanım Talimatları

## ⚠️ ÖNEMLİ: Doğru Kullanım

### ✅ DOĞRU Kullanım Akışı

1. **🔑 Generate Keys** tuşuna basın
2. **Message Input** paneline mesajınızı yazın (örn: "Gizli mesaj 🔐")
3. **🔒 Encrypt** tuşuna basın → Şifreli veri turuncu panelde görünür
4. **🔓 Decrypt** tuşuna basın → Deşifre mesaj yeşil panelde görünür
5. **✓ Verify Match** ile doğrulayın → "Perfect Match" görmelisiniz!

### ❌ YANLIŞ Kullanım

**YAPMAYIN:**
- Şifreleme sonrası Message Input panelini değiştirmeyin
- Şifreli metni manuel olarak Message Input'a yapıştırmayın
- Clear yapmadan yeni mesaj şifrelemeye çalışmayın

**Neden?** 
- Sistem şifreleme sırasında orijinal mesajı otomatik kaydeder
- Input panelini değiştirirseniz doğrulama karışır
- Her yeni mesaj için "🗑️ Clear" ile temizleyin

---

## 📋 Adım Adım Kullanım

### 1️⃣ Anahtar Üretimi
```
Tıklayın: "🔑 Generate Quantum Keys"
Bekleyin: "Status: Keys active ✓"
```

### 2️⃣ Mesaj Girişi
```
Message Input paneline yazın:
"Merhaba! Bu çok gizli bir mesajdır. 🔐🚀"
```

### 3️⃣ Şifreleme
```
Tıklayın: "🔒 Encrypt"
Görün: Turuncu panelde şifreli veri
```

**Encrypted Data Paneli Gösterir:**
- NTRU coefficients (509 sayı)
- AES ciphertext (hex format)
- Nonce (12 byte)

### 4️⃣ Deşifreleme
```
Tıklayın: "🔓 Decrypt"
Görün: Yeşil panelde orijinal mesaj
```

**Decrypted Message Paneli Gösterir:**
- Orijinal metin
- Karakter sayısı
- Byte boyutu
- Türkçe karakter tespiti
- Emoji tespiti

### 5️⃣ Doğrulama
```
Tıklayın: "✓ Verify Match"
Görün: "Perfect Match!" mesajı
```

### 6️⃣ Kopyalama (Opsiyonel)
```
Şifreli veri için: "📋 Copy Ciphertext"
Deşifre mesaj için: "📋 Copy Decrypted"
```

### 7️⃣ Temizleme (Yeni Mesaj İçin)
```
Tıklayın: "🗑️ Clear"
Her şey sıfırlanır, yeni mesaj için hazır!
```

---

## 🔄 Örnek Akış

### Senaryo 1: Basit Metin
```
1. Generate Keys ✓
2. Yaz: "Merhaba Dünya"
3. Encrypt → Turuncu panel dolu
4. Decrypt → Yeşil panel: "Merhaba Dünya"
5. Verify → ✅ Perfect Match!
```

### Senaryo 2: Türkçe + Emoji
```
1. Generate Keys ✓
2. Yaz: "Şifreli mesaj çok güzel! 🇹🇷🔐"
3. Encrypt → NTRU + AES şifreleme
4. Decrypt → Tam aynı çıktı
5. Verify → ✅ Perfect Match!
   • Turkish chars: Yes 🇹🇷
   • Emojis: Yes 😀
```

### Senaryo 3: Uzun Metin
```
1. Generate Keys ✓
2. Yaz: 1000+ karakter uzun metin
3. Encrypt → AES ile tüm mesaj şifrelenir
4. Decrypt → Tamamı geri gelir
5. Verify → ✅ Perfect Match!
```

---

## ⚠️ Sık Yapılan Hatalar

### Hata 1: "Warning: Text differs from original"
**Sebep:** Message Input panelini şifrelemeden sonra değiştirdiniz

**Çözüm:**
1. 🗑️ Clear tuşuna basın
2. Generate Keys
3. Mesajı tekrar yazın
4. Encrypt → Decrypt
5. Artık "Perfect Match" göreceksiniz!

### Hata 2: "No encrypted data"
**Sebep:** Encrypt yapmadan Decrypt'e bastınız

**Çözüm:**
1. Önce mesaj yazın
2. 🔒 Encrypt tuşuna basın
3. Sonra 🔓 Decrypt tuşuna basın

### Hata 3: "No keys"
**Sebep:** Key generation yapmadınız

**Çözüm:**
1. İlk önce 🔑 Generate Quantum Keys tuşuna basın
2. "Status: Keys active ✓" görene kadar bekleyin
3. Sonra encrypt/decrypt yapın

---

## 💡 İpuçları

### Güvenlik
- ✅ Her yeni mesaj için yeni keys generate edin
- ✅ Encrypted data'yı Export to File ile kaydedin
- ✅ Private key'i kimseyle paylaşmayın

### Performans
- 📊 Küçük mesajlar: ~0.01s
- 📊 Orta mesajlar (1KB): ~0.05s
- 📊 Büyük mesajlar (10KB): ~0.1s

### UI/UX
- 🎨 3D Lattice görselleştirmesi: Şifreleme sırasında patlama efekti
- 🌈 Renk kodları:
  - Turuncu = Şifreli (dikkat)
  - Yeşil = Deşifreli (başarılı)
  - Kırmızı = Hata
  - Mavi = İşlem yapılıyor

---

## 🔍 Panel Açıklamaları

### 📝 Message Input (Siyah metin, açık gri arkaplan)
- **Amaç:** Orijinal mesajınızı yazın
- **Düzenlenebilir:** ✅ Evet
- **Format:** Plain text (UTF-8)

### 🔐 Encrypted Data (Turuncu metin, koyu arkaplan)
- **Amaç:** Şifreli veriyi gösterir
- **Düzenlenebilir:** ❌ Hayır (read-only)
- **Format:** Hex + polynomial coefficients
- **Butonlar:**
  - 📋 Copy: Clipboard'a kopyala
  - 💾 Export: .fnm dosyası olarak kaydet

### 🔓 Decrypted Message (Yeşil metin, koyu arkaplan)
- **Amaç:** Deşifre edilmiş mesajı gösterir
- **Düzenlenebilir:** ❌ Hayır (read-only)
- **Format:** Plain text + analiz bilgisi
- **Butonlar:**
  - 📋 Copy: Sadece mesaj metnini kopyala
  - ✓ Verify: Orijinal ile karşılaştır

---

## 📊 Örnek Çıktılar

### Encrypted Data Paneli
```
═══════════════════════════════════════════════════════
🔐 ENCRYPTED DATA
═══════════════════════════════════════════════════════

NTRU Key Encapsulation:
  Coefficients: 509
  Preview: [1552, 996, 1629, 680, 1848, 1625, 1158, 1800]...

AES-256-GCM Ciphertext:
  Length: 62 bytes
  Data (hex):
    dba7052b2b2a1c42feb25ba29155cc577042bb002c9219a7
    bfe9d3b66b2fb5039e4ddf...

Nonce: 73b3446b88a5769b81bcaae2

💡 Use 'Copy Ciphertext' to copy full encrypted data
💾 Use 'Export to File' to save as .fnm file
```

### Decrypted Message Paneli
```
═══════════════════════════════════════════════════════
🔓 DECRYPTED MESSAGE
═══════════════════════════════════════════════════════

Message:
Merhaba! Bu çok gizli bir mesajdır. 🔐🚀

Analysis:
  • Characters: 38
  • Bytes: 46 (UTF-8)
  • Encoding: utf-8
  • Turkish characters: Yes 🇹🇷
  • Contains emojis: Yes 😀

═══════════════════════════════════════════════════════
```

### Verify Match Dialog
```
╔═══════════════════════════════════════════╗
║  ✅ Perfect Match!                        ║
╠═══════════════════════════════════════════╣
║                                           ║
║  Original Message:                        ║
║  "Merhaba! Bu çok gizli bir mesajdır. 🔐🚀" ║
║                                           ║
║  Decrypted Message:                       ║
║  "Merhaba! Bu çok gizli bir mesajdır. 🔐🚀" ║
║                                           ║
║  Both messages are IDENTICAL              ║
║  (38 characters)                          ║
║                                           ║
║  Encryption/Decryption successful! 🎉     ║
╚═══════════════════════════════════════════╝
```

---

## 🚀 Hızlı Başlangıç

### 1 Dakikada Test
```bash
1. python main.py seçin → option 1 (GUI)
2. "Generate Quantum Keys" → Bekle
3. Yaz: "Test 🔐"
4. "Encrypt" → Gör turuncu panel
5. "Decrypt" → Gör yeşil panel
6. "Verify Match" → Gör "Perfect Match!"
7. Başarılı! 🎉
```

---

## 📚 Daha Fazla Bilgi

- **Ciphertext özellikleri:** `docs/CIPHERTEXT_GUIDE.md`
- **Decryption özellikleri:** `docs/DECRYPTION_DISPLAY_GUIDE.md`
- **Teknik detaylar:** `IMPLEMENTATION_SUMMARY.md`
- **README:** Ana proje dokümantasyonu

---

## ❓ SSS

**S: Decrypt sonrası neden "Warning" görüyorum?**
C: Message Input panelini şifrelemeden sonra değiştirdiniz. Clear yapıp tekrar deneyin.

**S: Şifreli metni başka yerde kullanabilir miyim?**
C: Evet! "Copy Ciphertext" veya "Export to File" ile kaydedin. Ancak şu anda .fnm dosyalarını yükleyemiyorsunuz (gelecek özellik).

**S: Maksimum mesaj uzunluğu nedir?**
C: Sınırsız! AES-256-GCM kullanıldığı için istediğiniz kadar uzun mesaj şifreleyebilirsiniz.

**S: Türkçe karakterler sorun çıkarır mı?**
C: Hayır! UTF-8 tam destek var: çğıöşüÇĞİÖŞÜ ✅

**S: Emoji kullanabilir miyim?**
C: Evet! Tüm Unicode emojiler destekleniyor: 🔐🚀😀🇹🇷 ✅

---

**Version:** 2.0  
**Son Güncelleme:** 2024  
**Status:** ✅ Tamamen Çalışıyor
