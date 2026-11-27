print("=" * 60)
print("                 DOCUMENT ANALYSIS REPORT")
print("=" * 60)

# 1. Take input from the user
sentence = input("Enter a sentence: ")

# 2. Analyze the sentence
words = sentence.split()
word_count = len(words)

vowels = set("aeiouAEIOU")
vowel_count = 0
consonant_count = 0
digit_count = 0
space_count = 0
special_count = 0

for ch in sentence:
    if ch.isalpha():
        if ch in vowels:
            vowel_count += 1
        else:
            consonant_count += 1
    elif ch.isdigit():
        digit_count += 1
    elif ch.isspace():
        space_count += 1
    else:
        special_count += 1

total_chars = len(sentence)
total_letters = vowel_count + consonant_count
vowel_percentage = (vowel_count / total_letters * 100) if total_letters > 0 else 0.0

# 3. Display formatted report
print("\n" + "=" * 60)
print("                 DOCUMENT ANALYSIS REPORT")
print("=" * 60)
print(f"Sentence: {sentence}")
print(f"Total characters: {total_chars}")

print("\n--- Character Breakdown ---")
print(f"{'Words:':<22}{word_count}")
print(f"{'Vowels:':<22}{vowel_count}")
print(f"{'Consonants:':<22}{consonant_count}")
print(f"{'Digits:':<22}{digit_count}")
print(f"{'Spaces:':<22}{space_count}")
print(f"{'Special characters:':<22}{special_count}")

print("\n--- Summary ---")
print(f"Total letters: {total_letters}")
print(f"Vowel percentage: {vowel_percentage:.1f}%")

print("\n" + "=" * 60)
print("                      Analysis Complete!")
print("=" * 60)
