import random

# Alice's original bits
alice_bits = [random.randint(0, 1) for i in range(8)]

# Eve intercepts and measures
eve_bits = [random.randint(0, 1) for i in range(8)]

# Bob receives Eve's bits
bob_bits = eve_bits.copy()

print("Alice Bits :", alice_bits)
print("Eve Bits   :", eve_bits)
print("Bob Bits   :", bob_bits)