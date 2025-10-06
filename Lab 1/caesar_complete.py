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


# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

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


def validate_exchange_message(text):
    """Validate message for pair exchange (7-10 chars, uppercase A-Z, no spaces)."""
    if len(text) < 7 or len(text) > 10:
        print(f"ERROR: Message must contain 7-10 characters.")
        print(f"Length entered: {len(text)}")
        return False
    
    if ' ' in text:
        print(f"ERROR: Message must NOT contain spaces.")
        return False
    
    allowed_chars = set(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                         'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                         'U', 'V', 'W', 'X', 'Y', 'Z'])
    
    for char in text:
        if char not in allowed_chars:
            print(f"ERROR: Message must contain only uppercase letters A-Z.")
            print(f"Invalid character found: '{char}'")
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


# ============================================================================
# TASK 1.1: BASIC CAESAR CIPHER
# ============================================================================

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


# ============================================================================
# TASK 1.2: TWO-KEY CAESAR CIPHER
# ============================================================================

def create_permuted_alphabet(key2):
    """Create permuted alphabet based on key 2."""
    standard_alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
                        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
                        'U', 'V', 'W', 'X', 'Y', 'Z']
    
    permuted = []
    seen = set()
    
    for char in key2:
        if char not in seen:
            permuted.append(char)
            seen.add(char)
    
    for char in standard_alphabet:
        if char not in seen:
            permuted.append(char)
            seen.add(char)
    
    return permuted


def caesar_two_keys_encrypt(plaintext, key1, key2, alphabet, reverse_alphabet):
    """Encrypt text using two-key Caesar cipher."""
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
    """Decrypt text using two-key Caesar cipher."""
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
    
    # Step 2: Reverse substitution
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


# ============================================================================
# CRYPTANALYSIS: BRUTE FORCE ATTACK
# ============================================================================

def brute_force_attack(ciphertext, alphabet, reverse_alphabet):
    """
    Perform brute force attack on Caesar cipher.
    Tries all 25 possible keys and returns all decryptions.
    """
    print("\n" + "=" * 70)
    print("BRUTE FORCE ATTACK - TRYING ALL POSSIBLE KEYS")
    print("=" * 70)
    
    results = []
    
    for key in range(1, 26):
        decrypted = caesar_decrypt(ciphertext, key, alphabet, reverse_alphabet)
        results.append((key, decrypted))
        print(f"Key {key:2d}: {decrypted}")
    
    print("\n" + "=" * 70)
    return results


# ============================================================================
# CRYPTANALYSIS: FREQUENCY ANALYSIS
# ============================================================================

def calculate_frequency(text):
    """Calculate letter frequency in text."""
    frequency = {}
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
               'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
               'U', 'V', 'W', 'X', 'Y', 'Z']
    
    for letter in letters:
        frequency[letter] = 0
    
    total = 0
    for char in text:
        if char in frequency:
            frequency[char] += 1
            total += 1
    
    # Convert to percentages
    if total > 0:
        for letter in frequency:
            frequency[letter] = (frequency[letter] / total) * 100
    
    return frequency


def display_frequency_analysis(text):
    """Display frequency analysis with bar chart."""
    frequency = calculate_frequency(text)
    
    print("\n" + "=" * 70)
    print("FREQUENCY ANALYSIS")
    print("=" * 70)
    
    # Sort by frequency (descending)
    sorted_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    
    print("\nLetter frequencies (%):")
    print("-" * 70)
    
    for letter, freq in sorted_freq:
        if freq > 0:
            bar_length = int(freq * 2)  # Scale for visualization
            bar = "#" * bar_length
            print(f"{letter}: {freq:5.2f}% {bar}")
    
    print("-" * 70)
    
    # Display English letter frequencies for comparison
    print("\nExpected English frequencies (top 10):")
    print("E: 12.70%  T: 9.06%  A: 8.17%  O: 7.51%  I: 6.97%")
    print("N: 6.75%   S: 6.33%  H: 6.09%  R: 5.99%  D: 4.25%")
    print("=" * 70)


def frequency_analysis_attack(ciphertext, alphabet, reverse_alphabet):
    """
    Perform frequency analysis attack.
    Assumes 'E' is the most common letter in English.
    """
    print("\n" + "=" * 70)
    print("FREQUENCY ANALYSIS ATTACK")
    print("=" * 70)
    
    # Calculate frequency
    frequency = calculate_frequency(ciphertext)
    
    # Find most common letter
    most_common = max(frequency.items(), key=lambda x: x[1])
    most_common_letter = most_common[0]
    
    print(f"\nMost common letter in ciphertext: {most_common_letter} ({most_common[1]:.2f}%)")
    print(f"Assuming this corresponds to 'E' in plaintext...")
    
    # Calculate key: distance from E to most common letter
    e_position = alphabet['E']
    common_position = alphabet[most_common_letter]
    suggested_key = (common_position - e_position) % 26
    
    if suggested_key == 0:
        suggested_key = 26
    
    print(f"\nSuggested key: {suggested_key}")
    
    # Try decryption with suggested key
    decrypted = caesar_decrypt(ciphertext, suggested_key, alphabet, reverse_alphabet)
    print(f"\nDecrypted text: {decrypted}")
    
    # Also try other common letters (T, A, O, I, N)
    common_english = ['E', 'T', 'A', 'O', 'I', 'N']
    print("\n" + "-" * 70)
    print("Alternative decryptions (assuming other common letters):")
    print("-" * 70)
    
    for assumed_letter in common_english[1:]:  # Skip E, already done
        assumed_position = alphabet[assumed_letter]
        alt_key = (common_position - assumed_position) % 26
        if alt_key == 0:
            alt_key = 26
        alt_decrypted = caesar_decrypt(ciphertext, alt_key, alphabet, reverse_alphabet)
        print(f"If '{most_common_letter}' = '{assumed_letter}', key={alt_key:2d}: {alt_decrypted}")
    
    print("=" * 70)
    return suggested_key, decrypted


# ============================================================================
# TASK 1.3: PAIR EXCHANGE SIMULATION
# ============================================================================

def simulate_exchange(alphabet, reverse_alphabet):
    """Simulate message exchange between two students."""
    print("\n" + "=" * 70)
    print("PAIR EXCHANGE SIMULATION - TASK 1.3")
    print("=" * 70)
    print("\nMessage requirements: 7-10 characters, uppercase A-Z, no spaces")
    print()
    
    # STAGE 1: Student A sends message
    print("=" * 70)
    print("STAGE 1: Student A (Caraman Mihai) sends message")
    print("=" * 70)
    
    while True:
        key_a_input = input("\nStudent A - Enter key (1-25): ").strip()
        key_a = validate_key(key_a_input)
        if key_a is not None:
            break
    
    while True:
        message_a = input("Student A - Enter message (7-10 chars, uppercase, no spaces): ").strip()
        if validate_exchange_message(message_a):
            break
    
    ciphertext_a = caesar_encrypt(message_a, key_a, alphabet, reverse_alphabet)
    
    print(f"\nStudent A encrypts...")
    print(f"  Original:  {message_a}")
    print(f"  Key:       {key_a}")
    print(f"  Encrypted: {ciphertext_a}")
    print(f"\n>>> Student A sends '{ciphertext_a}' with key {key_a} to Student B")
    
    # STAGE 2: Student B decrypts
    print("\n" + "=" * 70)
    print("STAGE 2: Student B receives and decrypts")
    print("=" * 70)
    
    decrypted_a = caesar_decrypt(ciphertext_a, key_a, alphabet, reverse_alphabet)
    print(f"\nStudent B decrypts...")
    print(f"  Received:  {ciphertext_a}")
    print(f"  Key:       {key_a}")
    print(f"  Decrypted: {decrypted_a}")
    print(f"  Status:    {'SUCCESS' if decrypted_a == message_a else 'ERROR'}")
    
    # STAGE 3: Student B replies
    print("\n" + "=" * 70)
    print("STAGE 3: Student B sends reply")
    print("=" * 70)
    
    while True:
        key_b_input = input("\nStudent B - Enter key (1-25): ").strip()
        key_b = validate_key(key_b_input)
        if key_b is not None:
            break
    
    while True:
        message_b = input("Student B - Enter reply (7-10 chars, uppercase, no spaces): ").strip()
        if validate_exchange_message(message_b):
            break
    
    ciphertext_b = caesar_encrypt(message_b, key_b, alphabet, reverse_alphabet)
    
    print(f"\nStudent B encrypts...")
    print(f"  Original:  {message_b}")
    print(f"  Key:       {key_b}")
    print(f"  Encrypted: {ciphertext_b}")
    print(f"\n>>> Student B sends '{ciphertext_b}' with key {key_b} to Student A")
    
    # STAGE 4: Student A decrypts reply
    print("\n" + "=" * 70)
    print("STAGE 4: Student A receives and decrypts reply")
    print("=" * 70)
    
    decrypted_b = caesar_decrypt(ciphertext_b, key_b, alphabet, reverse_alphabet)
    print(f"\nStudent A decrypts...")
    print(f"  Received:  {ciphertext_b}")
    print(f"  Key:       {key_b}")
    print(f"  Decrypted: {decrypted_b}")
    print(f"  Status:    {'SUCCESS' if decrypted_b == message_b else 'ERROR'}")
    
    # Summary
    print("\n" + "=" * 70)
    print("EXCHANGE SUMMARY")
    print("=" * 70)
    print(f"\nA -> B: '{message_a}' (key={key_a}) -> '{ciphertext_a}' -> '{decrypted_a}'")
    print(f"B -> A: '{message_b}' (key={key_b}) -> '{ciphertext_b}' -> '{decrypted_b}'")
    print("=" * 70)


# ============================================================================
# INTERACTIVE MENUS
# ============================================================================

def task_1_1_menu(alphabet, reverse_alphabet):
    """Task 1.1: Basic Caesar cipher menu."""
    print("\n" + "=" * 70)
    print("TASK 1.1 - BASIC CAESAR CIPHER")
    print("=" * 70)
    
    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Back to main menu")
        
        choice = input("\nEnter option (1-3): ").strip()
        
        if choice == '3':
            break
        
        if choice not in ['1', '2']:
            print("Invalid option!")
            continue
        
        while True:
            key_input = input("\nEnter key (1-25): ").strip()
            key = validate_key(key_input)
            if key is not None:
                break
        
        while True:
            text = input(f"Enter {'plaintext' if choice == '1' else 'ciphertext'}: ").strip()
            if not text:
                print("ERROR: Text cannot be empty.")
                continue
            if validate_text(text):
                break
        
        prepared = prepare_text(text)
        
        if choice == '1':
            result = caesar_encrypt(prepared, key, alphabet, reverse_alphabet)
            print(f"\nOriginal:   {text}")
            print(f"Prepared:   {prepared}")
            print(f"Encrypted:  {result}")
        else:
            result = caesar_decrypt(prepared, key, alphabet, reverse_alphabet)
            print(f"\nCiphertext: {prepared}")
            print(f"Decrypted:  {result}")


def task_1_2_menu(alphabet, reverse_alphabet):
    """Task 1.2: Two-key Caesar cipher menu."""
    print("\n" + "=" * 70)
    print("TASK 1.2 - TWO-KEY CAESAR CIPHER")
    print("=" * 70)
    
    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Back to main menu")
        
        choice = input("\nEnter option (1-3): ").strip()
        
        if choice == '3':
            break
        
        if choice not in ['1', '2']:
            print("Invalid option!")
            continue
        
        while True:
            key1_input = input("\nEnter key 1 (1-25): ").strip()
            key1 = validate_key(key1_input)
            if key1 is not None:
                break
        
        while True:
            key2_input = input("Enter key 2 (min 7 letters): ").strip()
            key2 = validate_key2(key2_input)
            if key2 is not None:
                break
        
        permuted = create_permuted_alphabet(key2)
        print(f"\nPermuted alphabet: {''.join(permuted)}")
        
        while True:
            text = input(f"\nEnter {'plaintext' if choice == '1' else 'ciphertext'}: ").strip()
            if not text:
                print("ERROR: Text cannot be empty.")
                continue
            if validate_text(text):
                break
        
        prepared = prepare_text(text)
        
        if choice == '1':
            result = caesar_two_keys_encrypt(prepared, key1, key2, alphabet, reverse_alphabet)
            print(f"\nOriginal:   {text}")
            print(f"Prepared:   {prepared}")
            print(f"Encrypted:  {result}")
        else:
            result = caesar_two_keys_decrypt(prepared, key1, key2, alphabet, reverse_alphabet)
            print(f"\nCiphertext: {prepared}")
            print(f"Decrypted:  {result}")


def cryptanalysis_menu(alphabet, reverse_alphabet):
    """Cryptanalysis tools menu."""
    print("\n" + "=" * 70)
    print("CRYPTANALYSIS TOOLS")
    print("=" * 70)
    
    while True:
        print("\n1. Brute Force Attack (try all keys)")
        print("2. Frequency Analysis")
        print("3. Frequency-Based Attack")
        print("4. Back to main menu")
        
        choice = input("\nEnter option (1-4): ").strip()
        
        if choice == '4':
            break
        
        if choice not in ['1', '2', '3']:
            print("Invalid option!")
            continue
        
        while True:
            ciphertext = input("\nEnter ciphertext to analyze: ").strip()
            if not ciphertext:
                print("ERROR: Ciphertext cannot be empty.")
                continue
            if validate_text(ciphertext):
                break
        
        prepared = prepare_text(ciphertext)
        
        if choice == '1':
            brute_force_attack(prepared, alphabet, reverse_alphabet)
            input("\nPress Enter to continue...")
        elif choice == '2':
            display_frequency_analysis(prepared)
            input("\nPress Enter to continue...")
        elif choice == '3':
            frequency_analysis_attack(prepared, alphabet, reverse_alphabet)
            input("\nPress Enter to continue...")


# ============================================================================
# MAIN PROGRAM
# ============================================================================

def main():
    """Main program with complete menu system."""
    print("\n" + "=" * 70)
    print("  COMPLETE CAESAR CIPHER SUITE - ALL TASKS + CRYPTANALYSIS")
    print("=" * 70)
    print("\n  Author: Caraman Mihai")
    print("  Group:  FAF-233")
    print("  Lab:    Cryptography and Networks - Lab 1")
    print("=" * 70)
    
    alphabet, reverse_alphabet = create_alphabet_mapping()
    
    while True:
        print("\n" + "=" * 70)
        print("MAIN MENU")
        print("=" * 70)
        print("\n[Laboratory Tasks]")
        print("1. Task 1.1 - Basic Caesar Cipher")
        print("2. Task 1.2 - Two-Key Caesar Cipher")
        print("3. Task 1.3 - Pair Exchange Simulation")
        print("\n[Cryptanalysis Tools]")
        print("4. Brute Force & Frequency Analysis")
        print("\n[Other]")
        print("5. About")
        print("6. Exit")
        
        choice = input("\nEnter option (1-6): ").strip()
        
        if choice == '1':
            task_1_1_menu(alphabet, reverse_alphabet)
        elif choice == '2':
            task_1_2_menu(alphabet, reverse_alphabet)
        elif choice == '3':
            simulate_exchange(alphabet, reverse_alphabet)
        elif choice == '4':
            cryptanalysis_menu(alphabet, reverse_alphabet)
        elif choice == '5':
            print("\n" + "=" * 70)
            print("ABOUT THIS PROGRAM")
            print("=" * 70)
            print("\nThis is a complete Caesar cipher implementation combining:")
            print("  - Task 1.1: Basic Caesar cipher (manual encoding)")
            print("  - Task 1.2: Two-key Caesar with alphabet permutation")
            print("  - Task 1.3: Pair message exchange simulation")
            print("  - Brute force attack (try all 25 keys)")
            print("  - Frequency analysis (letter distribution)")
            print("  - Statistical cryptanalysis")
            print("\nFeatures:")
            print("  - No ord()/chr() functions (manual alphabet mapping)")
            print("  - Comprehensive input validation")
            print("  - Interactive menus")
            print("  - Educational cryptanalysis tools")
            print("\nSecurity Note:")
            print("  Caesar cipher is NOT secure for real-world use!")
            print("  This is for educational purposes only.")
            print("=" * 70)
            input("\nPress Enter to continue...")
        elif choice == '6':
            print("\n" + "=" * 70)
            print("Thank you for using the Caesar Cipher Suite!")
            print("Goodbye!")
            print("=" * 70)
            break
        else:
            print("\nInvalid option! Please choose 1-6.")


if __name__ == "__main__":
    main()
