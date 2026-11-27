# Practical 11: Post-Quantum Cryptography

Small Python demonstrations of post-quantum key establishment and digital
signatures using [pyca/cryptography](https://cryptography.io/). The examples
cover ML-KEM, a hybrid of X25519 and ML-KEM, and ML-DSA.

## Requirements

- Python
- A recent `cryptography` release that provides the ML-KEM and ML-DSA APIs

Install or upgrade the dependency with:

```bash
python -m pip install --upgrade cryptography
```

## Run the examples

Run each script from the project directory:

```bash
python ml_kem.py
python hybrid_kem.py
python ml_dsa_sign_verify.py
```

### `ml_kem.py`

Simulates Bob generating an ML-KEM-768 key pair, Alice encapsulating a shared
secret using Bob's public key, and Bob decapsulating the ciphertext. It prints
the public key and ciphertext lengths and confirms that Alice and Bob derive
the same 32-byte secret. The printed secret is for demonstration only; real
applications must not expose it.

### `hybrid_kem.py`

Combines X25519 and ML-KEM-768, then uses HKDF-SHA-256 to derive a 32-byte key
from both shared secrets. It prints the lengths of the combined public key and
ciphertext, and both parties' derived keys so they can be compared.

The encoded public key is the 32-byte X25519 public key followed by the
1,184-byte ML-KEM-768 public key (1,216 bytes total). The ciphertext is the
32-byte ephemeral X25519 public key followed by the 1,088-byte ML-KEM-768
ciphertext (1,120 bytes total).

### `ml_dsa_sign_verify.py`

Generates keys and signs a sample message with ML-DSA-44, ML-DSA-65, ML-DSA-87,
and Ed25519. It reports each public-key and signature size, verifies the
ML-DSA-65 signature against the original message, and demonstrates that
verification fails if the message is changed.

## Reference sizes

| Algorithm | Public key | Ciphertext / signature |
| --- | ---: | ---: |
| ML-KEM-768 | 1,184 bytes | 1,088-byte ciphertext |
| ML-KEM-1024 | 1,568 bytes | 1,568-byte ciphertext |
| ML-DSA-44 | 1,312 bytes | 2,420-byte signature |
| ML-DSA-65 | 1,952 bytes | 3,309-byte signature |
| ML-DSA-87 | 2,592 bytes | 4,627-byte signature |
| Ed25519 | 32 bytes | 64-byte signature |

These are educational examples, not production protocol implementations.
In particular, the scripts print key material to the terminal and do not
provide a complete authenticated network protocol.
