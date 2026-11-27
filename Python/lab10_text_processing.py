print("=" * 60)
print("                 TEXT PROCESSING TOOL")
print("=" * 60)

# 1. Accept a sentence from the user
sentence = input("Enter a sentence: ")

print("\n--- Processing Results ---")

# 2. Display character at a specific position using indexing
pos = int(input("Enter position for indexing: "))
if 0 <= pos < len(sentence):
    print(f"Character at position {pos} : '{sentence[pos]}'")
else:
    print(f"Error: Position {pos} is out of range for length {len(sentence)}.")

# 3. Extract a portion of the sentence using string slicing
start_idx = int(input("Enter start index for slicing : "))
end_idx = int(input("Enter end index for slicing   : "))
sliced_str = sentence[start_idx:end_idx]
print(f"Sliced string [{start_idx}:{end_idx}]        : '{sliced_str}'")

# 4 & 5. Convert to uppercase and lowercase
upper_str = sentence.upper()
lower_str = sentence.lower()
print(f"{'Uppercase':<28}: {upper_str}")
print(f"{'Lowercase':<28}: {lower_str}")

# 6. Replace a specified word with another word
old_word = input("Enter word to replace         : ")
new_word = input("Enter replacement word        : ")
replaced_str = sentence.replace(old_word, new_word)
print(f"{'After replace':<28}: {replaced_str}")

# 7. Find and display the length of the sentence
length_val = len(sentence)
print(f"{'Length of sentence':<28}: {length_val}")

# 8. Display completion banner
print("\n" + "=" * 60)
print("                      Analysis Complete!")
print("=" * 60)
