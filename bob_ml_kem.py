from cryptography.hazmat.primitives.asymmetric import mlkem

# Bob's side of ML-KEM-768 key establishment.
# Run this program FIRST, in its own terminal window.

# Step 1: Bob generates a key pair and sends the public key to Alice.
# The private key stays in this program's memory and never leaves it.

bob_private_key = mlkem.MLKEM768PrivateKey.generate()
bob_public_key_bytes = bob_private_key.public_key().public_bytes_raw()

print("Bob's public key (" + str(len(bob_public_key_bytes)) + " bytes):")
print(bob_public_key_bytes.hex())
print()
print("Copy the hex above into alice_ml_kem.py.")
print()

# Bob must keep running (and keep his private key) while Alice works,
# so we wait here with input() until the ciphertext is pasted in.

ciphertext_hex = input("Paste Alice's ciphertext (hex) and press Enter: ").strip()
ciphertext = bytes.fromhex(ciphertext_hex)
print("Ciphertext received (" + str(len(ciphertext)) + " bytes).")

# Step 3: Bob decapsulates the ciphertext with his private key.
# Note: if the ciphertext was altered, ML-KEM does NOT raise an exception.
# Bob just ends up with a different (useless) secret.

bob_shared_key_bytes = bob_private_key.decapsulate(ciphertext)

print()
print("Shared Key (according to Bob): " + bob_shared_key_bytes.hex())
