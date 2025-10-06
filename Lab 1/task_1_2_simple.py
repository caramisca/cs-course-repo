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


def validate_key1(key_input):
    """Validate key 1 (numeric 1-25)."""
    try:
        key = int(key_input)
        if 1 <= key <= 25:
            return key
        else:
            print(f"ERROR: Key 1 must be between 1 and 25.")
            return None
    except ValueError:
        print(f"ERROR: Key 1 must be an integer.")
        return None


def validate_key2(key_input):
    """Validate key 2 (alphabetic string, min 7 characters)."""
    if len(key_input) < 7:
        print(f"ERROR: Key 2 must have at least 7 characters.")
        print(f"Length entered: {len(key_input)}")
        return None
    
    allowed_chars = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                         'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                         'U', 'V', 'W', 'X', 'Y', 'Z',
                         'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 
                         'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 
                         'u', 'v', 'w', 'x', 'y', 'z'])
    
    for char in key_input:
        if char not in allowed_chars:
            print(f"ERROR: Key 2 must contain only letters A-Z, a-z.")
            print(f"Invalid character found: '{char}'")
            return None
    
    return key_input.upper()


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


def create_permuted_alphabet(key2):
    """
    Create permuted alphabet based on key 2.
    Process: key2 letters first (without duplicates), then remaining letters
    """
    standard_alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                        'U', 'V', 'W', 'X', 'Y', 'Z']
    
    permuted = []
    seen = set()
    
    # Add letters from key2 (without duplicates)
    for char in key2:
        if char not in seen:
            permuted.append(char)
            seen.add(char)
    
    # Add remaining letters from standard alphabet
    for char in standard_alphabet:
        if char not in seen:
            permuted.append(char)
            seen.add(char)
    
    return permuted


def caesar_two_keys_encrypt(plaintext, key1, key2, alphabet, reverse_alphabet):
    """
    Encrypt text using two-key Caesar cipher.
    Step 1: Substitute using permuted alphabet
    Step 2: Apply Caesar shift with key1
    """
    permuted_alphabet = create_permuted_alphabet(key2)
    
    # Step 1: Substitute using permuted alphabet
    substituted = ""
    for char in plaintext:
        position = alphabet[char]
        substituted_char = permuted_alphabet[position]
        substituted += substituted_char
    
    # Step 2: Apply Caesar shift with key1
    ciphertext = ""
    for char in substituted:
        position = 0
        for i, letter in enumerate(permuted_alphabet):
            if letter == char:
                position = i
                break
        
        new_position = (position + key1) % 26
        encrypted_char = permuted_alphabet[new_position]
        ciphertext += encrypted_char
    
    return ciphertext


def caesar_two_keys_decrypt(ciphertext, key1, key2, alphabet, reverse_alphabet):
    """
    Decrypt text using two-key Caesar cipher.
    Reverse process of encryption
    """
    permuted_alphabet = create_permuted_alphabet(key2)
    
    # Step 1: Apply reverse shift with key1
    substituted = ""
    for char in ciphertext:
        position = 0
        for i, letter in enumerate(permuted_alphabet):
            if letter == char:
                position = i
                break
        
        new_position = (position - key1) % 26
        decrypted_char = permuted_alphabet[new_position]
        substituted += decrypted_char
    
    # Step 2: Reverse substitution using permuted alphabet
    plaintext = ""
    standard_alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                        'U', 'V', 'W', 'X', 'Y', 'Z']
    
    for char in substituted:
        position = 0
        for i, letter in enumerate(permuted_alphabet):
            if letter == char:
                position = i
                break
        
        original_char = standard_alphabet[position]
        plaintext += original_char
    
    return plaintext


def main():
    """Main function - interactive interface."""
    print("=" * 60)
    print("    CAESAR CIPHER WITH TWO KEYS - TASK 1.2")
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
        
        # Request key 1
        while True:
            key1_input = input("\nEnter key 1 (number 1-25): ").strip()
            key1 = validate_key1(key1_input)
            if key1 is not None:
                break
        
        # Request key 2
        while True:
            key2_input = input("Enter key 2 (min 7 letters): ").strip()
            key2 = validate_key2(key2_input)
            if key2 is not None:
                break
        
        print(f"\nPermuted alphabet generated from key 2:")
        permuted = create_permuted_alphabet(key2)
        print(''.join(permuted))
        
        # Request text
        while True:
            if choice == '1':
                text = input("\nEnter message to encrypt: ").strip()
            else:
                text = input("\nEnter ciphertext to decrypt: ").strip()
            
            if not text:
                print("ERROR: Text cannot be empty.")
                continue
            
            if validate_text(text):
                break
        
        # Process
        if choice == '1':
            print(f"\nOriginal text: {text}")
            prepared_text = prepare_text(text)
            print(f"Prepared text: {prepared_text}")
            
            ciphertext = caesar_two_keys_encrypt(prepared_text, key1, key2, 
                                                 alphabet, reverse_alphabet)
            
            print(f"\n{'=' * 60}")
            print(f"CIPHERTEXT: {ciphertext}")
            print(f"{'=' * 60}")
            
        else:
            prepared_text = prepare_text(text)
            print(f"\nCiphertext: {prepared_text}")
            
            plaintext = caesar_two_keys_decrypt(prepared_text, key1, key2, 
                                               alphabet, reverse_alphabet)
            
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
