# 🔓 Decryption Display Guide

## Overview
FNM-509 GUI now displays **three panels simultaneously**:
1. 📝 **Message Input** - Your original message
2. 🔐 **Encrypted Data** - NTRU + AES ciphertext
3. 🔓 **Decrypted Message** - Recovered plaintext

---

## Features

### Decrypted Message Panel
Located below the Encrypted Data panel, this panel shows:

- ✅ **Decrypted plaintext** in readable format
- 📊 **Character count** (UTF-8 characters)
- 💾 **Byte size** (memory usage)
- 🇹🇷 **Turkish character detection**
- 😀 **Emoji detection**
- 🔢 **Encoding information** (UTF-8)

### Buttons

#### 📋 Copy Decrypted
- Extracts just the message text (removes metadata)
- Copies to clipboard for pasting elsewhere
- Shows success confirmation

#### ✓ Verify Match
- Compares original message with decrypted output
- Character-by-character analysis
- Shows:
  - ✅ **Perfect Match** if identical
  - ⚠️ **Warning** if content differs
  - 📊 Length comparison
  - 🔤 Character-level differences (if any)

---

## Usage Workflow

### Step 1: Generate Keys
```
Click "🔑 Generate Keys" → Wait for confirmation
```

### Step 2: Enter Message
```
Type in Message Input panel:
"Bu çok gizli bir mesajdır! 🔐"
```

### Step 3: Encrypt
```
Click "🔒 Encrypt" → See encrypted data appear in orange panel
```

### Step 4: Decrypt
```
Click "🔓 Decrypt" → See decrypted message appear in green panel
```

### Step 5: Verify
```
Click "✓ Verify Match" → Confirm messages match
```

### Step 6: Copy (Optional)
```
Click "📋 Copy Decrypted" → Paste decrypted text anywhere
```

---

## Visual Design

### Color Scheme
- **Original Message**: Black text on light gray (`#f0f0f0`)
- **Encrypted Data**: Orange text (`#ff9933`) on dark background (`#1a1a2e`)
- **Decrypted Message**: Green text (`#00ff88`) on dark background (`#1a1a2e`)

### Layout
```
┌───────────────────────────────────────────┐
│  📝 Message Input                         │
│  [Your original text here]                │
│  [Encrypt] [Decrypt]                      │
└───────────────────────────────────────────┘
┌───────────────────────────────────────────┐
│  🔐 Encrypted Data                        │
│  NTRU: [1552, 996, 1629, ...]            │
│  AES: dba7052b2b2a1c42...                │
│  [Copy] [Export]                          │
└───────────────────────────────────────────┘
┌───────────────────────────────────────────┐
│  🔓 Decrypted Message                     │
│  Bu çok gizli bir mesajdır! 🔐           │
│  Length: 28 chars | Bytes: 35            │
│  [Copy Decrypted] [Verify Match]          │
└───────────────────────────────────────────┘
```

---

## Example Output

### Decrypted Panel Display
```
Message:
Merhaba! Bu çok gizli bir mesajdır. 🔐🚀

Analysis:
  • Characters: 38
  • Bytes: 46 (UTF-8)
  • Encoding: utf-8
  • Turkish characters: Yes 🇹🇷
  • Contains emojis: Yes 😀
```

### Verify Match Result (Success)
```
✅ Perfect Match!

Original Message:
"Merhaba! Bu çok gizli bir mesajdır. 🔐🚀"

Decrypted Message:
"Merhaba! Bu çok gizli bir mesajdır. 🔐🚀"

Both messages are IDENTICAL (38 characters)
Encryption/Decryption successful! 🎉
```

---

## Technical Details

### Text Extraction
The `on_copy_decrypted()` function intelligently extracts only the message:
1. Reads full panel content
2. Finds "Message:" section
3. Extracts text until "Analysis:" marker
4. Strips whitespace
5. Copies clean message to clipboard

### Verification Algorithm
The `on_verify_match()` function performs:
1. Get original message from input panel
2. Extract decrypted message from display panel
3. Compare lengths
4. Compare content character-by-character
5. Report detailed results with statistics

---

## Supported Content

✅ **ASCII text**: `Hello World`
✅ **Turkish**: `Merhaba, çok güzel! ğüşöçİ`
✅ **Emojis**: `🔐 🚀 😀 🇹🇷 ✅`
✅ **Mixed**: `Test-123 şifre! 🔑`
✅ **Long text**: Up to 10,000+ characters
✅ **Special chars**: `@#$%^&*()_+-=[]{}|;:'"<>,.?/`

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Ctrl+C` | Copy selected text from any panel |
| `Ctrl+V` | Paste into input panel |
| `Ctrl+A` | Select all in focused panel |

---

## Troubleshooting

### Issue: Decrypted panel is empty
**Solution**: Click "🔓 Decrypt" button after encryption

### Issue: Verify shows mismatch
**Cause**: Keys changed or message edited after encryption
**Solution**: 
1. Clear all panels
2. Generate new keys
3. Encrypt → Decrypt again

### Issue: Turkish characters look wrong
**Solution**: Ensure file is saved as UTF-8, restart application

### Issue: Copy button does nothing
**Check**: 
- Ensure there's decrypted content in panel
- Try clicking "🔓 Decrypt" first
- Look for success/error message

---

## Best Practices

1. **Always generate keys first** before encryption
2. **Decrypt immediately** after encryption for best results
3. **Use Verify** to confirm correctness before copying
4. **Clear panels** between different messages to avoid confusion
5. **Export ciphertext** before clearing if you need to save it

---

## Comparison with Other Panels

| Feature | Input Panel | Encrypted Panel | Decrypted Panel |
|---------|-------------|-----------------|-----------------|
| **Editable** | ✅ Yes | ❌ No | ❌ No |
| **Copyable** | ✅ Manual | ✅ Button | ✅ Button |
| **Exportable** | ❌ No | ✅ Yes (.fnm) | ❌ No |
| **Verification** | - | ❌ No | ✅ Yes |
| **Color** | Black | Orange | Green |
| **Format** | Plain text | Hex/Coeffs | Plain text |

---

## Related Documentation

- 📄 [CIPHERTEXT_GUIDE.md](CIPHERTEXT_GUIDE.md) - Encrypted data features
- 📄 [README.md](../README.md) - Full project overview
- 📄 [IMPLEMENTATION_SUMMARY.md](../IMPLEMENTATION_SUMMARY.md) - Technical details

---

## FAQ

**Q: Can I edit the decrypted message?**
A: No, it's read-only. To send a new message, paste it into the input panel.

**Q: Why is decrypted text green?**
A: Visual distinction! Orange = encrypted (caution), Green = decrypted (success).

**Q: Does copy include the analysis info?**
A: No! The Copy Decrypted button extracts ONLY the message text.

**Q: What happens if I decrypt without encrypting?**
A: Error message appears: "No encrypted data. Please encrypt first."

**Q: Can I decrypt old .fnm files?**
A: Not yet - need to load the file first. Feature planned for future release.

---

## Future Enhancements

- [ ] Save decrypted output to .txt file
- [ ] Load .fnm files and decrypt directly
- [ ] Side-by-side diff view for verification
- [ ] Syntax highlighting for different character types
- [ ] Statistics visualization (charts/graphs)

---

**Version**: 1.0  
**Last Updated**: 2024  
**Status**: ✅ Fully Functional
