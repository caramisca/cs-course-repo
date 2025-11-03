"""
Quick test script to demonstrate the improved input validation.
"""

from des_round_key import DESRoundKeyGenerator

print("="*80)
print(" " * 15 + "TEST: Validarea îmbunătățită a cheii K+")
print("="*80)

# Test cases
test_cases = [
    ("Valid 56-bit key", "0" * 56, True),
    ("Valid alternating pattern", "01" * 28, True),
    ("Too long (68 bits)", "01" * 34, False),
    ("Too short (50 bits)", "01" * 25, False),
    ("Contains invalid chars", "012345", False),
    ("Empty string", "", False),
]

for name, key, should_pass in test_cases:
    print(f"\n{'='*80}")
    print(f"Test: {name}")
    print(f"Input: {key[:20]}{'...' if len(key) > 20 else ''} (length: {len(key)})")
    print("-"*80)
    
    try:
        generator = DESRoundKeyGenerator(key)
        if should_pass:
            print("✅ PASS: Key accepted (as expected)")
        else:
            print("❌ FAIL: Key should have been rejected but was accepted!")
    except ValueError as e:
        if not should_pass:
            print(f"✅ PASS: Key rejected (as expected)")
            print(f"   Error message: {e}")
        else:
            print(f"❌ FAIL: Key should have been accepted but was rejected!")
            print(f"   Error message: {e}")

print("\n" + "="*80)
print("Test complet!")
print("="*80 + "\n")
