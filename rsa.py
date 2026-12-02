
e = 17


def public_key():
    p = 1697
    q = 4519

    return p * q


def private_key(e):
    p = 1697
    q = 4519

    tot = (p - 1) * (q - 1)

    d = 1
    while True:
        if (d * e) % tot == 1:
            return d
        d += 1


def encrypt(message, pub, e):
    return (message ** e) % pub


def decrypt(ciphertext, priv, pub):
    return (ciphertext ** priv) % pub


pub = public_key()
print(f"Public key: {pub}")

priv = private_key(e)
print(f"Private key: {priv}")
print()

message = 4600
print(f"Original message: {message}")

encrypted = encrypt(message, pub, e)
print(f"Cipher text: {encrypted}")

decrypted = decrypt(encrypted, priv, pub)
print(f"Decrypted: {decrypted}")
