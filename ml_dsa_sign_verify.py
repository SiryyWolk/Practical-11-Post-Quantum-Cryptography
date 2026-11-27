from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519, mldsa

# ML-DSA (FIPS 204) is a lattice-based digital signature scheme.  The
# message is passed to sign() and verify() directly; ML-DSA hashes it
# internally, so there is no separate hash algorithm to choose.

message = b"Pay Bob EUR 0100"

algorithms = (
    ("ML-DSA-44", mldsa.MLDSA44PrivateKey),
    ("ML-DSA-65", mldsa.MLDSA65PrivateKey),
    ("ML-DSA-87", mldsa.MLDSA87PrivateKey),
    ("Ed25519", ed25519.Ed25519PrivateKey),
)

for name, private_key_type in algorithms:
    private_key = private_key_type.generate()
    public_key = private_key.public_key()
    public_key_bytes = public_key.public_bytes_raw()
    signature = private_key.sign(message)

    print(
        f"{name}: public key {len(public_key_bytes)} bytes, "
        f"signature {len(signature)} bytes"
    )

    if name == "ML-DSA-65":
        print(signature.hex())
        public_key.verify(signature, message)
        print("The signature is valid for the original message.")
        try:
            public_key.verify(signature, b"Pay Bob EUR 9000")
        except InvalidSignature:
            print("The signature is invalid for the changed message.")
        else:
            raise RuntimeError("The signature unexpectedly verified for a changed message.")
