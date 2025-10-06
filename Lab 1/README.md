# Caesar Cipher Implementation - Laboratory Report

## Lucrare de Laborator nr. 1 - Cifrul Cezar

### Student Information
- **Course**: Cryptography and Information Security
- **Laboratory**: 1
- **Subject**: Caesar Cipher Implementation
- **Date**: October 2025

---

## Overview

This laboratory work implements a comprehensive Caesar Cipher system with the following capabilities:

1. **Text Encryption** - Convert plaintext to ciphertext using Caesar's algorithm
2. **Text Decryption** - Convert ciphertext back to plaintext with known key
3. **Cryptanalysis** - Break Caesar cipher without knowing the key
4. **Frequency Analysis** - Analyze character distributions in text

## Theory

### Caesar Cipher Algorithm

The Caesar cipher is one of the simplest encryption techniques, named after Julius Caesar who used it for military communications. It works by shifting each letter in the plaintext by a fixed number of positions in the alphabet.

**Mathematical Formula:**
- Encryption: `E(x) = (x + k) mod 26`
- Decryption: `D(x) = (x - k) mod 26`

Where:
- `x` = position of plaintext letter (0-25)
- `k` = shift value (key)
- `mod 26` = modulo operation for alphabet wrapping

### Example
With shift = 3:
- A → D, B → E, C → F, ..., X → A, Y → B, Z → C
- "HELLO" → "KHOOR"

## Implementation Details

### 1. CaesarCipher Class

The main cipher implementation with the following methods:

#### `__init__(self, shift=3, alphabet=None)`
- Initializes the cipher with a shift value
- Supports custom alphabets
- Automatically handles modulo operations

#### `encrypt(self, plaintext, preserve_case=True)`
- Encrypts text using the Caesar algorithm
- Preserves case and non-alphabetic characters
- Returns the encrypted ciphertext

#### `decrypt(self, ciphertext, preserve_case=True)`
- Decrypts text by reversing the shift
- Maintains original formatting
- Returns the decrypted plaintext

### 2. CaesarCryptoanalysis Class

Advanced cryptanalysis tools for breaking the cipher:

#### Frequency Analysis
- Calculates character frequency distributions
- Compares against expected English language patterns
- Uses chi-squared statistical testing

#### Brute Force Attack
- Tests all 26 possible shift values
- Ranks results by likelihood using statistical analysis
- Returns most probable decryptions

#### Chi-Squared Scoring
- Measures how well decrypted text matches English
- Lower scores indicate better language fit
- Based on known English letter frequencies

## Key Features

### 🔐 Security Features
- Proper key validation and normalization
- Secure handling of edge cases
- Protection against common implementation vulnerabilities

### 📊 Analysis Capabilities
- Statistical frequency analysis
- Automated key discovery
- Quality scoring of decryption attempts

### 🛠️ Usability Features
- Interactive command-line interface
- File input/output support
- Comprehensive error handling
- Extensive test coverage

### 🎯 Professional Quality
- Type hints and documentation
- Modular, object-oriented design
- Following Python best practices
- Comprehensive unit tests

## Usage Examples

### Command Line Usage

```bash
# Interactive mode
python caesar_cipher.py

# Encrypt text
python caesar_cipher.py --mode encrypt --text "Hello World" --shift 5

# Decrypt text
python caesar_cipher.py --mode decrypt --text "Mjqqt Btwqi" --shift 5

# Break unknown cipher
python caesar_cipher.py --mode break --text "Mjqqt Btwqi"

# Process files
python caesar_cipher.py --mode encrypt --file input.txt --output encrypted.txt --shift 3
```

### Python API Usage

```python
from caesar_cipher import CaesarCipher, CaesarCryptoanalysis

# Basic encryption/decryption
cipher = CaesarCipher(shift=3)
encrypted = cipher.encrypt("Hello World")
decrypted = cipher.decrypt(encrypted)

# Cryptanalysis
analyzer = CaesarCryptoanalysis()
results = analyzer.brute_force_attack("Khoor Zruog")
best_guess = results[0][1]  # Most likely plaintext
```

## Test Results

The implementation includes comprehensive tests covering:

### Unit Tests
- ✅ Basic encryption/decryption functionality
- ✅ Case preservation and special character handling
- ✅ Alphabet wrapping and edge cases
- ✅ Various shift values (0-25)
- ✅ Empty string and error handling

### Cryptanalysis Tests
- ✅ Frequency analysis accuracy
- ✅ Chi-squared scoring correctness
- ✅ Brute force attack completeness
- ✅ Key discovery for known plaintexts

### Integration Tests
- ✅ Encrypt-decrypt roundtrip verification
- ✅ End-to-end cryptanalysis workflows
- ✅ File I/O operations
- ✅ Command-line interface functionality

## Security Analysis

### Strengths
1. **Simplicity** - Easy to implement and understand
2. **Fast execution** - Minimal computational requirements
3. **Educational value** - Good introduction to cryptographic concepts

### Weaknesses
1. **Limited keyspace** - Only 25 meaningful keys
2. **Frequency patterns** - Preserves letter frequency distributions
3. **No diffusion** - Each character encrypted independently
4. **Easily breakable** - Vulnerable to frequency analysis

### Modern Security Assessment
- **Security Level**: ❌ Cryptographically broken
- **Practical Use**: ⚠️ Educational/toy cipher only
- **Resistance to**: 
  - Brute force: ❌ Trivial (25 attempts maximum)
  - Frequency analysis: ❌ Vulnerable
  - Known plaintext: ❌ Immediately broken

## Cryptanalysis Techniques Implemented

### 1. Brute Force Attack
- **Method**: Try all 26 possible shifts
- **Time Complexity**: O(n) where n = 26
- **Success Rate**: 100% for valid Caesar ciphers

### 2. Frequency Analysis
- **Method**: Compare letter frequencies to English patterns
- **Statistical Tool**: Chi-squared goodness of fit test
- **Effectiveness**: High for texts > 100 characters

### 3. Index of Coincidence
- **Purpose**: Detect if cipher is monoalphabetic
- **Formula**: IC = Σ(fi(fi-1))/(N(N-1))
- **English IC**: ≈ 0.067

## Laboratory Conclusions

### Educational Objectives Met ✅
1. **Understanding classical cryptography principles**
2. **Implementing encryption/decryption algorithms**
3. **Learning cryptanalysis techniques**
4. **Exploring statistical analysis in cryptography**
5. **Professional software development practices**

### Key Learning Points
1. **Algorithm Implementation**: Successfully created working Caesar cipher
2. **Cryptanalysis Skills**: Developed automated breaking techniques
3. **Statistical Analysis**: Applied frequency analysis to cipher breaking
4. **Security Awareness**: Understood limitations of classical ciphers
5. **Programming Practices**: Used professional development methodologies

### Practical Applications
- **Historical Cryptography**: Understanding ancient encryption methods
- **Forensics**: Analyzing simple substitution ciphers
- **Education**: Teaching basic cryptographic concepts
- **Puzzle Solving**: Recreational cryptogram solving

### Future Enhancements
1. **Extended Alphabets**: Support for non-English languages
2. **Bigram Analysis**: More sophisticated frequency techniques
3. **GUI Interface**: User-friendly graphical interface
4. **Performance Optimization**: Faster processing for large texts
5. **Advanced Ciphers**: Implementation of Vigenère, Playfair, etc.

---

## File Structure

```
Lab 1/
├── caesar_cipher.py      # Main implementation
├── test_caesar.py        # Test suite and demonstrations
├── README.md            # This documentation
└── examples/            # Sample input/output files
```

## Requirements

- Python 3.6 or higher
- No external dependencies required
- Optional: `argparse` for command-line interface (included in Python standard library)

---

**Note**: This implementation is for educational purposes. The Caesar cipher provides no security against modern cryptanalysis and should never be used for protecting sensitive information.