# Quick Reference - Cifrul Playfair

## 🚀 Start Rapid

```bash
# Rulează programul
python playfair_cipher.py

# Rulează testele
python test_playfair.py
```

---

## 📖 Comenzi Principale

### Import și Utilizare
```python
from playfair_cipher import PlayfairCipher

# Creare cipher
cipher = PlayfairCipher("CHEIAMEA123")  # min 7 caractere

# Criptare
ciphertext = cipher.encrypt("MESAJ SECRET")

# Decriptare
plaintext = cipher.decrypt(ciphertext)

# Afișare matrice
print(cipher.display_matrix())
```

---

## 🔑 Cerințe Cheie

| Parametru | Cerință | Exemplu Valid | Exemplu Invalid |
|-----------|---------|---------------|-----------------|
| Lungime minimă | 7 caractere | `SECURITATE` | `CHEIE` (5) |
| Caractere | A-Z, Ă, Â, Î, Ș, Ț | `ROMÂNIE` | `KEY123` |
| Case | Case-insensitive | `cheie` = `CHEIE` | - |

---

## 📝 Input/Output

### Criptare
```
INPUT:  Text clar (A-Z, Ă-Ț, spații, punctuație)
↓
PROCESARE: Curățare, majuscule, perechi, X pentru duble
↓
OUTPUT: Text cifrat (doar majuscule, lungime pară)
```

### Decriptare
```
INPUT:  Text cifrat (lungime pară)
↓
PROCESARE: Decriptare perechi
↓
OUTPUT: Text decriptat (cu X de padding/separare)
```

---

## ⚠️ Erori Comune

### Eroare 1: Cheie Prea Scurtă
```
❌ PlayfairCipher("SCURT")
✅ PlayfairCipher("SCURTCHEIE")
```

### Eroare 2: Caractere Invalide
```
❌ cipher.encrypt("Test 123!")  # cifre invalide
✅ cipher.encrypt("Test ABC")   # doar litere
```

### Eroare 3: Text Cifrat Impar
```
❌ cipher.decrypt("ABC")  # 3 caractere
✅ cipher.decrypt("ABCD") # 4 caractere
```

---

## 🔤 Alfabetul Românesc

```
31 litere: A Ă Â B C D E F G H I Î J K L M N O P Q R S Ș T Ț U V W X Y Z
```

**Matrice:** 6×6 (36 poziții, 31 folosite, 5 padding)

---

## 🎯 Reguli Playfair

### 1️⃣ Aceeași Linie → Deplasare Dreapta
```
[A B C D]
 ↓ ↓
A B → B C
```

### 2️⃣ Aceeași Coloană → Deplasare Jos
```
[A]
[B]
[C]
 ↓
A → B
B → C
```

### 3️⃣ Dreptunghi → Schimb Coloane
```
[A . . B]
[C . . D]
 ↓   ↓
AB → BD
CD → CA
```

---

## 🧪 Teste Rapide

```bash
# Toate testele
python test_playfair.py

# Doar demonstrația
python -c "from test_playfair import run_demonstration; run_demonstration()"

# Test specific
python -m unittest test_playfair.TestPlayfairCipher.test_basic_encryption_decryption
```

---

## 📊 Exemple Rapide

### Exemplu 1: Basic
```python
cipher = PlayfairCipher("TESTCHEIE")
result = cipher.encrypt("HELLO")
# result: text cifrat
```

### Exemplu 2: Românesc
```python
cipher = PlayfairCipher("ROMÂNIAFRUMOAS" + "Ă")
result = cipher.encrypt("ȚARĂ FRUMOASĂ")
# result: text cu diacritice criptat
```

### Exemplu 3: Litere Duble
```python
cipher = PlayfairCipher("CRYPTOKEY")
result = cipher.encrypt("MESAJULLA")
# LL → LXL automat
```

---

## 🐛 Debugging

### Verifică Matricea
```python
cipher = PlayfairCipher("CHEIA")
print(cipher.display_matrix())
```

### Verifică Poziții
```python
print(cipher.positions)
# {'A': (0, 1), 'B': (0, 2), ...}
```

### Test Rapid
```python
text = "TEST"
encrypted = cipher.encrypt(text)
decrypted = cipher.decrypt(encrypted)
assert text.replace(" ", "") in decrypted
```

---

## 💡 Tips

1. **Chei lungi** sunt mai sigure
2. **X** este folosit pentru separare și padding
3. **Spațiile** se adaugă manual la final
4. **Diacriticele** sunt suportate complet
5. **Case-insensitive** - majuscule sau minuscule OK

---

## 📚 Documentație Completă

- **README.md** - Documentație completă
- **EXAMPLES.md** - Exemple detaliate
- **SOLUTION_REPORT.md** - Raport tehnic
- **conditions.txt** - Cerințe laborator

---

## 🆘 Ajutor Rapid

```python
# Ajutor în Python
help(PlayfairCipher)
help(PlayfairCipher.encrypt)

# Documentație
python -c "from playfair_cipher import PlayfairCipher; help(PlayfairCipher)"
```

---

## ✅ Checklist Implementare

- [x] Alfabetul românesc (31 litere)
- [x] Matrice 6×6
- [x] Validare cheie (min 7)
- [x] Validare caractere
- [x] Criptare
- [x] Decriptare
- [x] Litere duble (X)
- [x] Padding impar (X)
- [x] UI interactivă
- [x] Teste (16+)
- [x] Documentație

---

**Autor:** Student #3  
**Data:** 29 Octombrie 2025  
**Versiune:** 1.0 - Professional Implementation
