# Function to encrypt the name
def encrypt_name(full_name, key):
    result = ""
    
    # Loop through each character in the string
    for char in full_name:
        # Check if character is a letter
        if char.isalpha():
            # Check if character is uppercase
            if char.isupper():
                # Shift character and wrap around alphabet using ASCII values
                shifted_char = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
                result += shifted_char
            # If character is lowercase
            else:
                # Shift character and wrap around alphabet using ASCII values
                shifted_char = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
                result += shifted_char
        else:
            # Leave spaces and punctuation exactly as they are
            result += char
            
    # If the key is an even number, reverse the entire string
    if key % 2 == 0:
        result = result[::-1] # Uses slicing to reverse string
        
    return result

# Function to decrypt the text back to original
def decrypt_name(encrypted_text, key):
    # If the key is even, the string was reversed; reverse it back first
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]
        
    # Decryption is shifting backwards, which means using a negative key
    return encrypt_name(encrypted_text, -key)


# --- Test the Functions ---
my_name = "Alex Mercer"
# Split the name by space and pick the first element (First Name)
first_name = my_name.split()[0] 
# Key is the length of the first name
my_key = len(first_name) 

print("--- EXERCISE 1 CYCLE ---")
print("Original Name:", my_name)
print("Key Value:", my_key)

# 1. Run Encryption
encrypted = encrypt_name(my_name, my_key)
print("Encrypted Name:", encrypted)

# 2. Run Decryption
decrypted = decrypt_name(encrypted, my_key)
print("Decrypted Name:", decrypted)