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
            return None
    except ValueError:
        print(f"ERROR: Key must be an integer.")
        return None


def validate_exchange_message(text):
    """
    Validate message for pair exchange.
    Requirements: 7-10 characters, uppercase A-Z only, no spaces
    """
    # Check length
    if len(text) < 7 or len(text) > 10:
        print(f"ERROR: Message must contain 7-10 characters.")
        print(f"Length entered: {len(text)}")
        return False
    
    # Check for spaces
    if ' ' in text:
        print(f"ERROR: Message must NOT contain spaces.")
        return False
    
    # Check if all characters are uppercase A-Z
    allowed_chars = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                         'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                         'U', 'V', 'W', 'X', 'Y', 'Z'])
    
    for char in text:
        if char not in allowed_chars:
            print(f"ERROR: Message must contain only uppercase letters A-Z.")
            print(f"Invalid character found: '{char}'")
            return False
    
    return True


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


def simulate_exchange():
    """Simulate message exchange between two students."""
    print("=" * 70)
    print("    MESSAGE EXCHANGE SIMULATION - TASK 1.3")
    print("=" * 70)
    print()
    
    alphabet, reverse_alphabet = create_alphabet_mapping()
    
    print("This program simulates encrypted message exchange between")
    print("Student A (Caraman Mihai) and Student B (Pair partner).")
    print()
    print("Message requirements:")
    print("  - Length: 7-10 characters")
    print("  - Format: Uppercase A-Z only")
    print("  - No spaces")
    print()
    
    # STAGE 1: Student A sends message to Student B
    print("=" * 70)
    print("STAGE 1: Student A (Caraman Mihai) sends message")
    print("=" * 70)
    print()
    
    while True:
        key_a_input = input("Student A - Enter key (1-25): ").strip()
        key_a = validate_key(key_a_input)
        if key_a is not None:
            break
    
    while True:
        message_a = input("Student A - Enter message (7-10 chars, uppercase, no spaces): ").strip()
        if validate_exchange_message(message_a):
            break
    
    ciphertext_a = caesar_encrypt(message_a, key_a, alphabet, reverse_alphabet)
    
    print(f"\nStudent A encrypts the message...")
    print(f"  Original message:  {message_a}")
    print(f"  Key used:          {key_a}")
    print(f"  Encrypted message: {ciphertext_a}")
    print(f"\nStudent A sends: '{ciphertext_a}' to Student B")
    print(f"Student A communicates the key: {key_a}")
    
    # STAGE 2: Student B receives and decrypts
    print()
    print("=" * 70)
    print("STAGE 2: Student B receives and decrypts message")
    print("=" * 70)
    print()
    
    print(f"Student B receives message: '{ciphertext_a}'")
    print(f"Student B receives key: {key_a}")
    
    decrypted_message_a = caesar_decrypt(ciphertext_a, key_a, alphabet, reverse_alphabet)
    
    print(f"\nStudent B decrypts the message...")
    print(f"  Encrypted message: {ciphertext_a}")
    print(f"  Key used:          {key_a}")
    print(f"  Decrypted message: {decrypted_message_a}")
    
    if decrypted_message_a == message_a:
        print(f"\n[SUCCESS] Message decrypted correctly!")
    else:
        print(f"\n[ERROR] Decrypted message doesn't match original!")
    
    # STAGE 3: Student B sends reply to Student A
    print()
    print("=" * 70)
    print("STAGE 3: Student B sends reply")
    print("=" * 70)
    print()
    
    while True:
        key_b_input = input("Student B - Enter key (1-25): ").strip()
        key_b = validate_key(key_b_input)
        if key_b is not None:
            break
    
    while True:
        message_b = input("Student B - Enter reply message (7-10 chars, uppercase, no spaces): ").strip()
        if validate_exchange_message(message_b):
            break
    
    ciphertext_b = caesar_encrypt(message_b, key_b, alphabet, reverse_alphabet)
    
    print(f"\nStudent B encrypts the reply...")
    print(f"  Original message:  {message_b}")
    print(f"  Key used:          {key_b}")
    print(f"  Encrypted message: {ciphertext_b}")
    print(f"\nStudent B sends: '{ciphertext_b}' to Student A")
    print(f"Student B communicates the key: {key_b}")
    
    # STAGE 4: Student A receives and decrypts reply
    print()
    print("=" * 70)
    print("STAGE 4: Student A receives and decrypts reply")
    print("=" * 70)
    print()
    
    print(f"Student A receives message: '{ciphertext_b}'")
    print(f"Student A receives key: {key_b}")
    
    decrypted_message_b = caesar_decrypt(ciphertext_b, key_b, alphabet, reverse_alphabet)
    
    print(f"\nStudent A decrypts the message...")
    print(f"  Encrypted message: {ciphertext_b}")
    print(f"  Key used:          {key_b}")
    print(f"  Decrypted message: {decrypted_message_b}")
    
    if decrypted_message_b == message_b:
        print(f"\n[SUCCESS] Reply decrypted correctly!")
    else:
        print(f"\n[ERROR] Decrypted reply doesn't match original!")
    
    # EXCHANGE SUMMARY
    print()
    print("=" * 70)
    print("EXCHANGE SUMMARY")
    print("=" * 70)
    print()
    print("Direction A -> B:")
    print(f"  Student A message:     {message_a}")
    print(f"  Key A:                 {key_a}")
    print(f"  Ciphertext:            {ciphertext_a}")
    print(f"  Student B decrypts to: {decrypted_message_a}")
    print(f"  Status:                {'CORRECT' if decrypted_message_a == message_a else 'ERROR'}")
    print()
    print("Direction B -> A:")
    print(f"  Student B message:     {message_b}")
    print(f"  Key B:                 {key_b}")
    print(f"  Ciphertext:            {ciphertext_b}")
    print(f"  Student A decrypts to: {decrypted_message_b}")
    print(f"  Status:                {'CORRECT' if decrypted_message_b == message_b else 'ERROR'}")
    print()
    print("=" * 70)


def manual_mode():
    """Manual mode for quick encryption/decryption."""
    print("=" * 70)
    print("    MANUAL MODE - ENCRYPT/DECRYPT")
    print("=" * 70)
    print()
    
    alphabet, reverse_alphabet = create_alphabet_mapping()
    
    while True:
        print("\nChoose operation:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Back to main menu")
        print()
        
        choice = input("Enter option (1/2/3): ").strip()
        
        if choice == '3':
            break
        
        if choice not in ['1', '2']:
            print("Invalid option! Choose 1, 2 or 3.")
            continue
        
        while True:
            key_input = input("\nEnter key (1-25): ").strip()
            key = validate_key(key_input)
            if key is not None:
                break
        
        while True:
            if choice == '1':
                message = input("Enter message (7-10 chars, uppercase, no spaces): ").strip()
            else:
                message = input("Enter ciphertext (7-10 chars, uppercase): ").strip()
            
            if validate_exchange_message(message):
                break
        
        if choice == '1':
            result = caesar_encrypt(message, key, alphabet, reverse_alphabet)
            print(f"\nOriginal message:  {message}")
            print(f"Key:               {key}")
            print(f"Ciphertext:        {result}")
        else:
            result = caesar_decrypt(message, key, alphabet, reverse_alphabet)
            print(f"\nCiphertext:        {message}")
            print(f"Key:               {key}")
            print(f"Decrypted message: {result}")


def main():
    """Main function - menu."""
    print()
    print("=" * 70)
    print("    CAESAR CIPHER - MESSAGE EXCHANGE - TASK 1.3")
    print("=" * 70)
    print()
    
    while True:
        print("\nMain menu:")
        print("1. Simulate message exchange (Student A <-> Student B)")
        print("2. Manual mode (quick encrypt/decrypt)")
        print("3. Exit")
        print()
        
        choice = input("Enter option (1/2/3): ").strip()
        
        if choice == '1':
            simulate_exchange()
        elif choice == '2':
            manual_mode()
        elif choice == '3':
            print("\nGoodbye!")
            break
        else:
            print("Invalid option! Choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
