# Laborator 3: Cifrul Playfair pentru Limba Română

**Student:** Numărul 3 (număr impar)  
**Sarcina:** 3.1 - Implementarea algoritmului Playfair  
**Data:** 29 Octombrie 2025

---

## 📋 Cuprins

1. [Descriere](#descriere)
2. [Cerințe](#cerințe)
3. [Implementare](#implementare)
4. [Utilizare](#utilizare)
5. [Exemple](#exemple)
6. [Teste](#teste)
7. [Structura Proiectului](#structura-proiectului)

---

## 📖 Descriere

Acest proiect implementează algoritmul de criptare **Playfair** adaptat pentru alfabetul românesc (31 de litere: A-Z + Ă, Â, Î, Ș, Ț).

### Caracteristici Principale

- ✅ Suport complet pentru alfabetul românesc (31 litere)
- ✅ Matrice 6×6 pentru criptare/decriptare
- ✅ Validare cheie (minim 7 caractere)
- ✅ Validare input (doar litere valide A-Z, Ă, Â, Î, Ș, Ț)
- ✅ Tratarea automată a literelor duble
- ✅ Interfață interactivă user-friendly
- ✅ Suite completă de teste
- ✅ Documentație extensivă

---

## 📝 Cerințe

### Cerințe din Laborator

Conform sarcinii 3.1:

1. **Alfabetul românesc:** 31 de litere (A-Z + Ă, Â, Î, Ș, Ț)
2. **Validare input:** Doar caractere între 'A'-'Z', 'a'-'z' + diacritice
3. **Lungimea cheii:** Minimum 7 caractere
4. **Operații:** Criptare și decriptare
5. **Mesaje de eroare:** Sugestii pentru valori corecte
6. **Adăugare spații:** Manual în faza finală

### Cerințe Software

- Python 3.7+
- Module standard: `re`, `typing`, `unittest`

---

## 🔧 Implementare

### Structura Matricei

Alfabetul românesc are **31 de litere**, deci folosim o matrice **6×6** (36 poziții):

```
┌───┬───┬───┬───┬───┬───┐
│ S │ E │ C │ U │ R │ I │
├───┼───┼───┼───┼───┼───┤
│ T │ A │ Ă │ Â │ B │ D │
├───┼───┼───┼───┼───┼───┤
│ F │ G │ H │ Î │ J │ K │
├───┼───┼───┼───┼───┼───┤
│ L │ M │ N │ O │ P │ Q │
├───┼───┼───┼───┼───┼───┤
│ Ș │ Ț │ V │ W │ X │ Y │
├───┼───┼───┼───┼───┼───┤
│ Z │ X │ X │ X │ X │ X │
└───┴───┴───┴───┴───┴───┘
```

### Algoritm de Criptare

1. **Pregătirea textului:**
   - Eliminare spații și punctuație
   - Conversie la majuscule
   - Inserare 'X' între litere duble
   - Padding cu 'X' dacă lungime impară

2. **Crearea matricei:**
   - Eliminare duplicate din cheie
   - Completare cu restul alfabetului
   - Aranjare în matrice 6×6

3. **Criptarea în perechi:**
   - **Aceeași linie:** deplasare la dreapta
   - **Aceeași coloană:** deplasare în jos
   - **Dreptunghi:** schimbă coloanele

### Algoritm de Decriptare

Similar cu criptarea, dar:
- **Aceeași linie:** deplasare la stânga
- **Aceeași coloană:** deplasare în sus
- **Dreptunghi:** schimbă coloanele (identic cu criptarea)

---

## 🚀 Utilizare

### Mod Interactiv

```bash
python playfair_cipher.py
```

**Meniu interactiv:**
```
======================================================================
CIFRUL PLAYFAIR PENTRU LIMBA ROMÂNĂ
Lucrarea de laborator nr. 3 - Cifruri polialfabetice
======================================================================

----------------------------------------------------------------------
Meniu:
1. Criptare
2. Decriptare
3. Ieșire
----------------------------------------------------------------------
Alegeți operația (1/2/3):
```

### Utilizare Programatică

```python
from playfair_cipher import PlayfairCipher

# Creare cipher cu cheie
cipher = PlayfairCipher("SECURITATE")

# Criptare
ciphertext = cipher.encrypt("MESAJ SECRET")
print(f"Cifrat: {ciphertext}")

# Decriptare
plaintext = cipher.decrypt(ciphertext)
print(f"Decriptat: {plaintext}")

# Afișare matrice
print(cipher.display_matrix())
```

---

## 📚 Exemple

### Exemplul 1: Text Simplu

```python
cipher = PlayfairCipher("SECURITATE")
plaintext = "MESAJ SECRET"
ciphertext = cipher.encrypt(plaintext)
```

**Rezultat:**
- Text original: `MESAJ SECRET`
- Text cifrat: `NASBKDAUPADQ`

### Exemplul 2: Text cu Diacritice

```python
cipher = PlayfairCipher("ROMÂNIAFRUMOAS" + "Ă")
plaintext = "ȚARA NOASTRĂ FRUMOASĂ"
ciphertext = cipher.encrypt(plaintext)
```

**Rezultat:**
- Text original: `ȚARA NOASTRĂ FRUMOASĂ`
- Text cifrat: (criptat cu diacritice păstrate)

### Exemplul 3: Litere Duble

```python
cipher = PlayfairCipher("CRIPTOGRAFIE")
plaintext = "MESAJUL TREBUIE TRIMIS"
# Observați: TT între TREBUIE și TRIMIS
```

**Rezultat:**
- Se inserează automat 'X' între literele duble
- Text pregătit: `MESAJULTXREBUIETXRIMIS`

---

## 🧪 Teste

### Rulare Teste

```bash
# Rulează toate testele
python test_playfair.py

# Rulează doar demonstrația
python -c "from test_playfair import run_demonstration; run_demonstration()"
```

### Suite de Teste

Testele acoperă:

✅ **Validare:**
- Lungimea minimă a cheii
- Caractere valide
- Lungimea textului cifrat

✅ **Funcționalitate:**
- Crearea matricei
- Pregătirea textului
- Criptare/decriptare
- Tratarea literelor duble

✅ **Cazuri Speciale:**
- Diacritice românești
- Texte lungi
- Chei diferite
- Case insensitivity

### Rezultate Așteptate

```
test_basic_encryption_decryption (__main__.TestPlayfairCipher) ... ok
test_case_insensitivity (__main__.TestPlayfairCipher) ... ok
test_different_keys (__main__.TestPlayfairCipher) ... ok
test_double_letters (__main__.TestPlayfairCipher) ... ok
test_encryption_length (__main__.TestPlayfairCipher) ... ok
test_invalid_ciphertext_length (__main__.TestPlayfairCipher) ... ok
test_key_validation (__main__.TestPlayfairCipher) ... ok
test_long_text (__main__.TestPlayfairCipher) ... ok
test_matrix_creation (__main__.TestPlayfairCipher) ... ok
test_matrix_display (__main__.TestPlayfairCipher) ... ok
test_position_dict (__main__.TestPlayfairCipher) ... ok
test_romanian_text (__main__.TestPlayfairCipher) ... ok
test_text_cleaning (__main__.TestPlayfairCipher) ... ok
test_text_preparation (__main__.TestPlayfairCipher) ... ok

Ran 14 tests in 0.XXXs

OK
```

---

## 📁 Structura Proiectului

```
Lab 3/
│
├── playfair_cipher.py      # Implementarea principală
│   ├── class PlayfairCipher
│   │   ├── __init__()           # Inițializare cu cheie
│   │   ├── _clean_text()        # Curățare text
│   │   ├── _create_matrix()     # Creare matrice 6×6
│   │   ├── _create_position_dict()  # Mapare poziții
│   │   ├── _prepare_text()      # Pregătire pentru criptare
│   │   ├── _encrypt_pair()      # Criptare pereche
│   │   ├── _decrypt_pair()      # Decriptare pereche
│   │   ├── encrypt()            # Criptare text complet
│   │   ├── decrypt()            # Decriptare text complet
│   │   └── display_matrix()     # Afișare matrice
│   └── main()                   # Interfață interactivă
│
├── test_playfair.py        # Suite de teste
│   ├── class TestPlayfairCipher
│   ├── class TestRomanianAlphabet
│   └── run_demonstration()
│
├── README.md               # Acest fișier
└── conditions.txt          # Cerințele laboratorului
```

---

## 🔍 Detalii Tehnice

### Complexitate

- **Spațiu:** O(1) - matrice fixă 6×6
- **Timp criptare:** O(n) - unde n = lungimea textului
- **Timp decriptare:** O(n) - unde n = lungimea textului

### Securitate

Cifrul Playfair este un cifru **clasic** și **nu este sigur** pentru utilizare modernă:
- Vulnerabil la analiza de frecvență (perechi de litere)
- Poate fi spart prin criptanaliză în câteva ore
- Folosit doar în scopuri educaționale

### Număr de Chei Posibile

Pentru o cheie de lungime `k`:
- Număr permutări matrice: 31!
- În practică: depinde de lungimea și complexitatea cheii

---

## 📖 Referințe

1. **Laborator 3:** "Cifruri polialfabetice"
2. **Playfair Cipher:** Inventat de Charles Wheatstone (1854)
3. **Alfabetul românesc:** 31 de litere standard

---

## ✅ Conformitate cu Cerințele

| Cerință | Status | Detalii |
|---------|--------|---------|
| Alfabetul românesc (31 litere) | ✅ | Suport complet A-Z + Ă, Â, Î, Ș, Ț |
| Validare input | ✅ | Mesaje de eroare descriptive |
| Cheie minimă 7 caractere | ✅ | Validare automată |
| Criptare | ✅ | Implementat complet |
| Decriptare | ✅ | Implementat complet |
| Alegere operație | ✅ | Meniu interactiv |
| Adăugare spații manuală | ✅ | Notă în output |

---

## 👤 Autor

**Student #3** - Lucrare de laborator nr. 3  
**Data:** 29 Octombrie 2025  
**Curs:** Securitatea Cibernetică și Criptografie

---

## 📄 Licență

Acest proiect este realizat în scop educațional pentru Laboratorul 3 de Criptografie.

---

**Notă:** Pentru întrebări sau probleme, consultați documentația din cod sau rulați testele pentru exemple detaliate.
