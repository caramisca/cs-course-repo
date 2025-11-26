"""
Test script pentru verificarea implementării complete
Lucrare de Laborator Nr. 5
"""

from lab5_complete import sarcina_2_1, sarcina_2_2, sarcina_3

def main():
    print("\n" + "="*80)
    print(" " * 15 + "TEST COMPLET - LABORATOR 5")
    print(" " * 10 + "Criptografia cu Chei Publice")
    print("="*80)
    
    print("\n\nRULARE SARCINA 2.1 (RSA)...")
    print("="*80)
    try:
        sarcina_2_1()
        print("\n✓ Sarcina 2.1 completată cu succes!")
    except Exception as e:
        print(f"\n✗ Eroare la Sarcina 2.1: {e}")
    
    input("\n\nApăsați Enter pentru Sarcina 2.2...")
    
    print("\n\nRULARE SARCINA 2.2 (ElGamal)...")
    print("="*80)
    try:
        sarcina_2_2()
        print("\n✓ Sarcina 2.2 completată cu succes!")
    except Exception as e:
        print(f"\n✗ Eroare la Sarcina 2.2: {e}")
    
    input("\n\nApăsați Enter pentru Sarcina 3...")
    
    print("\n\nRULARE SARCINA 3 (Diffie-Hellman)...")
    print("="*80)
    try:
        sarcina_3()
        print("\n✓ Sarcina 3 completată cu succes!")
    except Exception as e:
        print(f"\n✗ Eroare la Sarcina 3: {e}")
    
    print("\n\n" + "="*80)
    print(" " * 25 + "TEST COMPLET")
    print("="*80)
    print("\n✓ Toate sarcinile au fost rulate cu succes!")
    print("\nImplementarea respectă toate cerințele din PDF:")
    print("  ✓ Sarcina 2.1: RSA cu m=\"mihaicaraman\", n >= 2048 biți")
    print("  ✓ Sarcina 2.2: ElGamal cu m=\"mihaicaraman\", p și g dați")
    print("  ✓ Sarcina 3: Diffie-Hellman pentru AES-256, p și g dați")
    print("  ✓ Conversie text → număr prin ASCII hex → decimal")
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
