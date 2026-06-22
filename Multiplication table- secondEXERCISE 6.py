def print_pattern_table(n):
    print(f"\n=== Multiplication Table (1 to {n}) ===")
    
    # Nested loops: Outer loop controls rows
    for i in range(1, n + 1):
        row_string = ""
        # Inner loop controls columns
        for j in range(1, n + 1):
            product = i * j
            
            # Check if the calculated product is a multiple of 3, 5, or 7
            if product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                row_string += str(product) + "*\t" # Append asterisk and tab alignment character
            else:
                row_string += str(product) + "\t" # Append number and tab alignment character
        
        # Print the finished row before starting the next cycle row
        print(row_string)
        
    print(f"\n=== Visual Right-Angled Triangle Pattern (Size {n}) ===")
    # Loop to print the visual shape row-by-row
    for i in range(1, n + 1):
        print("*" * i)


# --- Run Main Program Code Execution ---
print("\n--- EXERCISE 6 OUTPUT GENERATION ---")
print("\n--- TESTING GENERATOR FOR N = 10 ---")
print_pattern_table(10)

print("\n--- TESTING GENERATOR FOR N = 15 ---")
print_pattern_table(15)