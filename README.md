# Practical 11: Post-Quantum Cryptography

Small Python demonstrations of post-quantum key establishment and digital
signatures using [pyca/cryptography](https://cryptography.io/). The examples
cover ML-KEM, a hybrid of X25519 and ML-KEM, and ML-DSA.

## Files

| File | What it does |
| --- | --- |
| `ml_kem.py` | Alice and Bob in one program (ML-KEM-768) |
| `bob_ml_kem.py` | Bob's half of ML-KEM, run in its own terminal |
| `alice_ml_kem.py` | Alice's half of ML-KEM, run in a second terminal |
| `hybrid_kem.py` | Hybrid of X25519 and ML-KEM-768, combined with HKDF |
| `ml_dsa_sign_verify.py` | ML-DSA and Ed25519 signing and verification |

## Requirements

- Python 3
- A recent `cryptography` release that provides the ML-KEM and ML-DSA APIs
  (`cryptography.hazmat.primitives.asymmetric.mlkem` and `mldsa`)

Install or upgrade the dependency with:

```bash
python -m pip install --upgrade cryptography
```

## 1. ML-KEM in one program

```bash
python ml_kem.py
```

Simulates Bob generating an ML-KEM-768 key pair, Alice encapsulating a shared
secret using Bob's public key, and Bob decapsulating the ciphertext. It prints
the public key and ciphertext lengths and confirms that Alice and Bob derive
the same 32-byte secret. The printed secret is for demonstration only; real
applications must not expose it.

## 2. ML-KEM as two separate programs (Alice and Bob)

`bob_ml_kem.py` and `alice_ml_kem.py` split the same exchange into two
programs. The only things passed between them are the public key and the
ciphertext, copied and pasted as hexadecimal text, as they would travel over a
network. Bob's private key never leaves his program.

Open **two terminals** in the project directory.

1. **Terminal 1 (Bob):** run `python bob_ml_kem.py`. Bob prints his public key
   as hex, then waits at a prompt. Leave this window open: if Bob's program
   exited, his private key would be lost and he could not decapsulate.
2. **Terminal 2 (Alice):** run `python alice_ml_kem.py`. Paste Bob's public key
   hex at the prompt. Alice prints a ciphertext as hex and her shared key.
3. **Terminal 1 (Bob):** paste Alice's ciphertext hex at the prompt. Bob
   decapsulates it and prints his shared key.
4. Compare the two "Shared Key" lines. They should be identical.

Each run generates new keys, so always use the public key and ciphertext from
the same run. `bytes.fromhex()` turns the pasted hex back into bytes.

To try ML-KEM-1024, change `MLKEM768PrivateKey` and `MLKEM768PublicKey` to
`MLKEM1024PrivateKey` and `MLKEM1024PublicKey` in both programs. To see what
happens to a corrupted ciphertext, change one hex character before pasting it
into Bob's prompt and compare the two shared keys.

## 3. Hybrid key establishment

```bash
python hybrid_kem.py
```

Combines X25519 and ML-KEM-768, then uses HKDF-SHA-256 to derive a 32-byte key
from both shared secrets, with the ML-KEM secret first. An attacker would have
to break both algorithms. It prints the lengths of the combined public key and
ciphertext, and both parties' derived keys so they can be compared.

In this script the encoded public key is the 32-byte X25519 public key followed
by the 1,184-byte ML-KEM-768 public key (1,216 bytes total). The ciphertext is
the 32-byte ephemeral X25519 public key followed by the 1,088-byte ML-KEM-768
ciphertext (1,120 bytes total).

## 4. ML-DSA signatures

```bash
python ml_dsa_sign_verify.py
```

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

The shared secret produced by ML-KEM is 32 bytes. Hex output is twice as long
as the byte counts above, because each byte is written as two hex characters.
Check these figures against your own program output.

## Notes

These are educational examples, not production protocol implementations. The
scripts print key material to the terminal and do not provide a complete
authenticated network protocol.
