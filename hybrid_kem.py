from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import mlkem, x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# A hybrid key establishment runs X25519 and ML-KEM-768 side by side and
# derives one key from both secrets, so an attacker must break both.
# This mirrors X25519MLKEM768, the hybrid that TLS 1.3 uses in current
# web browsers.


def derive_key(mlkem_secret, x25519_secret):
    # The ML-KEM secret comes first, as in X25519MLKEM768.
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b"practical hybrid key",
    ).derive(mlkem_secret + x25519_secret)


def bob_generate():
    return x25519.X25519PrivateKey.generate(), mlkem.MLKEM768PrivateKey.generate()


def bob_public_bytes(bob_keys):
    classical, quantum = bob_keys
    return classical.public_key().public_bytes_raw() + quantum.public_key().public_bytes_raw()


def alice_encapsulate(public_bytes):
    bob_x25519 = x25519.X25519PublicKey.from_public_bytes(public_bytes[:32])
    bob_mlkem = mlkem.MLKEM768PublicKey.from_public_bytes(public_bytes[32:])
    ephemeral = x25519.X25519PrivateKey.generate()
    x25519_secret = ephemeral.exchange(bob_x25519)
    mlkem_secret, mlkem_ciphertext = bob_mlkem.encapsulate()
    ciphertext = ephemeral.public_key().public_bytes_raw() + mlkem_ciphertext
    return derive_key(mlkem_secret, x25519_secret), ciphertext


def bob_decapsulate(bob_keys, ciphertext):
    classical, quantum = bob_keys
    ephemeral = x25519.X25519PublicKey.from_public_bytes(ciphertext[:32])
    x25519_secret = classical.exchange(ephemeral)
    mlkem_secret = quantum.decapsulate(ciphertext[32:])
    return derive_key(mlkem_secret, x25519_secret)


bob_keys = bob_generate()
public_bytes = bob_public_bytes(bob_keys)
print("Bob's public key: " + str(len(public_bytes)) + " bytes")

alice_key, ciphertext = alice_encapsulate(public_bytes)
print("Ciphertext: " + str(len(ciphertext)) + " bytes")

bob_key = bob_decapsulate(bob_keys, ciphertext)
print()
print("Key (according to Alice): " + alice_key.hex())
print("Key (according to Bob):   " + bob_key.hex())
