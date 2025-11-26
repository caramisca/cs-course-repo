"""
Script pentru generarea exemplelor pentru raportul de laborator.
"""

from rsa_cryptography import RSAExamples

# Rulează toate exemplele
print("Generare exemple pentru raport...\n")

RSAExamples.example_basic_encryption()
RSAExamples.example_text_encryption()
RSAExamples.example_digital_signature()
RSAExamples.example_euler_theorem()
RSAExamples.example_prime_generation()
RSAExamples.example_attack_small_primes()

print("\nToate exemplele au fost generate cu succes!")
