# FNM-509 Kriptosistem Akış Diagramı - Görsel AI Promptu

## PROMPT 1: Genel Sistem Mimarisi Akış Diagramı

```
Create a professional technical flowchart diagram showing the FNM-509 Post-Quantum Cryptosystem architecture. Use a clean, modern design with the following specifications:

STYLE:
- Technical blueprint aesthetic with light blue (#E3F2FD) background
- Professional boxes with rounded corners, connected by arrows
- Color scheme: Blue (#2196F3) for key generation, Green (#4CAF50) for encryption, Orange (#FF9800) for decryption, Purple (#9C27B0) for compression
- Sans-serif font (Arial/Helvetica style)
- Clear, hierarchical layout from top to bottom
- Include mathematical notation symbols where appropriate

MAIN FLOW STRUCTURE:

1. START (circular node, gradient blue)
   ↓
2. KEY GENERATION PHASE (large blue rectangle box)
   - "Fibonacci-Based Key Generator"
   - Sub-box: "Seed → F₀, F₁"
   - Sub-box: "Iterate: Fᵢ₊₂ = (Fᵢ + Fᵢ₊₁) mod 3"
   - Sub-box: "Entropy Injection (every 8 steps)"
   - Output: "f(X), g(X) polynomials"
   - Formula shown: "f ≡ 1 (mod p)"
   ↓
3. INVERSE CALCULATION (yellow diamond decision box)
   - "Is f invertible in ℝq?"
   - YES arrow → continue
   - NO arrow → loop back to Key Generation
   ↓
4. PUBLIC KEY COMPUTATION (blue rectangle)
   - "Newton-Hensel Lifting"
   - Formula: "fq = f⁻¹ mod q"
   - Formula: "h = (p · fq ⋆ g) mod q"
   - Output: Public Key h(X)
   ↓
5. SPLIT INTO TWO PARALLEL PATHS:

   LEFT PATH - ENCRYPTION (green boxes):
   ├─→ "Message Input (UTF-8)"
   ├─→ "Generate Ephemeral Key Kₑₚₕ"
   ├─→ "NTRU Encapsulation"
   │   └─ "Cₙₜᵣᵤ = (r ⋆ h + Kₑₚₕ) mod q"
   ├─→ "AES-256-GCM Encryption"
   │   └─ "Kₛᵧₘ = SHA-256(Kₑₚₕ)"
   │   └─ "Cₐₑₛ = AES(msg, Kₛᵧₘ, nonce)"
   └─→ "Ciphertext Bundle (Cₙₜᵣᵤ, Cₐₑₛ, nonce)"

   RIGHT PATH - DECRYPTION (orange boxes):
   ├─→ "Receive Ciphertext Bundle"
   ├─→ "NTRU Decapsulation"
   │   └─ "a = f ⋆ Cₙₜᵣᵤ mod q"
   ├─→ "Center Lifting"
   │   └─ "b = CenterLift(a, q)"
   ├─→ "Key Recovery"
   │   └─ "K'ₑₚₕ = b mod p"
   ├─→ "AES-256-GCM Decryption"
   │   └─ "K'ₛᵧₘ = SHA-256(K'ₑₚₕ)"
   │   └─ "msg = AES⁻¹(Cₐₑₛ, K'ₛᵧₘ, nonce)"
   └─→ "Plaintext Message"

6. OPTIONAL SIDE PATH - IMO-CC COMPRESSION (purple dashed box):
   - Connected to both Key Generation and Ciphertext
   - "Lehmer Code Extraction"
   - "Non-zero positions → rank"
   - "Factoradic conversion"
   - "Binary packing"
   - Output: "Compressed (460 bits)"

7. VERIFICATION (diamond decision box, red border)
   - "GCM Tag Valid?"
   - YES → END (green circle)
   - NO → "Authentication Error" (red box)

ADDITIONAL ELEMENTS:
- Security level badge in top-right: "256-bit Post-Quantum"
- Parameter box in top-left: "N=509, q=2048, p=3"
- Arrow labels showing data types (polynomial, bytes, bits)
- Time complexity notation: O(N log N) for convolution steps
- Small icons: 🔑 for keys, 🔒 for encryption, 🔓 for decryption

LAYOUT SPECIFICS:
- Width: 1920px, Height: 2400px (vertical poster format)
- Margins: 80px all sides
- Box spacing: 60px vertical, 40px horizontal
- Arrow thickness: 3px
- Font sizes: Title 24pt, Headers 18pt, Body 14pt, Formulas 12pt

PROFESSIONAL TOUCHES:
- Subtle drop shadows on boxes (2px blur, 20% opacity)
- Gradient fills on major phase boxes (light to slightly darker)
- Grid background (faint, 20px squares, 5% opacity)
- Mathematical notation in LaTeX-style formatting
- Legend box in bottom-right explaining colors
```

---

## PROMPT 2: Fibonacci Anahtar Üretimi Detay Diyagramı

```
Create a detailed technical flowchart focusing specifically on the Fibonacci-based key generation mechanism for the FNM-509 cryptosystem.

STYLE:
- Scientific paper aesthetic with white background
- Fibonacci spiral watermark (semi-transparent, golden ratio colors)
- Color gradient: Gold (#FFD700) to Bronze (#CD7F32) for Fibonacci elements
- Clean, academic diagram style

MAIN STRUCTURE:

1. INPUT (rounded rectangle, gold)
   - "Seed Value (integer)"
   - "Target: N=509 coefficients"
   ↓
2. INITIALIZATION (rectangle box)
   - "F₀ = seed mod 3"
   - "F₁ = (seed ÷ 3) mod 3"
   - Visual: Show example with seed=42 → F₀=0, F₁=2
   ↓
3. ITERATION LOOP (large dashed box encompassing steps 4-7)
   - Loop header: "For i = 0 to 508"
   ↓
4. FIBONACCI STEP (formula box with equation)
   - "Fᵢ₊₂ = (Fᵢ + Fᵢ₊₁) mod 3"
   - Show example: (0 + 2) mod 3 = 2
   ↓
5. PISANO BREAKING (diamond decision)
   - "Is i mod 8 == 0?"
   - YES → "Fᵢ₊₂ = (Fᵢ₊₂ + 1) mod 3" (entropy injection box)
   - NO → Continue
   - Side note: "Breaks π(3) = 8 period"
   ↓
6. BALANCED TERNARY CONVERSION (process box)
   - "If Fᵢ₊₂ == 2: coeff[i] = -1"
   - "Else: coeff[i] = Fᵢ₊₂"
   - Visual mapping: 0→0, 1→1, 2→-1
   ↓
7. ARRAY UPDATE (data box)
   - "coeffs.append(coeff[i])"
   - Progress bar visual: "i/509"
   ↓
8. END LOOP CHECK (diamond)
   - "i < 509?"
   - YES → Loop back to step 4
   - NO → Continue to step 9
   ↓
9. VERIFICATION (mathematical check box)
   - "Σᵢ Fᵢ² validation"
   - Formula: "Σᵢ₌₁ⁿ Fᵢ² + Σᵢ₌₁ⁿ⁻¹ Fᵢ² = F₂ₙ"
   - Checkmark icon if passed
   ↓
10. INVERTIBILITY STRUCTURE (process box)
    - "f(X) = 3·F(X) + 1"
    - Note: "Ensures f ≡ 1 (mod 3)"
    - Side box: "Why? Guarantees inverse exists!"
    ↓
11. OUTPUT (rounded rectangle, bronze)
    - "f(X) polynomial (509 coefficients)"
    - "Coefficient distribution: {-1, 0, 1}"
    - Bar chart showing ~33% for each value

SIDE PANELS:
- Left: "Pisano Period Table" showing π(3)=8 cycle
- Right: "Entropy Analysis" showing bit distribution
- Bottom: "Example trace" with first 20 coefficients visualized

ANNOTATIONS:
- Arrow labels with data flow info
- Complexity notes: "O(N) time, O(N) space"
- Security note: "~791 bits entropy"
```

---

## PROMPT 3: Hibrit Şifreleme Akış Diyagramı

```
Design a comprehensive flowchart showing the hybrid NTRU + AES-256-GCM encryption protocol of FNM-509.

STYLE:
- Modern cybersecurity aesthetic
- Dark theme with neon accents (#00FF88 green, #00D4FF cyan, #FF6B6B red)
- Gradient background: dark blue (#0A0E27) to dark purple (#1A0E3A)
- Glowing effects on critical paths

DUAL-COLUMN LAYOUT:

LEFT COLUMN - NTRU PATH (cyan color scheme):

1. START (glowing node)
   ↓
2. "Generate Random Polynomial r(X)"
   - Visualization: Sparse vector with ~127 non-zero values
   - Icon: 🎲
   ↓
3. "Generate Ephemeral Key Kₑₚₕ"
   - Type: Ternary polynomial
   - Visualization: Small key icon
   ↓
4. "NTRU Encapsulation"
   - Large process box with formula
   - "Cₙₜᵣᵤ = (r ⋆ h + Kₑₚₕ) mod q"
   - Breakdown shown:
     * r ⋆ h (cyclic convolution icon)
     * + Kₑₚₕ (addition icon)
     * mod 2048 (modulo icon)
   - Output size: "509 coefficients × 11 bits = 5599 bits"
   ↓
5. "NTRU Ciphertext Cₙₜᵣᵤ"
   - Box showing hexadecimal preview
   - Icon: 🔐

RIGHT COLUMN - AES PATH (green color scheme):

1. "Derive Symmetric Key"
   - Formula box: "Kₛᵧₘ = SHA-256(Kₑₚₕ.coeffs)"
   - Input: 509 integers → Output: 256 bits
   - Hash icon with arrows
   ↓
2. "Message Preparation"
   - "UTF-8 Encoding"
   - Support badge: "Türkçe ✓ Emoji ✓"
   - Size: "Unlimited (no NTRU 100-byte limit!)"
   ↓
3. "Generate AES Nonce"
   - "96-bit random value"
   - Icon: 🎲
   - Cryptographically secure note
   ↓
4. "AES-256-GCM Encryption"
   - Large process box with internal steps:
     * "Counter Mode (CTR)"
     * "Galois Message Authentication"
     * "Tag Generation (128-bit)"
   - Formula: "Cₐₑₛ || tag = AES-GCM(msg, Kₛᵧₘ, nonce)"
   ↓
5. "AES Ciphertext Cₐₑₛ + Tag"
   - Box showing byte length
   - Icon: 🔒

CONVERGENCE POINT:

Both columns merge into:

6. "Bundle Construction" (large combining box)
   - Shows 4 components:
     * Cₙₜᵣᵤ (5599 bits)
     * Cₐₑₛ (variable length)
     * nonce (96 bits)
     * Kₑₚₕ (stored for hybrid KEM)
   - Total size calculation
   ↓
7. "OPTIONAL: IMO-CC Compression"
   - Dashed purple box
   - "460-bit compressed NTRU"
   - Size reduction: -54.8%
   ↓
8. "Final Ciphertext Package"
   - Structured data visualization
   - JSON-like format preview
   ↓
9. END (glowing node)

SIDE ELEMENTS:
- Performance metrics box: "~9.68ms average encryption time"
- Security level indicators: "128-bit classical, 64-bit quantum"
- Comparison table: "NTRU alone vs Hybrid" showing advantages
- Hardware acceleration badge: "AES-NI supported"

VISUAL ENHANCEMENTS:
- Animated-looking arrows with gradient
- Lock/unlock icons transitioning between states
- Data flow indicators (bits/bytes labels)
- Error handling branch (red dashed line): "If failure → re-generate"
```

---

## PROMPT 4: IMO-CC Kombinatoryel Sıkıştırma Detay Diyagramı

```
Create a detailed flowchart illustrating the IMO 2023 C1 inspired combinatorial compression algorithm (Lehmer codes).

STYLE:
- Mathematical olympiad aesthetic
- Whiteboard/chalkboard hybrid look
- Purple (#9C27B0) and gold (#FFC107) color scheme
- Hand-drawn style arrows with digital precision

MAIN FLOW:

1. INPUT (rectangle with example)
   - "NTRU Polynomial: [1, 0, -1, 0, 1, 0, ..., 1]"
   - "509 coefficients total"
   - Visual: Sparse vector representation
   ↓
2. "Extract Non-Zero Elements"
   - Process box showing:
     * Position list: [0, 2, 4, ..., 508]
     * Value list: [1, -1, 1, ..., 1]
   - Count: "~127 non-zeros (sparse!)"
   ↓
3. "Create Position Permutation"
   - Mathematical explanation box:
     * "Map 509 positions to ordered sequence"
     * "Example: positions [0, 2, 4] → σ = (0, 1, 2)"
   ↓
4. LEHMER CODE CALCULATION (large detailed box)
   - Title: "Inversion Count Method"
   - Loop: "For each position pᵢ:"
     a) Count box: "lᵢ = |{j > i : σⱼ < σᵢ}|"
     b) Example trace shown:
        * Position 0: 0 inversions → l₀ = 0
        * Position 2: 1 inversion → l₁ = 1
        * Position 4: 2 inversions → l₂ = 2
   - Output: "Lehmer vector L = (l₀, l₁, ..., l₁₂₆)"
   ↓
5. "Factoradic Conversion"
   - Formula box (emphasized):
     * "Rank(σ) = Σᵢ lᵢ × (n-i)!"
     * Expanded example:
       "= l₀×126! + l₁×125! + ... + l₁₂₆×0!"
   - Visual: Stacked blocks showing factorial weights
   - Result: "Large integer (rank)"
   ↓
6. DECISION DIAMOND
   - "Rank fits in target bits?"
   - Calculate: "⌈log₂(C(509,127))⌉ ≈ 460 bits"
   - YES → Continue
   - NO → "Error: Invalid sparse structure"
   ↓
7. "Binary Packing"
   - Process showing:
     * Integer → Binary conversion
     * Bit string: "110101...001"
     * Length: 460 bits
   - Visualization: Packed byte array
   ↓
8. COMPARISON BOX (split display)
   - LEFT: "Original NTRU"
     * 509 coeffs × 2 bits = 1018 bits
     * Visual: Large rectangle
   - RIGHT: "IMO-CC Compressed"
     * 460 bits
     * Visual: Smaller rectangle
   - Arrow between showing: "54.8% reduction!"
   ↓
9. OUTPUT (rounded rectangle with metrics)
   - "Compressed Binary Data"
   - "Decompression: Reverse Lehmer → Permutation → Coefficients"
   - "Lossless: 100% recovery guaranteed"

SIDE ANNOTATIONS:
- "IMO 2023 C1 Connection" box explaining coin-flipping analogy
- "Permutation Space" visualization: C(509,127) ≈ 2^460
- "Why This Works" theory box: Sparse structure → combinatorial encoding
- Complexity note: "O(n²) worst case, O(n log n) optimized"

MATHEMATICAL BEAUTY ELEMENTS:
- Golden ratio spiral in background (faint)
- Fibonacci numbers along margins
- "Olympiad Problem → Cryptography" transformation arrow
```

---

## PROMPT 5: Komple Sistem Entegrasyonu (Poster Formatı)

```
Create a comprehensive scientific poster-style flowchart showing the complete FNM-509 Post-Quantum Cryptosystem from end to end.

LAYOUT:
- Size: A1 poster (594mm × 841mm) vertical
- Title header: "FNM-509: Fibonacci-Based Post-Quantum Lattice Cryptosystem"
- Subtitle: "Hybrid NTRU + AES-256-GCM with IMO-CC Compression"
- Three main columns with connecting flows

LEFT COLUMN - "KEY GENERATION & SETUP":
1. System Parameters Box (top)
   - N = 509 (prime)
   - q = 2048 (2¹¹)
   - p = 3 (balanced ternary)
   - Security: 256-bit

2. Fibonacci Generator Flow
   - Seed input
   - Iteration process
   - Balanced ternary output
   - Verification step

3. Key Pair Creation
   - Private key f(X)
   - Inverse computation fq
   - Public key h(X) = p·fq⋆g mod q

4. IMO-CC Compression (optional)
   - Lehmer encoding
   - Size reduction metrics

MIDDLE COLUMN - "ENCRYPTION PIPELINE":
1. Message Input
   - UTF-8 support badge
   - Example: "Merhaba! 🔐"

2. Dual-Path Processing
   - NTRU Path (left sub-column):
     * Ephemeral key
     * Blinding polynomial
     * NTRU encapsulation

   - AES Path (right sub-column):
     * Key derivation (SHA-256)
     * Nonce generation
     * AES-256-GCM encryption

3. Bundle Creation
   - 4-tuple output
   - Size calculations

4. Optional Compression
   - Before/after comparison

RIGHT COLUMN - "DECRYPTION PIPELINE":
1. Ciphertext Reception
   - Bundle unpacking
   - Component validation

2. NTRU Decapsulation
   - Multiply with private key
   - Center lifting
   - Mod p reduction

3. Key Recovery
   - Ephemeral key extraction
   - SHA-256 derivation

4. AES Decryption
   - AES-256-GCM reverse
   - Tag verification

5. Output Validation
   - GCM authentication check
   - Success/Failure branches

6. Plaintext Output
   - UTF-8 decoded message
   - Integrity confirmed

BOTTOM SECTION - "PERFORMANCE & SECURITY METRICS":
- Bar chart: Encryption time (~9.68ms avg)
- Bar chart: Key size comparison (FNM-509 vs NTRU-HPS)
- Security level indicator: Classical 2¹²⁸, Quantum 2⁶⁴
- Test results: 5/5 success rate (UTF-8, emoji, Turkish)

CONNECTING ELEMENTS:
- Thick arrows showing main data flow
- Dashed lines for optional paths
- Color-coded paths:
  * Blue: Key material
  * Green: Plaintext/encryption
  * Orange: Ciphertext/decryption
  * Purple: Compression/optimization

DECORATIVE SCIENTIFIC ELEMENTS:
- Lattice structure background (faint hexagonal grid)
- Mathematical formulas in margins
- QR code linking to GitHub repository
- TÜBİTAK 2204-A logo placeholder
- University/Institution logo placeholder

TYPOGRAPHY:
- Title: 48pt bold, blue gradient
- Section headers: 24pt, color-coded
- Body text: 12pt, dark gray
- Formulas: 11pt, LaTeX-style
- Captions: 9pt, italic

PROFESSIONAL POLISH:
- Drop shadows on boxes (subtle)
- Gradient fills (light to medium intensity)
- Icons for data types (key, lock, file, etc.)
- Legend box explaining symbols and colors
- Reference footer with key papers cited
```

---

## KULLANIM TALİMATLARI

### Görsel AI'ya Gönderme:

1. **DALL-E 3 / ChatGPT İçin:**
   - Prompt 1 veya 5'i kullanın (genel diagram)
   - "high-resolution, technical, professional" ekleyin
   - 1792x1024 boyut tercih edin

2. **Midjourney İçin:**
   - Prompt sonuna ekleyin: `--ar 2:3 --style raw --v 6 --q 2`
   - Teknik terim yoğunluğunu azaltın, görsel tanımları artırın

3. **Leonardo AI İçin:**
   - "Technical Blueprint" preset kullanın
   - Prompt 2 veya 3 gibi detaylı diagramlar için uygun

4. **Adobe Firefly İçin:**
   - "Infographic" stilini seçin
   - Vektör çıktı tercih edin

### Manuel Çizim Araçları İçin (Lucidchart, Draw.io):

Promptlardaki yapı bilgilerini şablon olarak kullanın:
- Box boyutları
- Renk kodları (#HEX)
- Arrow tipleri
- Layout spesifikasyonları

### Python ile Programatik Oluşturma:

```python
# Graphviz DOT formatı için template
# Prompt yapısını .dot dosyasına çevirin
# Ardından: dot -Tpng -o fnm509_flow.png fnm509.dot
```

---

## ÇOKTAN SEÇMELİ KULLANIM ÖNERİLERİ

**Sunuma Özel:**
- Prompt 1 (genel mimari) + Prompt 5 (poster)

**Akademik Makaleye:**
- Prompt 2 (Fibonacci detay) + Prompt 4 (IMO-CC detay)

**Teknik Dokümantasyon:**
- Prompt 3 (hibrit şifreleme) + tüm detay diagramları

**TÜBİTAK Raporu İçin:**
- Prompt 5 (poster) - Ekler bölümüne yerleştirin
- Prompt 1 - Yöntem bölümünde kullanın
