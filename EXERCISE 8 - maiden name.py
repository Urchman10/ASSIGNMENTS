import collections

# Input Data
my_full_name = "Ndubuisi Bright"
mother_full_name = "Ola Nmeregini"
street_grown_up = "Okeosisi HAbor Street"

# Combine into one string
combined_string = my_full_name + mother_full_name + street_grown_up

# 1. Total characters (ignoring spaces)
clean_string = combined_string.replace(" ", "")
total_chars = len(clean_string)

# 2. Unique letters as a set (lowercased to treat 'A' and 'a' identically)
unique_letters = set(clean_string.lower())

# 3. Vowel percentage
vowels = set("aeiou")
vowel_count = sum(1 for char in clean_string.lower() if char in vowels)
vowel_percentage = (vowel_count / total_chars) * 100

# 4. Most repeated letter
# We use collections.Counter to count letter frequencies
frequencies = collections.Counter(clean_string.lower())
most_repeated_letter, highest_count = frequencies.most_common(1)[0]

# 5. Check if it contains all 5 vowels
contains_all_vowels = vowels.issubset(unique_letters)

# --- Print Results ---
print(f"Combined Data String: '{combined_string}'\n")
print(f"Total Characters (no spaces): {total_chars}")
print(f"Unique Letters Set: {unique_letters}")
print(f"Vowel Percentage: {vowel_percentage:.2f}%")
print(f"Most Repeated Letter: '{most_repeated_letter}' (Repeated {highest_count} times)")
print(f"Contains all 5 vowels? {contains_all_vowels}")