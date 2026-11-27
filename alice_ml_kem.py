from cryptography.hazmat.primitives.asymmetric import mlkem

# Alice's side of ML-KEM-768 key establishment.
# Run this program SECOND, after Bob has printed his public key.

# Step 2: Alice rebuilds Bob's public key from the bytes she received,
# encapsulates, and sends the ciphertext back to Bob.

bob_public_key_hex = input("Paste Bob's public key (hex) and press Enter: ").strip()
bob_public_key_bytes = bytes.fromhex(bob_public_key_hex)
print("Public key received (" + str(len(bob_public_key_bytes)) + " bytes).")

bob_public_key = mlkem.MLKEM768PublicKey.from_public_bytes(bob_public_key_bytes)

# encapsulate() picks a fresh random shared secret and returns it together
# with a ciphertext that only Bob's private key can turn back into it.

alice_shared_key_bytes, ciphertext = bob_public_key.encapsulate()

print()
print("Ciphertext (" + str(len(ciphertext)) + " bytes):")
print(ciphertext.hex())
print()
print("Copy the hex above into bob_ml_kem.py.")

print()
print("Shared Key (according to Alice): " + alice_shared_key_bytes.hex())
