"""
Lucrare de Laborator Nr. 5 - Criptografia cu Chei Publice
Algoritmul RSA - Implementare folosind SymPy

Acest modul implementează algoritmul RSA pentru criptarea și decriptarea mesajelor,
inclusiv generarea cheilor, operații de criptare/decriptare și diverse demonstrații.
"""

import sympy
from sympy import mod_inverse, isprime, nextprime, primerange
from typing import Tuple, List
import random


class RSACryptosystem:
    """
    Implementare completă a sistemului criptografic RSA.
    
    Această clasă oferă funcționalități complete pentru:
    - Generarea perechii de chei (publică și privată)
    - Criptarea mesajelor
    - Decriptarea mesajelor
    - Semnătura digitală
    - Demonstrații educaționale
    """
    
    def __init__(self, p: int = None, q: int = None, e: int = None):
        """
        Inițializează sistemul RSA.
        
        Args:
            p: Primul număr prim
            q: Al doilea număr prim
            e: Exponentul public (opțional)
        """
        self.p = p
        self.q = q
        self.e = e
        self.n = None
        self.phi_n = None
        self.d = None
        
        if p and q:
            self._generate_keys()
    
    def _generate_keys(self):
        """Generează cheile publice și private."""
        # Calculează n = p * q
        self.n = self.p * self.q
        
        # Calculează φ(n) = (p-1)(q-1)
        self.phi_n = (self.p - 1) * (self.q - 1)
        
        # Dacă e nu este specificat, alege unul standard
        if self.e is None:
            self.e = 65537  # Valoare standard pentru e
            # Verifică dacă e este valid
            if sympy.gcd(self.e, self.phi_n) != 1:
                # Caută un e valid
                self.e = self._find_valid_e()
        
        # Calculează d = e^(-1) mod φ(n)
        self.d = mod_inverse(self.e, self.phi_n)
    
    def _find_valid_e(self) -> int:
        """Găsește un exponent public valid."""
        for e in [3, 5, 17, 257, 65537]:
            if sympy.gcd(e, self.phi_n) == 1:
                return e
        
        # Dacă valorile standard nu funcționează, caută unul
        e = 3
        while sympy.gcd(e, self.phi_n) != 1:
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
            raise ValueError(f"Mesajul {m} trebuie să fie mai mic decât n={self.n}")
        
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
    
    def sign(self, m: int) -> int:
        """
        Semnează un mesaj folosind cheia privată.
        
        Args:
            m: Mesajul de semnat
            
        Returns:
            Semnătura s = m^d mod n
        """
        return pow(m, self.d, self.n)
    
    def verify(self, m: int, s: int) -> bool:
        """
        Verifică o semnătură digitală folosind cheia publică.
        
        Args:
            m: Mesajul original
            s: Semnătura de verificat
            
        Returns:
            True dacă semnătura este validă
        """
        return pow(s, self.e, self.n) == m
    
    def get_public_key(self) -> Tuple[int, int]:
        """Returnează cheia publică (e, n)."""
        return (self.e, self.n)
    
    def get_private_key(self) -> Tuple[int, int]:
        """Returnează cheia privată (d, n)."""
        return (self.d, self.n)
    
    def display_keys(self):
        """Afișează informații despre chei."""
        print(f"\n{'='*80}")
        print("INFORMAȚII DESPRE CHEILE RSA")
        print(f"{'='*80}\n")
        
        print(f"Parametri inițiali:")
        print(f"  p = {self.p}")
        print(f"  q = {self.q}")
        print(f"\nCalcule:")
        print(f"  n = p × q = {self.p} × {self.q} = {self.n}")
        print(f"  φ(n) = (p-1)(q-1) = {self.p-1} × {self.q-1} = {self.phi_n}")
        print(f"\nCheia publică:")
        print(f"  e = {self.e}")
        print(f"  n = {self.n}")
        print(f"  Cheie publică: ({self.e}, {self.n})")
        print(f"\nCheia privată:")
        print(f"  d = e^(-1) mod φ(n) = {self.d}")
        print(f"  n = {self.n}")
        print(f"  Cheie privată: ({self.d}, {self.n})")
        print(f"\nVerificare:")
        print(f"  e × d mod φ(n) = {self.e} × {self.d} mod {self.phi_n} = {(self.e * self.d) % self.phi_n}")
        print(f"  ✓ Verificare reușită!" if (self.e * self.d) % self.phi_n == 1 else "  ✗ Eroare!")
        print(f"\n{'='*80}\n")


class RSAExamples:
    """Clase pentru exemple și demonstrații RSA."""
    
    @staticmethod
    def example_basic_encryption():
        """Exemplu de bază de criptare și decriptare."""
        print("\n" + "="*80)
        print("EXEMPLUL 1: CRIPTARE ȘI DECRIPTARE DE BAZĂ")
        print("="*80 + "\n")
        
        # Parametri mici pentru demonstrație
        p = 61
        q = 53
        e = 17
        
        print(f"Parametri aleși:")
        print(f"  p = {p}")
        print(f"  q = {q}")
        print(f"  e = {e}")
        
        # Creează sistemul RSA
        rsa = RSACryptosystem(p, q, e)
        rsa.display_keys()
        
        # Mesaj de criptat
        m = "mihaicaraman"
        print(f"Mesaj original: m = {m}")
        
        # Criptare
        c = rsa.encrypt(m)
        print(f"\nCriptare:")
        print(f"  c = m^e mod n = {m}^{e} mod {rsa.n} = {c}")
        
        # Decriptare
        m_decrypted = rsa.decrypt(c)
        print(f"\nDecriptare:")
        print(f"  m' = c^d mod n = {c}^{rsa.d} mod {rsa.n} = {m_decrypted}")
        
        # Verificare
        print(f"\nVerificare:")
        print(f"  Mesaj original: {m}")
        print(f"  Mesaj decriptat: {m_decrypted}")
        print(f"  ✓ Succes! Mesajele coincid." if m == m_decrypted else "  ✗ Eroare!")
        print(f"\n{'='*80}\n")
        
        return rsa
    
    @staticmethod
    def example_text_encryption():
        """Exemplu de criptare a textului."""
        print("\n" + "="*80)
        print("EXEMPLUL 2: CRIPTAREA TEXTULUI")
        print("="*80 + "\n")
        
        # Parametri mai mari
        p = 101
        q = 103
        
        rsa = RSACryptosystem(p, q)
        rsa.display_keys()
        
        # Text de criptat
        text = "mihaicaraman"
        print(f"Text original: {text}")
        
        # Convertește literele în numere (A=0, B=1, ..., Z=25)
        numbers = [ord(c) - ord('A') for c in text]
        print(f"Codificare numerică: {numbers}")
        
        # Criptează fiecare număr
        encrypted = [rsa.encrypt(n) for n in numbers]
        print(f"\nText criptat (numeric): {encrypted}")
        
        # Decriptează
        decrypted_numbers = [rsa.decrypt(c) for c in encrypted]
        decrypted_text = ''.join([chr(n + ord('A')) for n in decrypted_numbers])
        
        print(f"\nDecriptare:")
        print(f"  Numere decriptate: {decrypted_numbers}")
        print(f"  Text decriptat: {decrypted_text}")
        
        print(f"\n✓ Succes!" if text == decrypted_text else "✗ Eroare!")
        print(f"\n{'='*80}\n")
    
    @staticmethod
    def example_digital_signature():
        """Exemplu de semnătură digitală."""
        print("\n" + "="*80)
        print("EXEMPLUL 3: SEMNĂTURĂ DIGITALĂ")
        print("="*80 + "\n")
        
        # Creează sistem RSA
        p = 61
        q = 53
        rsa = RSACryptosystem(p, q)
        
        print(f"Parametri:")
        print(f"  p = {p}, q = {q}")
        print(f"  n = {rsa.n}")
        print(f"  e = {rsa.e}, d = {rsa.d}")
        
        # Mesaj de semnat
        message = 100
        print(f"\nMesaj de semnat: m = {message}")
        
        # Semnare (folosind cheia privată)
        signature = rsa.sign(message)
        print(f"\nSemnare (cu cheia privată d):")
        print(f"  s = m^d mod n = {message}^{rsa.d} mod {rsa.n} = {signature}")
        
        # Verificare (folosind cheia publică)
        is_valid = rsa.verify(message, signature)
        verification = pow(signature, rsa.e, rsa.n)
        
        print(f"\nVerificare (cu cheia publică e):")
        print(f"  m' = s^e mod n = {signature}^{rsa.e} mod {rsa.n} = {verification}")
        print(f"  Mesaj original: {message}")
        print(f"  Mesaj verificat: {verification}")
        print(f"\n  ✓ Semnătură validă!" if is_valid else "  ✗ Semnătură invalidă!")
        
        # Test cu mesaj modificat
        fake_message = 101
        print(f"\n--- Test cu mesaj modificat ---")
        print(f"Mesaj fals: m = {fake_message}")
        is_valid_fake = rsa.verify(fake_message, signature)
        print(f"  ✗ Semnătură invalidă (așa cum era de așteptat)!" if not is_valid_fake else "  ✓ Eroare în sistem!")
        
        print(f"\n{'='*80}\n")
    
    @staticmethod
    def example_euler_theorem():
        """Demonstrează teorema lui Euler în contextul RSA."""
        print("\n" + "="*80)
        print("EXEMPLUL 4: TEOREMA LUI EULER ÎN RSA")
        print("="*80 + "\n")
        
        p = 11
        q = 13
        n = p * q
        phi_n = (p - 1) * (q - 1)
        
        print(f"Parametri:")
        print(f"  p = {p}, q = {q}")
        print(f"  n = {n}")
        print(f"  φ(n) = {phi_n}")
        
        print(f"\nTeorema lui Euler: m^φ(n) ≡ 1 (mod n) pentru gcd(m, n) = 1")
        
        # Testează pentru mai multe valori
        print(f"\nVerificare pentru diferite valori ale lui m:")
        test_values = [2, 3, 5, 7, 10, 12]
        
        for m in test_values:
            if sympy.gcd(m, n) == 1:
                result = pow(m, phi_n, n)
                print(f"  m = {m:2d}: {m}^{phi_n} mod {n} = {result} {'✓' if result == 1 else '✗'}")
            else:
                print(f"  m = {m:2d}: gcd({m}, {n}) ≠ 1, teorema nu se aplică")
        
        print(f"\n{'='*80}\n")
    
    @staticmethod
    def example_prime_generation():
        """Exemplu de generare a numerelor prime pentru RSA."""
        print("\n" + "="*80)
        print("EXEMPLUL 5: GENERAREA NUMERELOR PRIME PENTRU RSA")
        print("="*80 + "\n")
        
        # Găsește prime în diferite intervale
        ranges = [(10, 50), (50, 100), (100, 200)]
        
        for start, end in ranges:
            primes = list(primerange(start, end))
            print(f"\nNumere prime între {start} și {end}:")
            print(f"  Total: {len(primes)} prime")
            print(f"  Prime: {primes[:10]}{'...' if len(primes) > 10 else ''}")
            
            # Alege două prime aleatoriu
            if len(primes) >= 2:
                p, q = random.sample(primes, 2)
                n = p * q
                print(f"\n  Exemplu pereche:")
                print(f"    p = {p}, q = {q}")
                print(f"    n = p × q = {n}")
                print(f"    Lungimea lui n în biți: {n.bit_length()}")
        
        print(f"\n{'='*80}\n")
    
    @staticmethod
    def example_attack_small_primes():
        """Demonstrație: atac prin factorizare cu prime mici."""
        print("\n" + "="*80)
        print("EXEMPLUL 6: VULNERABILITATE - PRIME MICI")
        print("="*80 + "\n")
        
        # RSA cu prime mici (NESIGUR!)
        p = 47
        q = 59
        
        rsa = RSACryptosystem(p, q)
        n = rsa.n
        
        print(f"Sistem RSA (NESIGUR - prime mici):")
        print(f"  p = {p}, q = {q}")
        print(f"  n = {n}")
        print(f"  e = {rsa.e}")
        
        # Mesaj criptat
        m = 42
        c = rsa.encrypt(m)
        print(f"\nMesaj original: m = {m}")
        print(f"Mesaj criptat: c = {c}")
        
        # Atacatorul încearcă să factorizeze n
        print(f"\n--- Atacul prin factorizare ---")
        print(f"Atacatorul cunoaște doar: n = {n}, e = {rsa.e}, c = {c}")
        print(f"\nÎncearcă să factorizeze n = {n}...")
        
        # Factorizare prin încercare (pentru numere mici)
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                p_found = i
                q_found = n // i
                print(f"  ✓ Găsit: {n} = {p_found} × {q_found}")
                break
        
        # Calculează cheia privată
        phi_n_found = (p_found - 1) * (q_found - 1)
        d_found = mod_inverse(rsa.e, phi_n_found)
        
        print(f"\nAtacatorul calculează:")
        print(f"  φ(n) = ({p_found}-1) × ({q_found}-1) = {phi_n_found}")
        print(f"  d = e^(-1) mod φ(n) = {d_found}")
        
        # Decriptează mesajul
        m_cracked = pow(c, d_found, n)
        print(f"\nDecriptare de către atacator:")
        print(f"  m = c^d mod n = {c}^{d_found} mod {n} = {m_cracked}")
        print(f"\n  ✗ ATAC REUȘIT! Mesajul a fost compromis: {m_cracked}")
        print(f"\n  Concluzie: Folosiți întotdeauna prime suficient de mari!")
        
        print(f"\n{'='*80}\n")


class RSAUtils:
    """Utilități pentru lucrul cu RSA."""
    
    @staticmethod
    def generate_safe_primes(bits: int = 512) -> Tuple[int, int]:
        """
        Generează două numere prime sigure pentru RSA.
        
        Args:
            bits: Numărul de biți pentru fiecare prim
            
        Returns:
            Tuplă (p, q) cu două numere prime
        """
        # Pentru demonstrație, folosim prime mai mici
        # În practică, ar trebui să fie de cel puțin 1024-2048 biți
        lower_bound = 2 ** (bits - 1)
        upper_bound = 2 ** bits
        
        p = sympy.randprime(lower_bound, upper_bound)
        q = sympy.randprime(lower_bound, upper_bound)
        
        # Asigură-te că p ≠ q
        while p == q:
            q = sympy.randprime(lower_bound, upper_bound)
        
        return p, q
    
    @staticmethod
    def text_to_numbers(text: str) -> List[int]:
        """Convertește text în listă de numere."""
        return [ord(c) for c in text]
    
    @staticmethod
    def numbers_to_text(numbers: List[int]) -> str:
        """Convertește listă de numere înapoi în text."""
        return ''.join([chr(n) for n in numbers])
    
    @staticmethod
    def analyze_key_strength(n: int):
        """Analizează puterea unei chei RSA."""
        bits = n.bit_length()
        
        print(f"\nAnaliza puterii cheii:")
        print(f"  n = {n}")
        print(f"  Lungime în biți: {bits}")
        
        if bits < 512:
            strength = "FOARTE SLAB (nesigur)"
        elif bits < 1024:
            strength = "SLAB (nesigur pentru producție)"
        elif bits < 2048:
            strength = "ACCEPTABIL (minim recomandat)"
        elif bits < 4096:
            strength = "BUN (recomandat)"
        else:
            strength = "FOARTE BUN (foarte sigur)"
        
        print(f"  Evaluare securitate: {strength}")


def main():
    """Funcție principală - demonstrații interactive."""
    print("\n" + "="*80)
    print(" " * 20 + "LUCRARE DE LABORATOR NR. 5")
    print(" " * 15 + "Criptografia cu Chei Publice - RSA")
    print("="*80)
    
    while True:
        print("\n" + "="*80)
        print("MENIU PRINCIPAL")
        print("="*80)
        print("\n1. Exemplu de bază - Criptare și Decriptare")
        print("2. Criptarea textului")
        print("3. Semnătură digitală")
        print("4. Teorema lui Euler")
        print("5. Generarea numerelor prime")
        print("6. Demonstrație: Vulnerabilitate prime mici")
        print("7. Sistem RSA personalizat")
        print("8. Rulează toate exemplele")
        print("0. Ieșire")
        
        choice = input("\nAlegeți opțiunea (0-8): ").strip()
        
        if choice == "1":
            RSAExamples.example_basic_encryption()
        elif choice == "2":
            RSAExamples.example_text_encryption()
        elif choice == "3":
            RSAExamples.example_digital_signature()
        elif choice == "4":
            RSAExamples.example_euler_theorem()
        elif choice == "5":
            RSAExamples.example_prime_generation()
        elif choice == "6":
            RSAExamples.example_attack_small_primes()
        elif choice == "7":
            # Sistem personalizat
            print("\n" + "="*80)
            print("SISTEM RSA PERSONALIZAT")
            print("="*80 + "\n")
            
            try:
                p = int(input("Introduceți primul număr prim p: "))
                q = int(input("Introduceți al doilea număr prim q: "))
                
                if not isprime(p):
                    print(f"\n✗ Eroare: {p} nu este prim!")
                    continue
                if not isprime(q):
                    print(f"\n✗ Eroare: {q} nu este prim!")
                    continue
                
                rsa = RSACryptosystem(p, q)
                rsa.display_keys()
                
                m = int(input(f"\nIntroduceți mesajul de criptat (0 < m < {rsa.n}): "))
                
                if m >= rsa.n:
                    print(f"\n✗ Eroare: Mesajul trebuie să fie mai mic decât n = {rsa.n}")
                    continue
                
                c = rsa.encrypt(m)
                print(f"\nMesaj criptat: c = {c}")
                
                m_dec = rsa.decrypt(c)
                print(f"Mesaj decriptat: m = {m_dec}")
                
                print(f"\n✓ Verificare: {'Succes!' if m == m_dec else 'Eroare!'}")
                
            except ValueError as e:
                print(f"\n✗ Eroare: Intrare invalidă! {e}")
        
        elif choice == "8":
            # Rulează toate exemplele
            RSAExamples.example_basic_encryption()
            input("\nApăsați Enter pentru următorul exemplu...")
            
            RSAExamples.example_text_encryption()
            input("\nApăsați Enter pentru următorul exemplu...")
            
            RSAExamples.example_digital_signature()
            input("\nApăsați Enter pentru următorul exemplu...")
            
            RSAExamples.example_euler_theorem()
            input("\nApăsați Enter pentru următorul exemplu...")
            
            RSAExamples.example_prime_generation()
            input("\nApăsați Enter pentru următorul exemplu...")
            
            RSAExamples.example_attack_small_primes()
        
        elif choice == "0":
            print("\nLa revedere!")
            break
        else:
            print("\n✗ Opțiune invalidă! Alegeți între 0-8.")
        
        input("\nApăsați Enter pentru a continua...")


if __name__ == "__main__":
    main()
