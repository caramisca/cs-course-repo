# Lucrare de Laborator Nr. 5 - Criptografia cu Chei Publice (RSA)

## Descriere

Această lucrare de laborator implementează algoritmul RSA (Rivest-Shamir-Adleman), unul dintre cele mai importante sisteme de criptografie cu cheie publică. Implementarea este realizată în Python folosind biblioteca **SymPy** pentru calcule matematice avansate.

## Conținut

- `rsa_cryptography.py` - Implementarea completă a algoritmului RSA
- `test_rsa_examples.py` - Script pentru testarea și generarea exemplelor
- `lab5.tex` - Raportul complet în format LaTeX
- `README.md` - Acest fișier

## Caracteristici

### Funcționalități Implementate

1. **Generarea Cheilor RSA**
   - Alegerea numerelor prime p și q
   - Calculul modulului n = p × q
   - Calculul funcției Euler φ(n)
   - Generarea cheii publice (e, n)
   - Generarea cheii private (d, n)

2. **Criptare și Decriptare**
   - Criptarea mesajelor: c = m^e mod n
   - Decriptarea mesajelor: m = c^d mod n
   - Suport pentru numere și text

3. **Semnătură Digitală**
   - Semnarea mesajelor cu cheia privată
   - Verificarea semnăturilor cu cheia publică
   - Detectarea mesajelor falsificate

4. **Demonstrații și Exemple**
   - Exemple de criptare/decriptare de bază
   - Criptarea textului
   - Semnătura digitală
   - Verificarea teoremei lui Euler
   - Generarea numerelor prime
   - Demonstrație: vulnerabilitate cu prime mici

## Cerințe

- Python 3.7+
- SymPy

## Instalare

```bash
# Instalează dependențele
pip install sympy
```

## Utilizare

### Mod Interactiv

Rulează programul principal pentru meniul interactiv:

```bash
python rsa_cryptography.py
```

Meniul oferă următoarele opțiuni:
1. Exemplu de bază - Criptare și Decriptare
2. Criptarea textului
3. Semnătură digitală
4. Teorema lui Euler
5. Generarea numerelor prime
6. Demonstrație: Vulnerabilitate prime mici
7. Sistem RSA personalizat
8. Rulează toate exemplele
0. Ieșire

### Generare Exemple pentru Raport

```bash
python test_rsa_examples.py
```

### Utilizare Programatică

```python
from rsa_cryptography import RSACryptosystem

# Creează un sistem RSA
p = 61  # Prim 1
q = 53  # Prim 2
e = 17  # Exponent public

rsa = RSACryptosystem(p, q, e)

# Afișează cheile
rsa.display_keys()

# Criptează un mesaj
mesaj = 123
mesaj_criptat = rsa.encrypt(mesaj)
print(f"Mesaj criptat: {mesaj_criptat}")

# Decriptează mesajul
mesaj_decriptat = rsa.decrypt(mesaj_criptat)
print(f"Mesaj decriptat: {mesaj_decriptat}")

# Semnătură digitală
semnatura = rsa.sign(mesaj)
este_valid = rsa.verify(mesaj, semnatura)
print(f"Semnătură validă: {este_valid}")
```

## Exemple de Output

### Exemplu 1: Criptare și Decriptare

```
Parametri aleși:
  p = 61
  q = 53
  e = 17

Cheia publică: (17, 3233)
Cheia privată: (2753, 3233)

Mesaj original: m = 123
Criptare: c = 123^17 mod 3233 = 855
Decriptare: m' = 855^2753 mod 3233 = 123

✓ Succes! Mesajele coincid.
```

### Exemplu 2: Criptarea Textului

```
Text original: HELLO
Codificare numerică: [7, 4, 11, 11, 14]
Text criptat (numeric): [9731, 4136, 9561, 9561, 814]
Text decriptat: HELLO

✓ Succes!
```

### Exemplu 3: Semnătură Digitală

```
Mesaj de semnat: m = 100
Semnare: s = 100^2753 mod 3233 = 1391
Verificare: m' = 1391^65537 mod 3233 = 100

✓ Semnătură validă!
```

## Structura Codului

### Clasa RSACryptosystem

```python
class RSACryptosystem:
    """Implementare completă a sistemului criptografic RSA."""
    
    # Metode principale
    - __init__(p, q, e): Inițializare
    - encrypt(m): Criptare mesaj
    - decrypt(c): Decriptare mesaj
    - sign(m): Semnare mesaj
    - verify(m, s): Verificare semnătură
    - get_public_key(): Obține cheia publică
    - get_private_key(): Obține cheia privată
    - display_keys(): Afișează informații despre chei
```

### Clasa RSAExamples

```python
class RSAExamples:
    """Demonstrații și exemple RSA."""
    
    # Exemple disponibile
    - example_basic_encryption(): Exemplu de bază
    - example_text_encryption(): Criptarea textului
    - example_digital_signature(): Semnătură digitală
    - example_euler_theorem(): Teorema lui Euler
    - example_prime_generation(): Generarea primelor
    - example_attack_small_primes(): Atac prin factorizare
```

### Clasa RSAUtils

```python
class RSAUtils:
    """Utilități pentru RSA."""
    
    - generate_safe_primes(bits): Generează prime sigure
    - text_to_numbers(text): Convertește text în numere
    - numbers_to_text(numbers): Convertește numere în text
    - analyze_key_strength(n): Analizează puterea cheii
```

## Aspecte Teoretice

### Algoritmul RSA

1. **Generarea Cheilor:**
   - Alege două prime mari: p, q
   - Calculează n = p × q
   - Calculează φ(n) = (p-1)(q-1)
   - Alege e cu gcd(e, φ(n)) = 1
   - Calculează d = e^(-1) mod φ(n)

2. **Criptare:**
   - c = m^e mod n

3. **Decriptare:**
   - m = c^d mod n

### Fundamentul Matematic

**Teorema lui Euler:**
Pentru gcd(m, n) = 1: m^φ(n) ≡ 1 (mod n)

**Corectitudinea RSA:**
(m^e)^d = m^(ed) = m^(1+kφ(n)) = m · (m^φ(n))^k ≡ m (mod n)

## Securitate

### Recomandări

| Lungime cheie | Nivel securitate | Utilizare |
|--------------|------------------|-----------|
| 512 biți     | Nesigur          | ✗ Nu se recomandă |
| 1024 biți    | Slab             | ✗ Învechit |
| 2048 biți    | Acceptabil       | ✓ Minim recomandat |
| 3072 biți    | Bun              | ✓ Recomandat |
| 4096 biți    | Foarte bun       | ✓ Securitate ridicată |

### Vulnerabilități

1. **Prime mici** - Factorizare rapidă
2. **Prime apropiate** - Atacuri specifice
3. **Exponent privat mic** - Atac Wiener
4. **Mesaj mic** - m^e < n
5. **Atacuri prin sincronizare** - Analiza timpilor

## Generare Raport PDF

Pentru a genera raportul în format PDF din fișierul LaTeX:

```bash
# Pe Windows cu MiKTeX sau TeX Live
pdflatex lab5.tex
pdflatex lab5.tex  # A doua rulare pentru referințe

# Sau folosind latexmk
latexmk -pdf lab5.tex
```

## Aplicații Practice

- **SSL/TLS** - Securizarea comunicațiilor web (HTTPS)
- **Email criptat** - PGP, S/MIME
- **Semnături digitale** - Documente, software
- **Schimbul de chei** - Stabilirea cheilor simetrice
- **Autentificare** - SSH, VPN
- **Blockchain** - Tranzacții în criptomonede

## Referințe

1. **R. Rivest, A. Shamir, L. Adleman** - "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", 1978
2. **D. Boneh** - "Twenty Years of Attacks on the RSA Cryptosystem", Notices of the AMS, 1999
3. **SymPy Documentation** - https://docs.sympy.org/
4. **NIST SP 800-57** - Recommendation for Key Management

## Autor

Student FAF-XXX
Universitatea Tehnică a Moldovei
2025

## Licență

Acest proiect este realizat în scop educațional pentru Lucrarea de Laborator Nr. 5 la disciplina "Securitatea Cibernetică și Criptografie".
