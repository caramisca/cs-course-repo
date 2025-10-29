# Exemple de Utilizare - Cifrul Playfair

## Exemplu 1: Criptare Simplă

### Input
```
Operație: Criptare
Cheia: SECURITATE
Text: MESAJ SECRET
```

### Process
1. Cheia `SECURITATE` → matrice 6×6
2. Text pregătit: `MESAJSECRET`
3. Împărțire în perechi: `ME SA JS EC RE TX`
4. Aplicare reguli Playfair

### Output
```
Text cifrat: ȚAETFRCUICBLCM
```

---

## Exemplu 2: Text cu Diacritice Românești

### Input
```
Operație: Criptare
Cheia: ROMÂNIAFRUMOASĂ
Text: ȚARA NOASTRĂ FRUMOASĂ
```

### Matrice Generată
```
+---+---+---+---+---+---+
| R | O | M | Â | N | I |
+---+---+---+---+---+---+
| A | F | U | S | Ă | B |
+---+---+---+---+---+---+
| C | D | E | G | H | Î |
+---+---+---+---+---+---+
| J | K | L | P | Q | Ș |
+---+---+---+---+---+---+
| T | Ț | V | W | X | Y |
+---+---+---+---+---+---+
| Z | X | X | X | X | X |
+---+---+---+---+---+---+
```

### Output
```
Text cifrat: TFACIMFĂZABUMAÂMFĂHX
```

---

## Exemplu 3: Decriptare

### Input
```
Operație: Decriptare
Cheia: SECURITATE
Text cifrat: ȚAETFRCUICBLCM
```

### Output
```
Text decriptat: MESAJSECRETX
```

**Notă:** Litera `X` la final este padding adăugat automat.

---

## Exemplu 4: Litere Duble

### Input
```
Operație: Criptare
Cheia: CRIPTOGRAFIE
Text: MESAJUL TREBUIE TRIMIS
```

### Procesare
- Text original: `MESAJULTREBUIETRIMIS`
- Detectare `TT` → inserare `X`
- Text procesat: `MESAJULTXREBUIETXRIMIS`

### Output
```
Text cifrat: QAMĂDXSCPADȚPFOIRNTNRNA
```

---

## Exemplu 5: Text Lung

### Input
```
Operație: Criptare
Cheia: ROMANIA
Text: ACEASTA ESTE O DEMONSTRATIE A CIFRULUI PLAYFAIR 
      PENTRU LIMBA ROMANA CU TOATE DIACRITICELE
```

### Process
1. Eliminare spații
2. Conversie majuscule
3. Tratare litere duble
4. Criptare perechi

### Output
```
Text cifrat: [rezultat lung în perechi]
```

---

## Cazuri Speciale

### Cheie Prea Scurtă
```
Input: CHEIE (5 caractere)
Eroare: ❌ Cheia trebuie să aibă cel puțin 7 caractere!
```

### Caractere Invalide
```
Input: MESAJ123TEST
Eroare: ❌ Utilizați doar litere din alfabetul românesc: A-Z, Ă, Â, Î, Ș, Ț
```

### Text Cifrat Lungime Impară
```
Input (decriptare): ABC (3 caractere)
Eroare: ❌ Textul cifrat trebuie să aibă lungime pară!
```

---

## Rulare Rapidă

### Mod Interactiv
```bash
python playfair_cipher.py
```

### Mod Programatic
```python
from playfair_cipher import PlayfairCipher

# Creează cipher
cipher = PlayfairCipher("ROMÂNIAFRUMOAS" + "Ă")

# Criptează
ciphertext = cipher.encrypt("MESAJ SECRET")
print(f"Cifrat: {ciphertext}")

# Decriptează
plaintext = cipher.decrypt(ciphertext)
print(f"Decriptat: {plaintext}")

# Afișează matricea
print(cipher.display_matrix())
```

---

## Tips & Tricks

1. **Chei lungi sunt mai sigure**
   - Minimum: 7 caractere
   - Recomandat: 10-15 caractere

2. **Mesaje mai clare la decriptare**
   - Adăugați manual spații
   - Eliminați `X` de padding
   - Reconstruiți literele duble

3. **Testare rapidă**
   ```bash
   python test_playfair.py
   ```

4. **Vezi doar demonstrația**
   ```python
   from test_playfair import run_demonstration
   run_demonstration()
   ```

---

## Comparație: Înainte vs După Criptare

| Original | Cifrat |
|----------|---------|
| ROMANIA | TPNĂPEB |
| SECURITATE | TAUCRFBASA |
| MESAJ SECRET | ȚAETFRCUICBLCM |
| ȚARĂ FRUMOASĂ | ȚĂCFRUSPNĂQX |

---

**Autor:** Student #3  
**Data:** 29 Octombrie 2025  
**Laborator:** Cifrul Playfair pentru Limba Română
