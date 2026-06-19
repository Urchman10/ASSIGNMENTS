def caesar_cipher_encrypt(full_name, shift_amount):
    encrypted_result = []

    for char in full_name:
        if char.isalpha():
            # Determine ASCII base depending on case
            start = ord('A') if char.isupper() else ord('a')
            # Shift, wrap using modulo 26, and convert back to character
            shifted_char = chr(start + (ord(char) - start + shift_amount) % 26)
            encrypted_result.append(shifted_char)
        else:
            # Leave spaces and punctuation untouched
            encrypted_result.append(char)
            
    return "".join(encrypted_result)


def caesar_cipher_decrypt(encrypted_text, shift_amount):
    # Decryption is just shifting backwards by the same amount
    return caesar_cipher_encrypt(encrypted_text, -shift_amount)


# --- Execution ---
my_name = "Bright Ndubuisi"
first_name = my_name.split()[0]
shift = len(first_name)  # Shift amount is 6

print(f"Original Name: {my_name}")
print(f"Shift Amount (Length of '{first_name}'): {shift}\n")

# Encrypt
encrypted_name = caesar_cipher_encrypt(my_name, shift)
print(f"Encrypted: {encrypted_name}")

# Decrypt
decrypted_name = caesar_cipher_decrypt(encrypted_name, shift)
print(f"Decrypted: {decrypted_name}")