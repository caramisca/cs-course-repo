"""
Lucrare de Laborator Nr. 5 - Criptografia cu Chei Publice
Implementare completă: RSA, ElGamal, Diffie-Hellman

Autori: Mihai Caraman
Data: Noiembrie 2024
"""

import sympy
from sympy import mod_inverse, isprime, randprime, gcd
from typing import Tuple, List
import random


# Numărul prim dat în sarcină (2048 biți)
P_GIVEN = 3231700607131100730015351347782516336248805713348907517458843413926980683413621000279205636264016468545855635793533081692882902308057347262527355474246124574102620252791657297286270630032526342821314576693141422365422094111134862999165747826803423055308634905063555771221918789033272956969612974385624174123623722519734640269185579776797682301462539793305801522685873076119753243646747585546071504389684494036613049769781285429595865959756705128385213278446852292550456827287911372009893187395914337417583782600027803497319855206060753323412260325468408812003110590748428100399496695611969695624862903233807283912703

G_GIVEN = 2  # Generatorul dat


class TextConverter:
    """Utilitare pentru conversia text <-> număr conform ASCII hex."""
    
    @staticmethod
    def text_to_number(text: str) -> int:
        """
        Convertește text în număr conform cerințelor:
        1. Convertește fiecare caracter în hex ASCII
        2. Concatenează toate hex-urile
        3. Convertește rezultatul în decimal
        
        Args:
            text: Textul de convertit
            
        Returns:
            Numărul decimal reprezentând textul
        """
        # Convertește fiecare caracter în hex (fără '0x')
        hex_string = ''.join([format(ord(c), '02x') for c in text])
        # Convertește hex în decimal
        return int(hex_string, 16)
    
    @staticmethod
    def number_to_text(number: int) -> str:
        """
        Convertește număr înapoi în text.
        
        Args:
            number: Numărul de convertit
            
        Returns:
            Textul original
        """
        # Convertește numărul în hex
        hex_string = format(number, 'x')
        # Asigură-te că lungimea este pară
        if len(hex_string) % 2:
            hex_string = '0' + hex_string
        
        # Convertește fiecare pereche de cifre hex în caracter
        text = ''
        for i in range(0, len(hex_string), 2):
            text += chr(int(hex_string[i:i+2], 16))
        
        return text
    
    @staticmethod
    def display_conversion(text: str):
        """Afișează procesul de conversie detaliat."""
        print(f"\n{'='*80}")
        print("CONVERSIE TEXT → NUMĂR (conform ASCII hex)")
        print(f"{'='*80}\n")
        
        print(f"Text original: \"{text}\"")
        print(f"\nPasul 1: Conversie fiecare caracter în hex ASCII:")
        
        hex_parts = []
        for c in text:
            ascii_val = ord(c)
            hex_val = format(ascii_val, '02x')
            hex_parts.append(hex_val)
            print(f"  '{c}' → ASCII {ascii_val} → hex: {hex_val}")
        
        hex_string = ''.join(hex_parts)
        print(f"\nPasul 2: Concatenare hex: {hex_string}")
        
        number = int(hex_string, 16)
        print(f"\nPasul 3: Conversie hex → decimal:")
        print(f"  m = {number}")
        print(f"\nLungimea în biți: {number.bit_length()} biți")
        print(f"\n{'='*80}\n")
        
        return number


class RSACryptosystem:
    """
    Implementare RSA conform Sarcina 2.1
    Cerințe: n trebuie să fie de cel puțin 2048 biți
    """
    
    def __init__(self, p: int = None, q: int = None, e: int = None, bits: int = 1024):
        """
        Inițializează sistemul RSA.
        
        Args:
            p: Primul număr prim (opțional, se generează automat)
            q: Al doilea număr prim (opțional, se generează automat)
            e: Exponentul public (opțional)
            bits: Numărul de biți pentru fiecare prim (default: 1024)
        """
        self.bits = bits
        
        if p is None or q is None:
            print(f"\nGenerare prime de {bits} biți fiecare...")
            print(f"(pentru n de cel puțin {bits*2} biți)")
            self.p, self.q = self._generate_large_primes(bits)
        else:
            self.p = p
            self.q = q
        
        self.e = e
        self.n = None
        self.phi_n = None
        self.d = None
        
        self._generate_keys()
    
    def _generate_large_primes(self, bits: int) -> Tuple[int, int]:
        """
        Generează două numere prime mari pentru RSA.
        
        Args:
            bits: Numărul de biți pentru fiecare prim
            
        Returns:
            Tuplă (p, q) cu două numere prime
        """
        lower_bound = 2 ** (bits - 1)
        upper_bound = 2 ** bits - 1
        
        print(f"  Generare p de {bits} biți...")
        p = randprime(lower_bound, upper_bound)
        print(f"  ✓ p generat ({p.bit_length()} biți)")
        
        print(f"  Generare q de {bits} biți...")
        q = randprime(lower_bound, upper_bound)
        
        # Asigură-te că p ≠ q
        while p == q:
            q = randprime(lower_bound, upper_bound)
        print(f"  ✓ q generat ({q.bit_length()} biți)")
        
        return p, q
    
    def _generate_keys(self):
        """Generează cheile publice și private."""
        # Calculează n = p * q
        self.n = self.p * self.q
        
        # Calculează φ(n) = (p-1)(q-1)
        self.phi_n = (self.p - 1) * (self.q - 1)
        
        # Dacă e nu este specificat, folosește 65537 (F4 - standard RSA)
        if self.e is None:
            self.e = 65537
            # Verifică dacă e este valid
            if gcd(self.e, self.phi_n) != 1:
                # Caută un e valid
                self.e = self._find_valid_e()
        
        # Calculează d = e^(-1) mod φ(n)
        self.d = mod_inverse(self.e, self.phi_n)
    
    def _find_valid_e(self) -> int:
        """Găsește un exponent public valid."""
        for e in [3, 5, 17, 257, 65537]:
            if gcd(e, self.phi_n) == 1:
                return e
        
        # Dacă valorile standard nu funcționează, caută unul
        e = 3
        while gcd(e, self.phi_n) != 1:
            e += 2
        return e
    
    def encrypt(self, m: int) -> int:
        """
        Criptează un mesaj folosind cheia publică.
        
        Args:
            m: Mesajul (număr întreg) de criptat
            
        Returns:
            Mesajul criptat c = m^e mod n
        """
        if m >= self.n:
            raise ValueError(f"Mesajul trebuie să fie mai mic decât n")
        
        return pow(m, self.e, self.n)
    
    def decrypt(self, c: int) -> int:
        """
        Decriptează un mesaj criptat folosind cheia privată.
        
        Args:
            c: Mesajul criptat
            
        Returns:
            Mesajul original m = c^d mod n
        """
        return pow(c, self.d, self.n)
    
    def display_keys(self):
        """Afișează informații despre chei."""
        print(f"\n{'='*80}")
        print("PARAMETRI RSA")
        print(f"{'='*80}\n")
        
        print(f"Prime generate:")
        print(f"  p ({self.p.bit_length()} biți):")
        print(f"    {self.p}")
        print(f"\n  q ({self.q.bit_length()} biți):")
        print(f"    {self.q}")
        
        print(f"\nCalcule:")
        print(f"  n = p × q ({self.n.bit_length()} biți):")
        print(f"    {self.n}")
        print(f"\n  φ(n) = (p-1)(q-1) ({self.phi_n.bit_length()} biți):")
        print(f"    {self.phi_n}")
        
        print(f"\nCheie publică (e, n):")
        print(f"  e = {self.e}")
        print(f"  n ({self.n.bit_length()} biți):")
        print(f"    {self.n}")
        
        print(f"\nCheie privată (d, n):")
        print(f"  d ({self.d.bit_length()} biți):")
        print(f"    {self.d}")
        
        print(f"\nVerificare: e × d ≡ 1 (mod φ(n))")
        verification = (self.e * self.d) % self.phi_n
        print(f"  e × d mod φ(n) = {verification}")
        print(f"  ✓ Chei valide!" if verification == 1 else "  ✗ Eroare!")
        
        print(f"\n{'='*80}\n")


class ElGamalCryptosystem:
    """
    Implementare ElGamal conform Sarcina 2.2
    Folosește p și g dați în sarcină
    """
    
    def __init__(self, p: int = P_GIVEN, g: int = G_GIVEN):
        """
        Inițializează sistemul ElGamal.
        
        Args:
            p: Numărul prim (dat în sarcină)
            g: Generatorul (dat în sarcină)
        """
        self.p = p
        self.g = g
        self.x = None  # Cheia privată
        self.y = None  # Cheia publică
        
        self._generate_keys()
    
    def _generate_keys(self):
        """Generează cheile pentru ElGamal."""
        # Alege x aleatoriu din interval [2, p-2]
        self.x = random.randint(2, self.p - 2)
        
        # Calculează y = g^x mod p
        self.y = pow(self.g, self.x, self.p)
    
    def encrypt(self, m: int) -> Tuple[int, int]:
        """
        Criptează un mesaj folosind ElGamal.
        
        Args:
            m: Mesajul de criptat
            
        Returns:
            Tuplă (c1, c2) reprezentând mesajul criptat
        """
        if m >= self.p:
            raise ValueError(f"Mesajul trebuie să fie mai mic decât p")
        
        # Alege k aleatoriu din interval [2, p-2]
        k = random.randint(2, self.p - 2)
        
        # Calculează c1 = g^k mod p
        c1 = pow(self.g, k, self.p)
        
        # Calculează c2 = m * y^k mod p
        c2 = (m * pow(self.y, k, self.p)) % self.p
        
        return (c1, c2, k)  # Returnăm și k pentru demonstrație
    
    def decrypt(self, c1: int, c2: int) -> int:
        """
        Decriptează un mesaj criptat cu ElGamal.
        
        Args:
            c1: Prima parte a mesajului criptat
            c2: A doua parte a mesajului criptat
            
        Returns:
            Mesajul original
        """
        # Calculează s = c1^x mod p
        s = pow(c1, self.x, self.p)
        
        # Calculează s^(-1) mod p
        s_inv = mod_inverse(s, self.p)
        
        # Calculează m = c2 * s^(-1) mod p
        m = (c2 * s_inv) % self.p
        
        return m
    
    def display_keys(self):
        """Afișează informații despre chei."""
        print(f"\n{'='*80}")
        print("PARAMETRI ELGAMAL")
        print(f"{'='*80}\n")
        
        print(f"Parametri publici:")
        print(f"  p ({self.p.bit_length()} biți - dat în sarcină):")
        print(f"    {self.p}")
        print(f"\n  g = {self.g}")
        
        print(f"\nCheia privată:")
        print(f"  x (aleatoriu din [2, p-2]):")
        print(f"    {self.x}")
        
        print(f"\nCheia publică:")
        print(f"  y = g^x mod p:")
        print(f"    {self.y}")
        
        print(f"\n{'='*80}\n")


class DiffieHellman:
    """
    Implementare Diffie-Hellman conform Sarcina 3
    Pentru schimb de chei AES-256 (256 biți)
    """
    
    def __init__(self, p: int = P_GIVEN, g: int = G_GIVEN):
        """
        Inițializează sistemul Diffie-Hellman.
        
        Args:
            p: Numărul prim (dat în sarcină)
            g: Generatorul (dat în sarcină)
        """
        self.p = p
        self.g = g
    
    def generate_private_key(self) -> int:
        """
        Generează o cheie privată aleatorie.
        
        Returns:
            Cheia privată (număr aleatoriu din [2, p-2])
        """
        return random.randint(2, self.p - 2)
    
    def generate_public_key(self, private_key: int) -> int:
        """
        Generează cheia publică din cheia privată.
        
        Args:
            private_key: Cheia privată
            
        Returns:
            Cheia publică = g^private_key mod p
        """
        return pow(self.g, private_key, self.p)
    
    def compute_shared_secret(self, private_key: int, other_public_key: int) -> int:
        """
        Calculează secretul partajat.
        
        Args:
            private_key: Propria cheie privată
            other_public_key: Cheia publică a celuilalt participant
            
        Returns:
            Secretul partajat
        """
        return pow(other_public_key, private_key, self.p)
    
    @staticmethod
    def derive_aes256_key(shared_secret: int) -> str:
        """
        Derivă o cheie AES-256 din secretul partajat.
        
        Args:
            shared_secret: Secretul partajat calculat
            
        Returns:
            Cheia AES-256 (256 biți = 64 caractere hex)
        """
        # Convertește secretul în hex
        hex_secret = format(shared_secret, 'x')
        
        # Pentru AES-256 avem nevoie de 256 biți = 32 octeți = 64 caractere hex
        # Folosim primii 64 de caractere hex (sau padding dacă e nevoie)
        if len(hex_secret) >= 64:
            aes_key = hex_secret[:64]
        else:
            # Padding cu zero-uri la stânga
            aes_key = hex_secret.zfill(64)
        
        return aes_key


def sarcina_2_1():
    """
    Sarcina 2.1: RSA cu m = "mihaicaraman"
    n trebuie să fie de cel puțin 2048 biți
    """
    print("\n" + "="*80)
    print("SARCINA 2.1: ALGORITMUL RSA")
    print("="*80)
    
    # Textul dat
    text = "mihaicaraman"
    
    # Conversie text → număr
    converter = TextConverter()
    m = converter.display_conversion(text)
    
    # Creează sistem RSA cu n de cel puțin 2048 biți
    # Pentru n de 2048 biți, avem nevoie de p și q de câte 1024 biți fiecare
    print("Generare sistem RSA...")
    rsa = RSACryptosystem(bits=1024)  # p și q de 1024 biți → n de ~2048 biți
    
    rsa.display_keys()
    
    # Verificare cerință: n >= 2048 biți
    print(f"Verificare cerință:")
    print(f"  n are {rsa.n.bit_length()} biți")
    if rsa.n.bit_length() >= 2048:
        print(f"  ✓ Cerința satisfăcută (n >= 2048 biți)")
    else:
        print(f"  ✗ Cerința NU este satisfăcută!")
    
    # Criptare
    print(f"\n{'='*80}")
    print("CRIPTARE")
    print(f"{'='*80}\n")
    
    print(f"Mesaj original (text): \"{text}\"")
    print(f"Mesaj original (număr): m = {m}")
    print(f"Lungimea mesajului: {m.bit_length()} biți")
    
    print(f"\nCriptare: c = m^e mod n")
    c = rsa.encrypt(m)
    print(f"  c = {c}")
    print(f"  Lungimea c: {c.bit_length()} biți")
    
    # Decriptare
    print(f"\n{'='*80}")
    print("DECRIPTARE")
    print(f"{'='*80}\n")
    
    print(f"Decriptare: m' = c^d mod n")
    m_decrypted = rsa.decrypt(c)
    print(f"  m' = {m_decrypted}")
    
    # Verificare
    text_decrypted = converter.number_to_text(m_decrypted)
    
    print(f"\n{'='*80}")
    print("VERIFICARE")
    print(f"{'='*80}\n")
    
    print(f"Mesaj original (număr):  m  = {m}")
    print(f"Mesaj decriptat (număr): m' = {m_decrypted}")
    print(f"Coincid: {'✓ DA' if m == m_decrypted else '✗ NU'}")
    
    print(f"\nMesaj original (text):  \"{text}\"")
    print(f"Mesaj decriptat (text): \"{text_decrypted}\"")
    print(f"Coincid: {'✓ DA' if text == text_decrypted else '✗ NU'}")
    
    print(f"\n{'='*80}\n")
    
    return rsa, m, c


def sarcina_2_2():
    """
    Sarcina 2.2: ElGamal cu m = "mihaicaraman"
    Folosind p și g dați în sarcină
    """
    print("\n" + "="*80)
    print("SARCINA 2.2: ALGORITMUL ELGAMAL")
    print("="*80)
    
    # Textul dat
    text = "mihaicaraman"
    
    # Conversie text → număr
    converter = TextConverter()
    m = converter.display_conversion(text)
    
    # Creează sistem ElGamal cu p și g dați
    print("Generare sistem ElGamal cu p și g dați în sarcină...")
    elgamal = ElGamalCryptosystem(p=P_GIVEN, g=G_GIVEN)
    
    elgamal.display_keys()
    
    # Criptare
    print(f"{'='*80}")
    print("CRIPTARE")
    print(f"{'='*80}\n")
    
    print(f"Mesaj original (text): \"{text}\"")
    print(f"Mesaj original (număr): m = {m}")
    print(f"Lungimea mesajului: {m.bit_length()} biți")
    
    print(f"\nAlege k aleatoriu din [2, p-2]...")
    c1, c2, k = elgamal.encrypt(m)
    print(f"  k = {k}")
    
    print(f"\nCalculează:")
    print(f"  c1 = g^k mod p:")
    print(f"    {c1}")
    print(f"  c2 = m × y^k mod p:")
    print(f"    {c2}")
    
    # Decriptare
    print(f"\n{'='*80}")
    print("DECRIPTARE")
    print(f"{'='*80}\n")
    
    print(f"\nCalculează:")
    print(f"  s = c1^x mod p")
    s = pow(c1, elgamal.x, elgamal.p)
    print(f"    {s}")
    
    print(f"  s^(-1) mod p")
    s_inv = mod_inverse(s, elgamal.p)
    print(f"    {s_inv}")
    
    print(f"  m' = c2 × s^(-1) mod p")
    m_decrypted = elgamal.decrypt(c1, c2)
    print(f"    {m_decrypted}")
    
    # Verificare
    text_decrypted = converter.number_to_text(m_decrypted)
    
    print(f"\n{'='*80}")
    print("VERIFICARE")
    print(f"{'='*80}\n")
    
    print(f"Mesaj original (număr):  m  = {m}")
    print(f"Mesaj decriptat (număr): m' = {m_decrypted}")
    print(f"Coincid: {'✓ DA' if m == m_decrypted else '✗ NU'}")
    
    print(f"\nMesaj original (text):  \"{text}\"")
    print(f"Mesaj decriptat (text): \"{text_decrypted}\"")
    print(f"Coincid: {'✓ DA' if text == text_decrypted else '✗ NU'}")
    
    print(f"\n{'='*80}\n")
    
    return elgamal, m, c1, c2


def sarcina_3():
    """
    Sarcina 3: Schimb de chei Diffie-Hellman pentru AES-256
    Folosind p și g dați în sarcină
    """
    print("\n" + "="*80)
    print("SARCINA 3: SCHIMB DE CHEI DIFFIE-HELLMAN PENTRU AES-256")
    print("="*80)
    
    # Creează sistemul Diffie-Hellman
    dh = DiffieHellman(p=P_GIVEN, g=G_GIVEN)
    
    print(f"\nParametri publici (dați în sarcină):")
    print(f"  p ({P_GIVEN.bit_length()} biți):")
    print(f"    {P_GIVEN}")
    print(f"  g = {G_GIVEN}")
    
    # Alisa generează cheile sale
    print(f"\n{'='*80}")
    print("ALISA - Generare chei")
    print(f"{'='*80}\n")
    
    a = dh.generate_private_key()
    print(f"Cheie privată a (aleasă aleatoriu din [2, p-2]):")
    print(f"  a = {a}")
    
    A = dh.generate_public_key(a)
    print(f"\nCheie publică A = g^a mod p:")
    print(f"  A = {A}")
    
    # Bob generează cheile sale
    print(f"\n{'='*80}")
    print("BOB - Generare chei")
    print(f"{'='*80}\n")
    
    b = dh.generate_private_key()
    print(f"Cheie privată b (aleasă aleatoriu din [2, p-2]):")
    print(f"  b = {b}")
    
    B = dh.generate_public_key(b)
    print(f"\nCheie publică B = g^b mod p:")
    print(f"  B = {B}")
    
    # Schimb de chei publice (se transmit prin canal public)
    print(f"\n{'='*80}")
    print("SCHIMB DE CHEI PUBLICE (prin canal nesecurizat)")
    print(f"{'='*80}\n")
    
    print(f"Alisa trimite lui Bob: A")
    print(f"Bob trimite Alisei: B")
    
    # Calculul secretului partajat
    print(f"\n{'='*80}")
    print("CALCULUL SECRETULUI PARTAJAT")
    print(f"{'='*80}\n")
    
    print(f"Alisa calculează:")
    K_alice = dh.compute_shared_secret(a, B)
    print(f"  K_A = B^a mod p:")
    print(f"    {K_alice}")
    
    print(f"\nBob calculează:")
    K_bob = dh.compute_shared_secret(b, A)
    print(f"  K_B = A^b mod p:")
    print(f"    {K_bob}")
    
    # Verificare
    print(f"\n{'='*80}")
    print("VERIFICARE SECRETULUI PARTAJAT")
    print(f"{'='*80}\n")
    
    print(f"K_A == K_B: {'✓ DA' if K_alice == K_bob else '✗ NU'}")
    print(f"Secretul partajat K are {K_alice.bit_length()} biți")
    
    # Derivare cheie AES-256
    print(f"\n{'='*80}")
    print("DERIVARE CHEIE AES-256")
    print(f"{'='*80}\n")
    
    aes_key = DiffieHellman.derive_aes256_key(K_alice)
    print(f"Cheie AES-256 (256 biți = 64 caractere hex):")
    print(f"  {aes_key}")
    print(f"\nAceastă cheie poate fi folosită pentru criptare AES-256.")
    
    print(f"\n{'='*80}\n")
    
    return dh, a, b, A, B, K_alice, aes_key


def main():
    """Funcție principală - rulează toate sarcinile."""
    print("\n" + "="*80)
    print(" " * 20 + "LUCRARE DE LABORATOR NR. 5")
    print(" " * 15 + "CRIPTOGRAFIA CU CHEI PUBLICE")
    print("="*80)
    
    while True:
        print("\n" + "="*80)
        print("MENIU PRINCIPAL")
        print("="*80)
        print("\n1. Sarcina 2.1 - RSA cu m = \"mihaicaraman\" (n >= 2048 biți)")
        print("2. Sarcina 2.2 - ElGamal cu m = \"mihaicaraman\" (p și g dați)")
        print("3. Sarcina 3 - Diffie-Hellman pentru AES-256 (p și g dați)")
        print("4. Demonstrație conversie text ↔ număr")
        print("5. Rulează toate sarcinile")
        print("0. Ieșire")
        
        choice = input("\nAlegeți opțiunea (0-5): ").strip()
        
        if choice == "1":
            sarcina_2_1()
        elif choice == "2":
            sarcina_2_2()
        elif choice == "3":
            sarcina_3()
        elif choice == "4":
            text = input("\nIntroduceți textul de convertit: ").strip()
            converter = TextConverter()
            m = converter.display_conversion(text)
            text_back = converter.number_to_text(m)
            print(f"Text reconvertit: \"{text_back}\"")
            print(f"Verificare: {'✓ Corect' if text == text_back else '✗ Eroare'}")
        elif choice == "5":
            print("\n" + "="*80)
            print("RULARE COMPLETĂ - TOATE SARCINILE")
            print("="*80)
            
            sarcina_2_1()
            input("\nApăsați Enter pentru următoarea sarcină...")
            
            sarcina_2_2()
            input("\nApăsați Enter pentru următoarea sarcină...")
            
            sarcina_3()
            
            print("\n" + "="*80)
            print("✓ TOATE SARCINILE COMPLETATE")
            print("="*80)
        elif choice == "0":
            print("\nLa revedere!")
            break
        else:
            print("\n✗ Opțiune invalidă! Alegeți între 0-5.")
        
        input("\nApăsați Enter pentru a continua...")


if __name__ == "__main__":
    main()
