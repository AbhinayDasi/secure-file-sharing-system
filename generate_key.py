from Crypto.Random import get_random_bytes

key = get_random_bytes(16)  # AES-128 bit key
with open("secret.key", "wb") as key_file:
    key_file.write(key)

print("AES key generated successfully.")
