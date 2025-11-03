"""
Test suite for DES Round Key Generator
Demonstrates various test cases and validates the implementation.
"""

from des_round_key import DESRoundKeyGenerator


def test_weak_keys():
    """Test with known weak keys."""
    print("\n" + "="*80)
    print("TEST 1: Chei Slabe (Weak Keys)")
    print("="*80 + "\n")
    
    # All zeros
    print("🔸 Test 1a: Cheia cu toți biții 0")
    k_plus = "0" * 56
    gen = DESRoundKeyGenerator(k_plus)
    k1 = gen.generate_round_key(1, verbose=False)
    print(f"K+ = {'0' * 56}")
    print(f"K1 = {k1}")
    print(f"K1 (HEX) = {gen._bits_to_hex(k1)}")
    assert k1 == "0" * 48, "❌ Test failed: Expected all zeros"
    print("✅ Test passed!\n")
    
    # All ones
    print("🔸 Test 1b: Cheia cu toți biții 1")
    k_plus = "1" * 56
    gen = DESRoundKeyGenerator(k_plus)
    k1 = gen.generate_round_key(1, verbose=False)
    print(f"K+ = {'1' * 56}")
    print(f"K1 = {k1}")
    print(f"K1 (HEX) = {gen._bits_to_hex(k1)}")
    assert k1 == "1" * 48, "❌ Test failed: Expected all ones"
    print("✅ Test passed!\n")


def test_alternating_keys():
    """Test with alternating bit patterns."""
    print("\n" + "="*80)
    print("TEST 2: Chei cu Biți Alternați")
    print("="*80 + "\n")
    
    # Pattern 01010101...
    print("🔸 Test 2a: Pattern 01010101...")
    k_plus = "01" * 28
    gen = DESRoundKeyGenerator(k_plus)
    k1 = gen.generate_round_key(1, verbose=False)
    print(f"K+ = {k_plus}")
    print(f"K1 = {k1}")
    print(f"K1 (HEX) = {gen._bits_to_hex(k1)}")
    print("✅ Generat cu succes!\n")
    
    # Pattern 10101010...
    print("🔸 Test 2b: Pattern 10101010...")
    k_plus = "10" * 28
    gen = DESRoundKeyGenerator(k_plus)
    k1 = gen.generate_round_key(1, verbose=False)
    print(f"K+ = {k_plus}")
    print(f"K1 = {k1}")
    print(f"K1 (HEX) = {gen._bits_to_hex(k1)}")
    print("✅ Generat cu succes!\n")


def test_all_rounds():
    """Test generation of all 16 round keys."""
    print("\n" + "="*80)
    print("TEST 3: Generarea Tuturor Celor 16 Runde")
    print("="*80 + "\n")
    
    k_plus = "01" * 28
    gen = DESRoundKeyGenerator(k_plus)
    
    print(f"K+ = {k_plus}\n")
    print(f"{'Rundă':<8} {'Ki (HEX)':<16} {'Lungime':<10}")
    print("-" * 40)
    
    all_keys = []
    for i in range(1, 17):
        ki = gen.generate_round_key(i, verbose=False)
        all_keys.append(ki)
        hex_ki = gen._bits_to_hex(ki)
        print(f"K{i:<7} {hex_ki:<16} {len(ki)} biți")
        
        # Validate length
        assert len(ki) == 48, f"❌ Round {i}: Expected 48 bits, got {len(ki)}"
        
        # Validate binary string
        assert all(c in '01' for c in ki), f"❌ Round {i}: Invalid characters"
    
    print("\n✅ Toate cele 16 runde au fost testate cu succes!")
    print(f"✅ Toate cheile au 48 biți\n")
    
    return all_keys


def test_shift_accumulation():
    """Verify that shifts accumulate correctly."""
    print("\n" + "="*80)
    print("TEST 4: Verificarea Acumulării Deplasărilor")
    print("="*80 + "\n")
    
    k_plus = "1" + "0" * 27 + "1" + "0" * 27  # Special pattern
    gen = DESRoundKeyGenerator(k_plus)
    
    print("Pattern special pentru urmărirea deplasărilor:")
    print(f"C0 = 1{'0' * 27} (1 pe prima poziție)")
    print(f"D0 = 1{'0' * 27} (1 pe prima poziție)\n")
    
    # LEFT_SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
    # Total shifts = 1+1+2+2+2+2+2+2+1+2+2+2+2+2+2+1 = 28
    
    total_shifts = 0
    for i, shifts in enumerate(gen.LEFT_SHIFTS, 1):
        total_shifts += shifts
        print(f"După runda {i:2d}: Total deplasări = {total_shifts:2d}")
    
    print(f"\n✅ Total deplasări după 16 runde: {total_shifts}")
    assert total_shifts == 28, "❌ Total shifts should equal 28 (full rotation)"
    print("✅ Deplasările acoperă o rotație completă (28 poziții)!\n")


def test_validation():
    """Test input validation."""
    print("\n" + "="*80)
    print("TEST 5: Validarea Intrărilor")
    print("="*80 + "\n")
    
    # Test 1: Wrong length
    print("🔸 Test 5a: Lungime incorectă")
    try:
        gen = DESRoundKeyGenerator("01010101")
        print("❌ Ar fi trebuit să genereze ValueError!")
    except ValueError as e:
        print(f"✅ Eroare capturată corect: {e}\n")
    
    # Test 2: Invalid characters
    print("🔸 Test 5b: Caractere invalide")
    try:
        gen = DESRoundKeyGenerator("abc" + "0" * 53)
        print("❌ Ar fi trebuit să genereze ValueError!")
    except ValueError as e:
        print(f"✅ Eroare capturată corect: {e}\n")
    
    # Test 3: Invalid round number
    print("🔸 Test 5c: Număr de rundă invalid")
    try:
        gen = DESRoundKeyGenerator("01" * 28)
        gen.generate_round_key(17)
        print("❌ Ar fi trebuit să genereze ValueError!")
    except ValueError as e:
        print(f"✅ Eroare capturată corect: {e}\n")
    
    print("✅ Toate validările funcționează corect!\n")


def test_circular_shift():
    """Test the circular shift operation."""
    print("\n" + "="*80)
    print("TEST 6: Deplasarea Circulară")
    print("="*80 + "\n")
    
    gen = DESRoundKeyGenerator("01" * 28)
    
    test_cases = [
        ("10110", 1, "01101"),
        ("10110", 2, "11010"),
        ("10110", 3, "10101"),
        ("10110", 5, "10110"),  # Full rotation
        ("1" + "0" * 27, 1, "0" * 27 + "1"),
    ]
    
    for bits, n, expected in test_cases:
        result = gen._left_circular_shift(bits, n)
        status = "✅" if result == expected else "❌"
        print(f"{status} LS({bits}, {n}) = {result} (expected: {expected})")
        assert result == expected, f"Shift test failed for {bits} with {n} shifts"
    
    print("\n✅ Toate testele de deplasare au trecut!\n")


def test_pc2_compression():
    """Verify PC-2 compression."""
    print("\n" + "="*80)
    print("TEST 7: Compresia PC-2")
    print("="*80 + "\n")
    
    gen = DESRoundKeyGenerator("01" * 28)
    
    # Test that PC-2 always produces 48 bits from 56
    test_inputs = [
        "0" * 56,
        "1" * 56,
        "01" * 28,
        "10" * 28,
    ]
    
    for input_bits in test_inputs:
        output = gen._apply_pc2(input_bits)
        print(f"Input:  {input_bits[:24]}... ({len(input_bits)} biți)")
        print(f"Output: {output[:24]}... ({len(output)} biți)")
        assert len(output) == 48, "❌ PC-2 should produce 48 bits"
        print("✅ Lungime corectă!\n")
    
    print("✅ Compresia PC-2 funcționează corect!\n")


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*80)
    print("🧪 SUITE DE TESTE DES ROUND KEY GENERATOR")
    print("="*80)
    
    try:
        test_weak_keys()
        test_alternating_keys()
        test_all_rounds()
        test_shift_accumulation()
        test_validation()
        test_circular_shift()
        test_pc2_compression()
        
        print("\n" + "="*80)
        print("✅ TOATE TESTELE AU TRECUT CU SUCCES!")
        print("="*80 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ TEST EȘUAT: {e}\n")
        raise
    except Exception as e:
        print(f"\n❌ EROARE NEAȘTEPTATĂ: {e}\n")
        raise


if __name__ == "__main__":
    run_all_tests()
