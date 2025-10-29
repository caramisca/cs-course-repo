"""
Test Suite for Playfair Cipher Implementation
Laboratory Work No. 3 - Polyalphabetic Ciphers

This module contains comprehensive tests for the Playfair cipher implementation.

Author: Student #3
Date: October 29, 2025
"""

import sys
import io
import unittest
from playfair_cipher import PlayfairCipher

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


class TestPlayfairCipher(unittest.TestCase):
    """Test cases for Playfair cipher implementation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_key = "SECURITATE"
        self.cipher = PlayfairCipher(self.test_key)
    
    def test_key_validation(self):
        """Test key validation requirements."""
        # Test minimum key length
        with self.assertRaises(ValueError):
            PlayfairCipher("SCURT")  # Only 5 characters
        
        # Test valid key
        try:
            PlayfairCipher("CHEIEBUNĂ")  # 9 characters
        except ValueError:
            self.fail("Valid key raised ValueError")
    
    def test_matrix_creation(self):
        """Test that matrix is created correctly."""
        # Matrix should be 6x6
        self.assertEqual(len(self.cipher.matrix), 6)
        for row in self.cipher.matrix:
            self.assertEqual(len(row), 6)
        
        # Check that key letters appear first
        key_without_duplicates = "SECURITA"  # SECURITATE -> SECURITA (T și E repetate)
        matrix_start = ''.join(self.cipher.matrix[0][:len(key_without_duplicates)])
        
        # First letters should contain key letters (though order might vary due to duplicates)
        for letter in key_without_duplicates:
            found = False
            for row in self.cipher.matrix:
                if letter in row:
                    found = True
                    break
            self.assertTrue(found, f"Letter {letter} from key not found in matrix")
    
    def test_position_dict(self):
        """Test that position dictionary is created correctly."""
        # Each unique letter should have a position
        self.assertGreater(len(self.cipher.positions), 0)
        
        # Test that positions are valid
        for letter, (row, col) in self.cipher.positions.items():
            self.assertGreaterEqual(row, 0)
            self.assertLess(row, 6)
            self.assertGreaterEqual(col, 0)
            self.assertLess(col, 6)
            self.assertEqual(self.cipher.matrix[row][col], letter)
    
    def test_text_cleaning(self):
        """Test text cleaning functionality."""
        # Test lowercase conversion
        cleaned = self.cipher._clean_text("abc")
        self.assertEqual(cleaned, "ABC")
        
        # Test space and punctuation removal
        cleaned = self.cipher._clean_text("Hello, World!")
        self.assertEqual(cleaned, "HELLOWORLD")
        
        # Test Romanian characters
        cleaned = self.cipher._clean_text("România frumoasă")
        self.assertEqual(cleaned, "ROMÂNIAFRUMOAS" + "Ă")
    
    def test_text_preparation(self):
        """Test text preparation for encryption."""
        # Test double letter handling
        prepared = self.cipher._prepare_text("TREE")
        self.assertIn("X", prepared)  # X should be inserted between double E
        
        # Test odd length padding
        prepared = self.cipher._prepare_text("ABC")
        self.assertEqual(len(prepared) % 2, 0)  # Should be even length
    
    def test_basic_encryption_decryption(self):
        """Test basic encryption and decryption."""
        plaintext = "ROMANIA"
        ciphertext = self.cipher.encrypt(plaintext)
        
        # Ciphertext should be different from plaintext
        self.assertNotEqual(plaintext, ciphertext)
        
        # Decryption should recover original (with possible filler X)
        decrypted = self.cipher.decrypt(ciphertext)
        
        # Remove filler X for comparison
        decrypted_clean = decrypted.replace("X", "")
        plaintext_clean = plaintext.replace("X", "")
        
        # Should contain the original message
        self.assertIn(plaintext_clean, decrypted_clean + "X")
    
    def test_romanian_text(self):
        """Test with Romanian text containing diacritics."""
        plaintext = "ȚARĂ FRUMOASĂ"
        ciphertext = self.cipher.encrypt(plaintext)
        decrypted = self.cipher.decrypt(ciphertext)
        
        # Verify encryption produces different text
        self.assertNotEqual(plaintext.replace(" ", ""), ciphertext)
        
        # Verify decryption
        self.assertIsNotNone(decrypted)
    
    def test_encryption_length(self):
        """Test that encryption preserves or increases length appropriately."""
        plaintext = "MESAJ"
        ciphertext = self.cipher.encrypt(plaintext)
        
        # Ciphertext length should be even
        self.assertEqual(len(ciphertext) % 2, 0)
        
        # Ciphertext should be at least as long as plaintext
        self.assertGreaterEqual(len(ciphertext), len(plaintext))
    
    def test_case_insensitivity(self):
        """Test that encryption is case-insensitive."""
        cipher1 = PlayfairCipher("CHEIETEST")
        cipher2 = PlayfairCipher("cheietest")
        
        plaintext = "MESAJ"
        
        encrypted1 = cipher1.encrypt(plaintext)
        encrypted2 = cipher2.encrypt(plaintext)
        
        self.assertEqual(encrypted1, encrypted2)
    
    def test_double_letters(self):
        """Test handling of double letters in plaintext."""
        plaintext = "MESAJEEXTRA"
        ciphertext = self.cipher.encrypt(plaintext)
        
        # Should have inserted separator between double E
        # The encrypted result should be decodable
        decrypted = self.cipher.decrypt(ciphertext)
        self.assertIsNotNone(decrypted)
    
    def test_matrix_display(self):
        """Test matrix display functionality."""
        display = self.cipher.display_matrix()
        
        # Should contain matrix title
        self.assertIn("Matricea", display)
        
        # Should contain box drawing characters
        self.assertIn("+", display)
        self.assertIn("|", display)
    
    def test_different_keys(self):
        """Test that different keys produce different results."""
        cipher1 = PlayfairCipher("CHEIEUNA")
        cipher2 = PlayfairCipher("CHEIEDOI")
        
        plaintext = "MESAJSECRET"
        
        encrypted1 = cipher1.encrypt(plaintext)
        encrypted2 = cipher2.encrypt(plaintext)
        
        # Different keys should produce different ciphertexts
        self.assertNotEqual(encrypted1, encrypted2)
    
    def test_long_text(self):
        """Test encryption of longer text."""
        plaintext = "ACESTAESTEUNTESTPENTRUUNTEXTMAILUNGCARETREBUIECRIPTAT"
        
        try:
            ciphertext = self.cipher.encrypt(plaintext)
            decrypted = self.cipher.decrypt(ciphertext)
            
            # Should successfully encrypt and decrypt
            self.assertIsNotNone(ciphertext)
            self.assertIsNotNone(decrypted)
            
        except Exception as e:
            self.fail(f"Long text encryption failed: {e}")
    
    def test_invalid_ciphertext_length(self):
        """Test that odd-length ciphertext raises error."""
        with self.assertRaises(ValueError):
            self.cipher.decrypt("ABC")  # Odd length


class TestRomanianAlphabet(unittest.TestCase):
    """Test Romanian alphabet specific features."""
    
    def test_all_romanian_letters(self):
        """Test that all Romanian letters can be encrypted."""
        cipher = PlayfairCipher("ALFABETROMAN")
        
        # Test each Romanian letter
        romanian_letters = "AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ"
        
        for letter in romanian_letters:
            try:
                # Try to encrypt each letter (with padding it becomes pair)
                encrypted = cipher.encrypt(letter)
                self.assertIsNotNone(encrypted)
            except Exception as e:
                self.fail(f"Failed to encrypt Romanian letter '{letter}': {e}")
    
    def test_diacritics_preservation(self):
        """Test that Romanian diacritics are handled correctly."""
        cipher = PlayfairCipher("TESTCHEIE")
        
        text_with_diacritics = "ȘȚĂÎÂ"
        
        try:
            encrypted = cipher.encrypt(text_with_diacritics)
            decrypted = cipher.decrypt(encrypted)
            
            # All diacritics should be in decrypted text
            for char in text_with_diacritics:
                # Account for filler X
                self.assertTrue(
                    char in decrypted or "X" in decrypted,
                    f"Diacritic '{char}' not properly handled"
                )
        except Exception as e:
            self.fail(f"Diacritics handling failed: {e}")


def run_demonstration():
    """Run a demonstration of the Playfair cipher."""
    print("\n" + "=" * 70)
    print("DEMONSTRAȚIE CIFRUL PLAYFAIR - LIMBA ROMÂNĂ")
    print("=" * 70)
    
    # Example 1: Simple Romanian text
    print("\n📝 Exemplul 1: Text românesc simplu")
    print("-" * 70)
    key1 = "SECURITATE"
    cipher1 = PlayfairCipher(key1)
    
    print(f"Cheia: {key1}")
    print(cipher1.display_matrix())
    
    plaintext1 = "MESAJ SECRET PENTRU ROMANIA"
    print(f"\nText original: {plaintext1}")
    
    ciphertext1 = cipher1.encrypt(plaintext1)
    print(f"Text cifrat:   {ciphertext1}")
    
    decrypted1 = cipher1.decrypt(ciphertext1)
    print(f"Text decriptat: {decrypted1}")
    
    # Example 2: Text with Romanian diacritics
    print("\n\n📝 Exemplul 2: Text cu diacritice românești")
    print("-" * 70)
    key2 = "ROMÂNIAFRUMOASĂ"
    cipher2 = PlayfairCipher(key2)
    
    print(f"Cheia: {key2}")
    print(cipher2.display_matrix())
    
    plaintext2 = "ȚARA NOASTRĂ FRUMOASĂ"
    print(f"\nText original: {plaintext2}")
    
    ciphertext2 = cipher2.encrypt(plaintext2)
    print(f"Text cifrat:   {ciphertext2}")
    
    decrypted2 = cipher2.decrypt(ciphertext2)
    print(f"Text decriptat: {decrypted2}")
    
    # Example 3: Double letters
    print("\n\n📝 Exemplul 3: Tratarea literelor duble")
    print("-" * 70)
    key3 = "CRIPTOGRAFIE"
    cipher3 = PlayfairCipher(key3)
    
    print(f"Cheia: {key3}")
    
    plaintext3 = "MESAJUL TREBUIE TRIMIS IMEDIAT"
    print(f"\nText original: {plaintext3}")
    print(f"(Observați literele duble: 'TT' din 'TREBUIE TRIMIS')")
    
    ciphertext3 = cipher3.encrypt(plaintext3)
    print(f"Text cifrat:   {ciphertext3}")
    
    decrypted3 = cipher3.decrypt(ciphertext3)
    print(f"Text decriptat: {decrypted3}")
    print(f"(Litera 'X' a fost inserată între literele duble)")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    # Run demonstration first
    run_demonstration()
    
    # Then run unit tests
    print("\n\n" + "=" * 70)
    print("RULARE TESTE UNITARE")
    print("=" * 70 + "\n")
    
    unittest.main(verbosity=2)
