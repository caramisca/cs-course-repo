"""
Playfair Cipher Implementation for Romanian Language
Laboratory Work No. 3 - Polyalphabetic Ciphers

This module implements the Playfair encryption algorithm adapted for
the Romanian alphabet (31 letters: A-Z + Ă, Â, Î, Ș, Ț).

Author: Student #3
Date: October 29, 2025
"""

import re
from typing import List, Tuple, Optional


class PlayfairCipher:
    """
    Playfair cipher implementation for Romanian language.
    
    The Romanian alphabet contains 31 letters. We use a 6x6 matrix (36 cells)
    which can accommodate all 31 Romanian letters plus 5 additional positions
    that can be filled with rare letter1s or padding.
    
    Matrix structure: 6 rows × 6 columns = 36 positions
    Romanian alphabet: A-Z (26) + Ă, Â, Î, Ș, Ț (5) = 31 letters
    """
    
    # Romanian alphabet - 31 letters
    ROMANIAN_ALPHABET = "AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ"
    
    # Rare letters for padding if needed (J and K are less common in Romanian)
    PADDING_LETTERS = "X"
    FILLER_LETTER = "X"  # Used to separate double letters
    
    def __init__(self, key: str):
        """
        Initialize the Playfair cipher with a key.
        
        Args:
            key: The encryption key (minimum 7 characters)
            
        Raises:
            ValueError: If key is invalid or too short
        """
        if not key or len(key) < 7:
            raise ValueError("Cheia trebuie să aibă cel puțin 7 caractere!")
        
        # Validate and clean the key
        self.key = self._clean_text(key)
        if len(self.key) < 7:
            raise ValueError("Cheia trebuie să conțină cel puțin 7 litere valide!")
        
        # Create the encryption matrix
        self.matrix = self._create_matrix()
        self.positions = self._create_position_dict()
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and validate input text.
        
        Args:
            text: Input text to clean
            
        Returns:
            Cleaned uppercase text containing only valid Romanian letters
            
        Raises:
            ValueError: If text contains invalid characters
        """
        # Convert to uppercase
        text = text.upper()
        
        # Remove spaces and punctuation
        text = re.sub(r'[^A-ZĂÂÎȘȚ]', '', text)
        
        # Validate that all characters are in Romanian alphabet
        for char in text:
            if char not in self.ROMANIAN_ALPHABET:
                raise ValueError(
                    f"Caracter invalid '{char}'. "
                    f"Utilizați doar litere din alfabetul românesc: A-Z, Ă, Â, Î, Ș, Ț"
                )
        
        return text
    
    def _create_matrix(self) -> List[List[str]]:
        """
        Create the 6x6 Playfair matrix using the key.
        
        Returns:
            6x6 matrix filled with Romanian alphabet letters
        """
        # Remove duplicate letters from key (keep first occurrence)
        key_letters = []
        seen = set()
        for letter in self.key:
            if letter not in seen:
                key_letters.append(letter)
                seen.add(letter)
        
        # Add remaining alphabet letters not in key
        remaining_letters = [
            letter for letter in self.ROMANIAN_ALPHABET 
            if letter not in seen
        ]
        
        # Combine key letters with remaining alphabet
        all_letters = key_letters + remaining_letters
        
        # Fill matrix (6x6 = 36 positions, we have 31 letters)
        matrix = []
        for i in range(6):
            row = []
            for j in range(6):
                index = i * 6 + j
                if index < len(all_letters):
                    row.append(all_letters[index])
                else:
                    # Fill remaining positions with padding
                    row.append(self.PADDING_LETTERS[0])
            matrix.append(row)
        
        return matrix
    
    def _create_position_dict(self) -> dict:
        """
        Create a dictionary mapping each letter to its (row, col) position.
        
        Returns:
            Dictionary with letter positions in the matrix
        """
        positions = {}
        for i, row in enumerate(self.matrix):
            for j, letter in enumerate(row):
                if letter not in positions:  # Avoid overwriting with padding
                    positions[letter] = (i, j)
        return positions
    
    def _prepare_text(self, text: str) -> str:
        """
        Prepare text for encryption by cleaning and pairing letters.
        
        Args:
            text: Text to prepare
            
        Returns:
            Prepared text ready for encryption
        """
        # Clean the text
        text = self._clean_text(text)
        
        # Split into pairs and handle double letters
        result = []
        i = 0
        while i < len(text):
            if i == len(text) - 1:
                # Last letter, add it alone (will be padded later)
                result.append(text[i])
                i += 1
            elif text[i] == text[i + 1]:
                # Double letter - insert filler
                result.append(text[i])
                result.append(self.FILLER_LETTER)
                i += 1
            else:
                # Normal pair
                result.append(text[i])
                result.append(text[i + 1])
                i += 2
        
        # Add padding if odd length
        if len(result) % 2 != 0:
            result.append(self.FILLER_LETTER)
        
        return ''.join(result)
    
    def _encrypt_pair(self, letter1: str, letter2: str) -> Tuple[str, str]:
        """
        Encrypt a pair of letters using Playfair rules.
        
        Args:
            letter1: First letter
            letter2: Second letter
            
        Returns:
            Tuple of encrypted letters
        """
        row1, col1 = self.positions[letter1]
        row2, col2 = self.positions[letter2]
        
        if row1 == row2:
            # Same row - shift right
            new_col1 = (col1 + 1) % 6
            new_col2 = (col2 + 1) % 6
            return self.matrix[row1][new_col1], self.matrix[row2][new_col2]
        
        elif col1 == col2:
            # Same column - shift down
            new_row1 = (row1 + 1) % 6
            new_row2 = (row2 + 1) % 6
            return self.matrix[new_row1][col1], self.matrix[new_row2][col2]
        
        else:
            # Rectangle - swap columns
            return self.matrix[row1][col2], self.matrix[row2][col1]
    
    def _decrypt_pair(self, letter1: str, letter2: str) -> Tuple[str, str]:
        """
        Decrypt a pair of letters using Playfair rules.
        
        Args:
            letter1: First encrypted letter
            letter2: Second encrypted letter
            
        Returns:
            Tuple of decrypted letters
        """
        row1, col1 = self.positions[letter1]
        row2, col2 = self.positions[letter2]
        
        if row1 == row2:
            # Same row - shift left
            new_col1 = (col1 - 1) % 6
            new_col2 = (col2 - 1) % 6
            return self.matrix[row1][new_col1], self.matrix[row2][new_col2]
        
        elif col1 == col2:
            # Same column - shift up
            new_row1 = (row1 - 1) % 6
            new_row2 = (row2 - 1) % 6
            return self.matrix[new_row1][col1], self.matrix[new_row2][col2]
        
        else:
            # Rectangle - swap columns
            return self.matrix[row1][col2], self.matrix[row2][col1]
    
    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt plaintext using Playfair cipher.
        
        Args:
            plaintext: Text to encrypt
            
        Returns:
            Encrypted ciphertext
        """
        # Prepare text for encryption
        prepared = self._prepare_text(plaintext)
        
        # Encrypt in pairs
        ciphertext = []
        for i in range(0, len(prepared), 2):
            letter1 = prepared[i]
            letter2 = prepared[i + 1]
            encrypted1, encrypted2 = self._encrypt_pair(letter1, letter2)
            ciphertext.append(encrypted1)
            ciphertext.append(encrypted2)
        
        return ''.join(ciphertext)
    
    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt ciphertext using Playfair cipher.
        
        Args:
            ciphertext: Text to decrypt
            
        Returns:
            Decrypted plaintext
        """
        # Clean the ciphertext
        ciphertext = self._clean_text(ciphertext)
        
        if len(ciphertext) % 2 != 0:
            raise ValueError("Textul cifrat trebuie să aibă lungime pară!")
        
        # Decrypt in pairs
        plaintext = []
        for i in range(0, len(ciphertext), 2):
            letter1 = ciphertext[i]
            letter2 = ciphertext[i + 1]
            decrypted1, decrypted2 = self._decrypt_pair(letter1, letter2)
            plaintext.append(decrypted1)
            plaintext.append(decrypted2)
        
        return ''.join(plaintext)
    
    def display_matrix(self) -> str:
        """
        Display the encryption matrix in a formatted way.
        
        Returns:
            Formatted string representation of the matrix
        """
        result = ["\nMatricea Playfair:"]
        result.append("+" + "---+" * 6)
        for row in self.matrix:
            result.append("| " + " | ".join(row) + " |")
            result.append("+" + "---+" * 6)
        return "\n".join(result)


def main():
    """
    Main interactive function for Playfair cipher operations.
    """
    print("=" * 70)
    print("CIFRUL PLAYFAIR PENTRU LIMBA ROMÂNĂ")
    print("Lucrarea de laborator nr. 3 - Cifruri polialfabetice")
    print("=" * 70)
    
    while True:
        print("\n" + "-" * 70)
        print("Meniu:")
        print("1. Criptare")
        print("2. Decriptare")
        print("3. Ieșire")
        print("-" * 70)
        
        choice = input("Alegeți operația (1/2/3): ").strip()
        
        if choice == "3":
            print("\nLa revedere!")
            break
        
        if choice not in ["1", "2"]:
            print("❌ Opțiune invalidă! Alegeți 1, 2 sau 3.")
            continue
        
        # Get key from user
        while True:
            key = input("\nIntroduceți cheia (minim 7 caractere): ").strip()
            try:
                cipher = PlayfairCipher(key)
                break
            except ValueError as e:
                print(f"❌ Eroare: {e}")
                print("Încercați din nou.")
        
        # Display the matrix
        print(cipher.display_matrix())
        
        if choice == "1":
            # Encryption
            plaintext = input("\nIntroduceți textul de criptat: ").strip()
            try:
                ciphertext = cipher.encrypt(plaintext)
                print(f"\n{'=' * 70}")
                print("REZULTAT CRIPTARE:")
                print(f"{'=' * 70}")
                print(f"Text original:  {plaintext}")
                print(f"Cheie folosită: {key}")
                print(f"Text cifrat:    {ciphertext}")
                print(f"{'=' * 70}")
                
                # Show in pairs for clarity
                pairs = [ciphertext[i:i+2] for i in range(0, len(ciphertext), 2)]
                print(f"Text cifrat (perechi): {' '.join(pairs)}")
                
            except ValueError as e:
                print(f"❌ Eroare la criptare: {e}")
        
        else:
            # Decryption
            ciphertext = input("\nIntroduceți textul cifrat de decriptat: ").strip()
            try:
                plaintext = cipher.decrypt(ciphertext)
                print(f"\n{'=' * 70}")
                print("REZULTAT DECRIPTARE:")
                print(f"{'=' * 70}")
                print(f"Text cifrat:    {ciphertext}")
                print(f"Cheie folosită: {key}")
                print(f"Text decriptat: {plaintext}")
                print(f"{'=' * 70}")
                print("\nNotă: Adăugați manual spațiile în funcție de context.")
                print(f"      Litera '{PlayfairCipher.FILLER_LETTER}' a fost folosită pentru separarea literelor duble.")
                
            except ValueError as e:
                print(f"❌ Eroare la decriptare: {e}")


if __name__ == "__main__":
    main()
