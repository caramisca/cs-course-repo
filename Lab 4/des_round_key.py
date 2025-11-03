"""
This module implements the DES (Data Encryption Standard) round key generation
algorithm. Given the 56-bit permuted key K+ and a round number i (1-16),
it generates the corresponding 48-bit round key Ki.

The algorithm follows these steps:
1. Split K+ into two 28-bit halves (C0 and D0)
2. Perform left circular shifts based on the round number
3. Apply Permuted Choice 2 (PC-2) to get the 48-bit round key

"""

from typing import List, Tuple
import random


class DESRoundKeyGenerator:
    """
    DES Round Key Generator for Task 2.3
    
    Generates round keys Ki from the 56-bit permuted key K+
    for any round i (1-16) of the DES algorithm.
    """
    
    # Permuted Choice 2 (PC-2) - Compression permutation
    # Reduces 56 bits to 48 bits and selects key bits for round key
    PC2_TABLE = [
        14, 17, 11, 24,  1,  5,
         3, 28, 15,  6, 21, 10,
        23, 19, 12,  4, 26,  8,
        16,  7, 27, 20, 13,  2,
        41, 52, 31, 37, 47, 55,
        30, 40, 51, 45, 33, 48,
        44, 49, 39, 56, 34, 53,
        46, 42, 50, 36, 29, 32
    ]
    
    # Number of left shifts for each round
    # Rounds 1, 2, 9, 16 use 1 shift; others use 2 shifts
    LEFT_SHIFTS = [
        1, 1, 2, 2, 2, 2, 2, 2,
        1, 2, 2, 2, 2, 2, 2, 1
    ]
    
    def __init__(self, k_plus: str = None):
        """
        Initialize the DES Round Key Generator.
        
        Args:
            k_plus: 56-bit permuted key as binary string (optional)
                   If not provided, a random key will be generated
        """
        if k_plus is None:
            # Generate random 56-bit key
            self.k_plus = self._generate_random_key()
            print(" Cheie K+ generată aleatoriu!")
        else:
            # Validate and set provided key
            self.k_plus = self._validate_key(k_plus)
        
        # Split K+ into C0 (left 28 bits) and D0 (right 28 bits)
        self.C0 = self.k_plus[:28]
        self.D0 = self.k_plus[28:]
        
        # Storage for all C and D values
        self.C_values = [self.C0]
        self.D_values = [self.D0]
        
    def _generate_random_key(self) -> str:
        """Generate a random 56-bit key."""
        return ''.join(str(random.randint(0, 1)) for _ in range(56))
    
    def _validate_key(self, key: str) -> str:
        """
        Validate the input key K+.
        
        Args:
            key: Binary string to validate
            
        Returns:
            Validated key string
            
        Raises:
            ValueError: If key is invalid
        """
        # Remove spaces and newlines
        key = key.replace(' ', '').replace('\n', '').replace('\r', '')
        
        # Check if it contains only 0s and 1s
        if not all(c in '01' for c in key):
            raise ValueError("Cheia trebuie să conțină doar cifre binare (0 și 1)!")
        
        # Check length
        if len(key) != 56:
            raise ValueError(f"Cheia K+ trebuie să aibă exact 56 de biți! (lungimea actuală: {len(key)})")
        
        return key
    
    def _left_circular_shift(self, bits: str, n: int) -> str:
        """
        Perform left circular shift on a bit string.
        
        Args:
            bits: Binary string to shift
            n: Number of positions to shift
            
        Returns:
            Shifted binary string
        """
        return bits[n:] + bits[:n]
    
    def _apply_pc2(self, cd_bits: str) -> str:
        """
        Apply Permuted Choice 2 (PC-2) compression permutation.
        
        Args:
            cd_bits: 56-bit string (concatenation of C and D)
            
        Returns:
            48-bit round key
        """
        return ''.join(cd_bits[pos - 1] for pos in self.PC2_TABLE)
    
    def generate_round_key(self, round_number: int, verbose: bool = True) -> str:
        """
        Generate the round key Ki for the specified round.
        
        Args:
            round_number: Round number (1-16)
            verbose: If True, display intermediate steps
            
        Returns:
            48-bit round key Ki as binary string
            
        Raises:
            ValueError: If round_number is not in range 1-16
        """
        if not 1 <= round_number <= 16:
            raise ValueError("Numărul rundei trebuie să fie între 1 și 16!")
        
        if verbose:
            print(f"\n{'='*80}")
            print(f"GENERAREA CHEII DE RUNDĂ K{round_number}")
            print(f"{'='*80}\n")
            
            # Display initial key
            print(" CHEIA PERMUTATĂ K+:")
            print(f"   {self._format_bits(self.k_plus, 8)}\n")
            
            print(" ÎMPĂRȚIREA INIȚIALĂ:")
            print(f"   C0 (28 biți): {self._format_bits(self.C0, 7)}")
            print(f"   D0 (28 biți): {self._format_bits(self.D0, 7)}\n")
        
        # Calculate C and D values up to the required round
        C_prev = self.C0
        D_prev = self.D0
        
        for i in range(1, round_number + 1):
            # Get number of shifts for this round
            shifts = self.LEFT_SHIFTS[i - 1]
            
            # Perform left circular shifts
            C_curr = self._left_circular_shift(C_prev, shifts)
            D_curr = self._left_circular_shift(D_prev, shifts)
            
            # Store values
            if i == round_number:
                self.C_values.append(C_curr)
                self.D_values.append(D_curr)
                
                if verbose:
                    print(f"📌 RUNDA {i}:")
                    print(f"   Număr de deplasări circulare stânga: {shifts}")
                    print(f"   C{i} (după {shifts} shift{'uri' if shifts > 1 else ''}): {self._format_bits(C_curr, 7)}")
                    print(f"   D{i} (după {shifts} shift{'uri' if shifts > 1 else ''}): {self._format_bits(D_curr, 7)}\n")
            
            C_prev = C_curr
            D_prev = D_curr
        
        # Concatenate Ci and Di
        CD_combined = self.C_values[-1] + self.D_values[-1]
        
        if verbose:
            print(" CONCATENARE:")
            print(f"   C{round_number}D{round_number} (56 biți): {self._format_bits(CD_combined, 8)}\n")
        
        # Apply PC-2 to get 48-bit round key
        round_key = self._apply_pc2(CD_combined)
        
        if verbose:
            print(" APLICAREA PERMUTĂRII PC-2 (Permuted Choice 2):")
            print("   Comprimarea de la 56 biți la 48 biți\n")
            self._display_pc2_table()
            print(f"\n   K{round_number} (48 biți): {self._format_bits(round_key, 8)}")
            
            # Display in hexadecimal too
            hex_value = self._bits_to_hex(round_key)
            print(f"   K{round_number} (HEX):    {hex_value}\n")
            
            print(f"{'='*80}")
            print(f" Cheia de rundă K{round_number} a fost generată cu succes!")
            print(f"{'='*80}\n")
        
        return round_key
    
    def generate_all_round_keys(self) -> List[str]:
        """
        Generate all 16 round keys.
        
        Returns:
            List of 16 round keys as binary strings
        """
        print("\n" + "="*80)
        print("GENERAREA TUTUROR CELOR 16 CHEI DE RUNDĂ")
        print("="*80 + "\n")
        
        round_keys = []
        C_prev = self.C0
        D_prev = self.D0
        
        print(f"{'Rundă':<8} {'Shifts':<8} {'Cheie Ki (HEX)':<20} {'Cheie Ki (binar)'}")
        print("-" * 80)
        
        for i in range(1, 17):
            shifts = self.LEFT_SHIFTS[i - 1]
            
            # Perform shifts
            C_curr = self._left_circular_shift(C_prev, shifts)
            D_curr = self._left_circular_shift(D_prev, shifts)
            
            # Concatenate and apply PC-2
            CD_combined = C_curr + D_curr
            round_key = self._apply_pc2(CD_combined)
            
            round_keys.append(round_key)
            
            # Display
            hex_value = self._bits_to_hex(round_key)
            print(f"K{i:<7} {shifts:<8} {hex_value:<20} {self._format_bits(round_key, 6, sep=' ')}")
            
            C_prev = C_curr
            D_prev = D_curr
        
        print("\n" + "="*80)
        print(" Toate cele 16 chei de rundă au fost generate cu succes!")
        print("="*80 + "\n")
        
        return round_keys
    
    def _format_bits(self, bits: str, group_size: int, sep: str = ' ') -> str:
        """Format binary string into groups."""
        groups = [bits[i:i+group_size] for i in range(0, len(bits), group_size)]
        return sep.join(groups)
    
    def _bits_to_hex(self, bits: str) -> str:
        """Convert binary string to hexadecimal."""
        # Pad to multiple of 4
        padded = bits + '0' * (4 - len(bits) % 4) if len(bits) % 4 != 0 else bits
        hex_value = hex(int(padded, 2))[2:].upper()
        return hex_value.zfill(len(padded) // 4)
    
    def _display_pc2_table(self):
        """Display the PC-2 permutation table in a formatted way."""
        print("   Tabelul PC-2 (selectează 48 biți din 56):")
        print("   " + "-" * 60)
        for i in range(0, len(self.PC2_TABLE), 6):
            row = self.PC2_TABLE[i:i+6]
            row_str = '   '.join(f"{num:2d}" for num in row)
            print(f"   {row_str}")
    
    def display_shift_schedule(self):
        """Display the left shift schedule for all rounds."""
        print("\n PROGRAMUL DE DEPLASĂRI CIRCULARE STÂNGA:")
        print("=" * 50)
        print(f"{'Rundă':<10} {'Număr de deplasări':<20}")
        print("-" * 50)
        for i, shifts in enumerate(self.LEFT_SHIFTS, 1):
            print(f"Runda {i:<3} {shifts} {'shift' if shifts == 1 else 'shifturi'}")
        print("=" * 50 + "\n")


def main():
    """Main function demonstrating DES round key generation."""
    print("\n" + "="*80)
    print(" " * 20 + "LABORATOR 4 - ALGORITMUL DES")
    print(" " * 15 + "Sarcina 2.3: Generarea cheii de rundă Ki")
    print("="*80 + "\n")
    
    # Option 1: User can input their own K+ key
    print(" OPȚIUNI DE GENERARE:")
    print("1. Introduceți cheia K+ manual (56 biți în binar)")
    print("2. Generați o cheie K+ aleatorie")
    
    choice = input("\nAlegeți opțiunea (1/2) [default: 2]: ").strip()
    
    k_plus = None
    if choice == '1':
        # Loop until valid key is entered or user gives up
        while True:
            print("\n Introduceți cheia K+ (56 de biți binari, exemplu: 0101...1001):")
            print("💡 Sfat: Cheia trebuie să conțină exact 56 de cifre binare (0 sau 1)")
            k_plus_input = input("K+ = ").strip()
            
            # Clean the input
            k_plus_clean = k_plus_input.replace(' ', '').replace('\n', '').replace('\r', '')
            
            # Validate the key
            if not k_plus_clean:
                print("\n  Atenție: Nu ați introdus nicio cheie!")
                retry = input("Doriți să încercați din nou? (da/nu) [default: nu]: ").strip().lower()
                if retry not in ['da', 'd', 'yes', 'y']:
                    print("Se va genera o cheie aleatorie în schimb.\n")
                    break
                continue
            
            # Check if it contains only 0s and 1s
            if not all(c in '01' for c in k_plus_clean):
                invalid_chars = set(c for c in k_plus_clean if c not in '01')
                print(f"\n Eroare: Cheia conține caractere invalide: {invalid_chars}")
                print("   Cheia trebuie să conțină doar cifre binare (0 și 1)!")
                retry = input("Doriți să încercați din nou? (da/nu) [default: da]: ").strip().lower()
                if retry in ['nu', 'n', 'no']:
                    print("Se va genera o cheie aleatorie în schimb.\n")
                    break
                continue
            
            # Check length
            if len(k_plus_clean) != 56:
                print(f"\n Eroare: Lungimea cheii este incorectă!")
                print(f"   • Lungimea actuală: {len(k_plus_clean)} biți")
                print(f"   • Lungimea necesară: 56 biți")
                if len(k_plus_clean) < 56:
                    print(f"   • Lipsesc {56 - len(k_plus_clean)} biți")
                else:
                    print(f"   • Există {len(k_plus_clean) - 56} biți în plus")
                retry = input("Doriți să încercați din nou? (da/nu) [default: da]: ").strip().lower()
                if retry in ['nu', 'n', 'no']:
                    print("Se va genera o cheie aleatorie în schimb.\n")
                    break
                continue
            
            # Key is valid
            k_plus = k_plus_clean
            print("\n Cheie validă! Se continuă cu generarea cheilor de rundă...\n")
            break
    
    # Create generator
    generator = DESRoundKeyGenerator(k_plus)
    
    # Display shift schedule
    generator.display_shift_schedule()
    
    # Ask for specific round or all rounds
    print(" GENERARE CHEI DE RUNDĂ:")
    print("1. Generați cheia pentru o rundă specifică (cu pași detaliați)")
    print("2. Generați toate cele 16 chei de rundă")
    
    gen_choice = input("\nAlegeți opțiunea (1/2) [default: 1]: ").strip()
    
    if gen_choice == '2':
        # Generate all round keys
        all_keys = generator.generate_all_round_keys()
    else:
        # Generate specific round key
        while True:
            try:
                round_num_input = input("\n🔢 Introduceți numărul rundei (1-16) [default: 1]: ").strip()
                round_num = int(round_num_input) if round_num_input else 1
                
                if not 1 <= round_num <= 16:
                    print(" Numărul rundei trebuie să fie între 1 și 16!")
                    continue
                
                # Generate round key with detailed steps
                round_key = generator.generate_round_key(round_num, verbose=True)
                
                # Ask if user wants to generate another round key
                another = input("\n Doriți să generați cheia pentru o altă rundă? (da/nu) [default: nu]: ").strip().lower()
                if another not in ['da', 'd', 'yes', 'y']:
                    break
                    
            except ValueError as e:
                print(f" Eroare: {e}")
                continue
    
    print("\n Program finalizat cu succes!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
