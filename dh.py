

def get_alice_pub(g, n):
    private = 213

    return (g ** private) % n


def get_bob_pub(g, n):
    private = 197

    return (g ** private) % n


def alice_key_agreement(bob_pub, n):
    private = 213

    return (bob_pub ** private) % n


def bob_key_agreement(alice_pub, n):
    private = 197

    return (alice_pub ** private) % n


g = 2999
n = 6151


alice_pub = get_alice_pub(g, n)
bob_pub = get_bob_pub(g, n)

print(f"Alice's public key: {alice_pub}")
print(f"Bob's public key: {bob_pub}\n")

alice_shared_secret = alice_key_agreement(bob_pub, n)
bob_shared_secret = bob_key_agreement(alice_pub, n)

print(f"Alice's secret: {alice_shared_secret}")
print(f"Bob's secret: {bob_shared_secret}")

