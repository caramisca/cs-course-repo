def create_alphabet_mapping():
    """Create manual letter mapping (A=0, B=1, ..., Z=25)."""
    alphabet = {}
    reverse_alphabet = {}
    
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
               'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
               'U', 'V', 'W', 'X', 'Y', 'Z']
    
    for index, letter in enumerate(letters):
        alphabet[letter] = index
        reverse_alphabet[index] = letter
    
    return alphabet, reverse_alphabet


def validate_key(key_input):
    """Validate key (must be 1-25)."""
    try:
        key = int(key_input)
        if 1 <= key <= 25:
            return key
        else:
            print(f"ERROR: Key must be between 1 and 25.")
            print(f"You entered: {key}")
            return None
    except ValueError:
        print(f"ERROR: Key must be an integer.")
        return None


def validate_text(text):
    """Validate text (only A-Z, a-z, spaces allowed)."""
    allowed_chars = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                         'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                         'U', 'V', 'W', 'X', 'Y', 'Z',
                         'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 
                         'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 
                         'u', 'v', 'w', 'x', 'y', 'z', ' '])
    
    for char in text:
        if char not in allowed_chars:
            print(f"ERROR: Text contains invalid characters.")
            print(f"Only letters A-Z, a-z and spaces are allowed.")
            return False
    return True


def prepare_text(text):
    """Prepare text: convert to uppercase and remove spaces."""
    text = text.upper()
    text_without_spaces = ""
    for char in text:
        if char != ' ':
            text_without_spaces += char
    return text_without_spaces


def caesar_encrypt(plaintext, key, alphabet, reverse_alphabet):
    """Encrypt text using Caesar cipher."""
    ciphertext = ""
    for char in plaintext:
        position = alphabet[char]
        new_position = (position + key) % 26
        encrypted_char = reverse_alphabet[new_position]
        ciphertext += encrypted_char
    return ciphertext


def caesar_decrypt(ciphertext, key, alphabet, reverse_alphabet):
    """Decrypt text using Caesar cipher."""
    plaintext = ""
    for char in ciphertext:
        position = alphabet[char]
        new_position = (position - key) % 26
        decrypted_char = reverse_alphabet[new_position]
        plaintext += decrypted_char
    return plaintext


def main():
    """Main function - interactive interface."""
    print("=" * 60)
    print("    CAESAR CIPHER - TASK 1.1")
    print("=" * 60)
    print()
    
    alphabet, reverse_alphabet = create_alphabet_mapping()
    
    while True:
        print("\nChoose operation:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        print()
        
        choice = input("Enter option (1/2/3): ").strip()
        
        if choice == '3':
            print("Goodbye!")
            break
        
        if choice not in ['1', '2']:
            print("Invalid option! Choose 1, 2 or 3.")
            continue
        
        # Request key
        while True:
            key_input = input("\nEnter key (1-25): ").strip()
            key = validate_key(key_input)
            if key is not None:
                break
        
        # Request text
        while True:
            if choice == '1':
                text = input("Enter message to encrypt: ").strip()
            else:
                text = input("Enter ciphertext to decrypt: ").strip()
            
            if not text:
                print("ERROR: Text cannot be empty.")
                continue
            
            if validate_text(text):
                break
        
        # Process
        if choice == '1':
            # Encryption
            print(f"\nOriginal text: {text}")
            prepared_text = prepare_text(text)
            print(f"Prepared text (uppercase, no spaces): {prepared_text}")
            
            ciphertext = caesar_encrypt(prepared_text, key, alphabet, reverse_alphabet)
            
            print(f"\n{'=' * 60}")
            print(f"CIPHERTEXT: {ciphertext}")
            print(f"{'=' * 60}")
            
        else:
            # Decryption
            prepared_text = prepare_text(text)
            print(f"\nCiphertext: {prepared_text}")
            
            plaintext = caesar_decrypt(prepared_text, key, alphabet, reverse_alphabet)
            
            print(f"\n{'=' * 60}")
            print(f"DECRYPTED MESSAGE: {plaintext}")
            print(f"{'=' * 60}")
        
        print()
        continue_choice = input("Continue? (yes/no): ").strip().lower()
        if continue_choice not in ['yes', 'y']:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
