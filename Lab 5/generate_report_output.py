"""
Generate sample outputs for the LaTeX report
"""
from lab5_complete import TextConverter, RSACryptosystem, ElGamalCryptosystem, DiffieHellman, P_GIVEN, G_GIVEN

print("="*80)
print("SAMPLE OUTPUT FOR LABORATORY REPORT")
print("="*80)

# Text conversion example
print("\n\n1. TEXT CONVERSION EXAMPLE")
print("="*80)
text = "mihaicaraman"
converter = TextConverter()

print(f"\nText original: \"{text}\"")
print("\nPasul 1: Conversie caractere in hex ASCII:")
for c in text:
    ascii_val = ord(c)
    hex_val = format(ascii_val, '02x')
    print(f"  '{c}' -> ASCII {ascii_val} -> hex: {hex_val}")

hex_string = ''.join([format(ord(c), '02x') for c in text])
print(f"\nPasul 2: Concatenare hex: {hex_string}")

m = int(hex_string, 16)
print(f"\nPasul 3: Conversie hex -> decimal:")
print(f"  m = {m}")
print(f"  Lungime: {m.bit_length()} biti")

# RSA with small primes for demonstration
print("\n\n2. RSA EXAMPLE (with small primes for demonstration)")
print("="*80)
print("\nParametri:")
p, q, e = 61, 53, 17
print(f"  p = {p}")
print(f"  q = {q}")
print(f"  e = {e}")

n = p * q
phi_n = (p - 1) * (q - 1)
print(f"\nCalcule:")
print(f"  n = p x q = {p} x {q} = {n}")
print(f"  phi(n) = (p-1)(q-1) = {p-1} x {q-1} = {phi_n}")

from sympy import mod_inverse
d = mod_inverse(e, phi_n)
print(f"  d = e^(-1) mod phi(n) = {d}")

print(f"\nCheie publica: (e={e}, n={n})")
print(f"Cheie privata: (d={d}, n={n})")

# Encrypt small message
m_small = 123
c = pow(m_small, e, n)
m_dec = pow(c, d, n)

print(f"\nCriptare mesaj m = {m_small}:")
print(f"  c = m^e mod n = {m_small}^{e} mod {n} = {c}")
print(f"\nDecriptare:")
print(f"  m' = c^d mod n = {c}^{d} mod {n} = {m_dec}")
print(f"  Verificare: m == m' -> {m_small} == {m_dec} -> {m_small == m_dec}")

# ElGamal parameters
print("\n\n3. ELGAMAL PARAMETERS (from assignment)")
print("="*80)
print(f"\nParametru p (2048 biti):")
print(f"{P_GIVEN}")
print(f"\nGenerator g = {G_GIVEN}")
print(f"Lungime p: {P_GIVEN.bit_length()} biti")

# Diffie-Hellman example with smaller numbers
print("\n\n4. DIFFIE-HELLMAN EXAMPLE (with small p for demonstration)")
print("="*80)
p_small = 23
g_small = 5
print(f"\nParametri: p = {p_small}, g = {g_small}")

a = 6
A = pow(g_small, a, p_small)
print(f"\nAlisa:")
print(f"  Cheie privata: a = {a}")
print(f"  Cheie publica: A = g^a mod p = {g_small}^{a} mod {p_small} = {A}")

b = 15
B = pow(g_small, b, p_small)
print(f"\nBob:")
print(f"  Cheie privata: b = {b}")
print(f"  Cheie publica: B = g^b mod p = {g_small}^{b} mod {p_small} = {B}")

K_alice = pow(B, a, p_small)
K_bob = pow(A, b, p_small)
print(f"\nSecret partajat:")
print(f"  Alisa calculeaza: K_A = B^a mod p = {B}^{a} mod {p_small} = {K_alice}")
print(f"  Bob calculeaza: K_B = A^b mod p = {A}^{b} mod {p_small} = {K_bob}")
print(f"  K_A == K_B: {K_alice == K_bob}")

print("\n\n5. MESSAGE FOR 2048-BIT RSA")
print("="*80)
print(f"\nPentru RSA cu n >= 2048 biti:")
print(f"  Mesaj text: \"{text}\"")
print(f"  Mesaj numeric: {m}")
print(f"  Lungime mesaj: {m.bit_length()} biti")
print(f"  Nota: Mesajul este suficient de mic pentru orice n >= 2048 biti")
print(f"        (2048 biti pot reprezenta numere pana la ~10^616)")

print("\n" + "="*80)
print("END OF SAMPLE OUTPUT")
print("="*80)
