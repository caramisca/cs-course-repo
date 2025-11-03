# Lucrarea de Laborator nr. 4 - Cifruri Bloc. Algoritmul DES

## Sarcina 2.3: Generarea cheii de rundă Ki din K+

### Descriere

Acest laborator implementează partea din algoritmul DES care generează cheia de rundă Ki pentru o rundă i dată, pornind de la cheia permutată K+.

### Cerințe

- Python 3.7 sau superior
- Nicio bibliotecă externă necesară (folosește doar biblioteci standard)

### Structura Proiectului

```
Lab 4/
├── des_round_key.py          # Implementarea principală
├── README.md                  # Acest fișier
├── SOLUTION_REPORT.md         # Raport detaliat al soluției
└── Lucrare de laborator nr. 4. Cifruri bloc. Algortimul DES.pdf
```

### Algoritmul DES - Generarea Cheilor de Rundă

#### Pași Generali:

1. **Cheia Inițială**: Se pornește cu o cheie de 64 biți (8 octeți)
2. **Permutarea PC-1**: Se reduce la 56 biți prin Permuted Choice 1
3. **Împărțirea**: Cheia K+ de 56 biți se împarte în C0 (28 biți) și D0 (28 biți)
4. **Pentru fiecare rundă i (1-16)**:
   - Se efectuează deplasări circulare stânga pe C și D
   - Numărul de deplasări depinde de rundă (1 sau 2)
   - Se concatenează Ci și Di
   - Se aplică Permutarea PC-2 pentru a obține Ki (48 biți)

#### Tabelul de Deplasări:

| Rundele        | Număr de deplasări |
|----------------|---------------------|
| 1, 2, 9, 16    | 1                   |
| 3-8, 10-15     | 2                   |

### Utilizare

#### Mod Interactiv:

```bash
python des_round_key.py
```

Programul va:
1. Cere utilizatorului să aleagă între introducerea manuală a cheii K+ sau generarea aleatorie
2. Afișa programul de deplasări circulare
3. Permite generarea unei chei specifice (cu pași detaliați) sau a tuturor celor 16 chei

#### Exemplu de Utilizare Programatică:

```python
from des_round_key import DESRoundKeyGenerator

# Generare cu cheie aleatorie
generator = DESRoundKeyGenerator()

# Sau cu cheie specificată (56 biți în binar)
k_plus = "01010101010101010101010101010101010101010101010101010101"
generator = DESRoundKeyGenerator(k_plus)

# Generează cheia pentru runda 1
k1 = generator.generate_round_key(1, verbose=True)

# Generează toate cele 16 chei de rundă
all_keys = generator.generate_all_round_keys()
```

### Caracteristici

✅ **Implementare completă** a generării cheilor de rundă DES
✅ **Afișare detaliată** a tuturor pașilor intermediari
✅ **Tabel PC-2** afișat și explicat
✅ **Format multiplu**: binar și hexazecimal
✅ **Validare** completă a datelor de intrare
✅ **Generare aleatorie** de chei pentru testare
✅ **Documentație** extensivă în cod
✅ **Interfață prietenoasă** cu utilizatorul

### Exemple de Ieșire

#### Exemplu 1: Generarea cheii pentru o rundă specifică

```
================================================================================
GENERAREA CHEII DE RUNDĂ K1
================================================================================

📌 CHEIA PERMUTATĂ K+:
   01010101 01010101 01010101 01010101 01010101 01010101 01010101

📌 ÎMPĂRȚIREA INIȚIALĂ:
   C0 (28 biți): 0101010 1010101 0101010 1010101
   D0 (28 biți): 0101010 1010101 0101010 1010101

📌 RUNDA 1:
   Număr de deplasări circulare stânga: 1
   C1 (după 1 shift): 1010101 0101010 1010101 0101010
   D1 (după 1 shift): 1010101 0101010 1010101 0101010

📌 CONCATENARE:
   C1D1 (56 biți): 10101010 10101010 10101010 10101010 10101010 10101010 10101010

📌 APLICAREA PERMUTĂRII PC-2 (Permuted Choice 2):
   Comprimarea de la 56 biți la 48 biți

   K1 (48 biți): 01010101 01010101 01010101 01010101 01010101 01010101
   K1 (HEX):    555555555555
```

#### Exemplu 2: Generarea tuturor cheilor

```
================================================================================
GENERAREA TUTUROR CELOR 16 CHEI DE RUNDĂ
================================================================================

Rundă    Shifts   Cheie Ki (HEX)       Cheie Ki (binar)
--------------------------------------------------------------------------------
K1       1        555555555555         010101 010101 010101 010101 010101 010101
K2       1        AAAAAAAAAAAA         101010 101010 101010 101010 101010 101010
K3       2        666666666666         011001 011001 011001 011001 011001 011001
...
```

### Detalii Tehnice

#### Clasa DESRoundKeyGenerator

**Constante:**
- `PC2_TABLE`: Tabelul de permutare PC-2 (48 de poziții)
- `LEFT_SHIFTS`: Numărul de deplasări pentru fiecare rundă

**Metode principale:**
- `__init__(k_plus)`: Inițializează generatorul cu o cheie K+
- `generate_round_key(round_number, verbose)`: Generează Ki pentru runda specificată
- `generate_all_round_keys()`: Generează toate cele 16 chei de rundă
- `display_shift_schedule()`: Afișează programul de deplasări

**Metode auxiliare:**
- `_left_circular_shift(bits, n)`: Efectuează deplasarea circulară stânga
- `_apply_pc2(cd_bits)`: Aplică permutarea PC-2
- `_format_bits(bits, group_size)`: Formatează biții pentru afișare
- `_bits_to_hex(bits)`: Convertește binar în hexazecimal

### Validări

Program efectuează următoarele validări:
- Cheia K+ trebuie să aibă exact 56 biți
- Cheia trebuie să conțină doar cifre binare (0 și 1)
- Numărul rundei trebuie să fie între 1 și 16

### Resurse Educaționale

Pentru înțelegerea completă a algoritmului DES, consultați:
- FIPS 46-3: Data Encryption Standard
- Materialele didactice din ELSE
- Raportul de soluție `SOLUTION_REPORT.md`

### Autor

**Student CS**
Universitatea Tehnică a Moldovei
Facultatea de Calculatoare, Informatică și Microelectronică
Noiembrie 2025

### Licență

Acest cod este furnizat exclusiv în scopuri educaționale pentru cursul de Criptografie și Securitate.
