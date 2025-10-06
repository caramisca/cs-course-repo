# Caesar Cipher Examples

This directory contains example input and output files for the Caesar cipher implementation.

## Files

### plaintext.txt
- Original text for encryption testing
- Contains comprehensive English text with good letter distribution
- Useful for frequency analysis demonstrations

### ciphertext_shift3.txt
- Result of encrypting plaintext.txt with shift=3
- Can be used for decryption testing
- Good example for cryptanalysis demonstrations

## Usage Examples

### Encrypt the plaintext file:
```bash
python ../caesar_cipher.py --mode encrypt --file plaintext.txt --output encrypted_output.txt --shift 7
```

### Decrypt the ciphertext file:
```bash
python ../caesar_cipher.py --mode decrypt --file ciphertext_shift3.txt --output decrypted_output.txt --shift 3
```

### Break the cipher without knowing the key:
```bash
python ../caesar_cipher.py --mode break --file ciphertext_shift3.txt
```

### Compare different shift values:
```bash
# Create ciphertexts with different shifts
python ../caesar_cipher.py --mode encrypt --file plaintext.txt --output cipher_shift5.txt --shift 5
python ../caesar_cipher.py --mode encrypt --file plaintext.txt --output cipher_shift13.txt --shift 13
python ../caesar_cipher.py --mode encrypt --file plaintext.txt --output cipher_shift21.txt --shift 21
```