
# Define the original value and the XOR key
original = 12
key = 5

# Apply XOR to obtain the protected value
encrypted = original ^ key

# Apply XOR again with the same key to recover the original value
decrypted = encrypted ^ key

# Display the original value, key and results
print("Original:", original)
print("Key:", key)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

# Verify that the recovered value matches the original value
print("Verification:", original == decrypted)
