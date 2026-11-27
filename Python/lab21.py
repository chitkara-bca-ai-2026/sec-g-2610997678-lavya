import os

TARGET_FILE = "document.txt"


def initialize_document(filename):
    if not os.path.exists(filename):
        sample_text = (
            "Artificial intelligence is transforming modern industries.\n"
            "Python provides powerful libraries for text processing and data analysis.\n"
            "Publishing houses use digital tooling to draft and review manuscripts rapidly.\n"
            "Modular programming ensures code is clean, reusable, and easy to maintain.\n"
        )
        with open(filename, "w", encoding="utf-8") as file:
            file.write(sample_text)


# --- Document Analysis & Display Functions ---

def get_document_statistics(filename):
    if not os.path.exists(filename):
        return (0, 0, 0)

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    line_count = len(content.splitlines())
    word_count = len(content.split())
    char_count = len(content)
    return (line_count, word_count, char_count)


def display_document(filename):
    print(f"\n--- Document Content ({filename}) ---")
    if not os.path.exists(filename):
        print(f"[INFO] File '{filename}' does not exist.")
        return

    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    if not lines:
        print("[INFO] Document is empty.")
        return

    for line_no, line in enumerate(lines, start=1):
        print(f"{line_no:>3}: {line.rstrip(chr(10) + chr(13))}")


# --- Main Document Statistics Tool Loop ---

initialize_document(TARGET_FILE)

print("=" * 60)
print("              DOCUMENT STATISTICS TOOL")
print("=" * 60)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice_raw = input("Enter choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        line_count, word_count, char_count = get_document_statistics(TARGET_FILE)
        print("\n" + "=" * 50)
        print("               DOCUMENT REPORT")
        print("=" * 50)
        print(f"{'Target File':<20}: {TARGET_FILE}")
        print(f"{'Total Lines':<20}: {line_count}")
        print(f"{'Total Words':<20}: {word_count}")
        print(f"{'Total Characters':<20}: {char_count}")
        print("=" * 50)

    elif choice == 2:
        display_document(TARGET_FILE)

    elif choice == 3:
        print("\nThank you for using the Document Statistics Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")