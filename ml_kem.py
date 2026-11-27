from cryptography.hazmat.primitives.asymmetric import mlkem

# ML-KEM (FIPS 203) is a lattice-based key encapsulation mechanism.
# Bob publishes a public key; Alice uses it to produce a fresh shared
# secret and a ciphertext that only Bob can turn back into the secret.

# Step 1: Bob generates a key pair and sends the public key to Alice.

bob_private_key = mlkem.MLKEM768PrivateKey.generate()
bob_public_key_bytes = bob_private_key.public_key().public_bytes_raw()
print("Bob's public key (" + str(len(bob_public_key_bytes)) + " bytes):")
print(bob_public_key_bytes.hex())

# Step 2: Alice rebuilds Bob's public key from the bytes she received,
# encapsulates, and sends the ciphertext to Bob.

bob_public_key = mlkem.MLKEM768PublicKey.from_public_bytes(bob_public_key_bytes)
alice_shared_key_bytes, ciphertext = bob_public_key.encapsulate()
print()
print("Ciphertext (" + str(len(ciphertext)) + " bytes):")
print(ciphertext.hex())

# Step 3: Bob decapsulates the ciphertext with his private key.

bob_shared_key_bytes = bob_private_key.decapsulate(ciphertext)

print()
print("Shared Key (according to Alice): " + alice_shared_key_bytes.hex())
print("Shared Key (according to Bob):   " + bob_shared_key_bytes.hex())
