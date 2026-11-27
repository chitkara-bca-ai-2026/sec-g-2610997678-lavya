import os

DOCUMENT_FILE = "document.txt"


def initialize_document(filename):
    if not os.path.exists(filename):
        sample_lines = [
            "1. Annual Technology and AI Progress Report.",
            "2. The adoption of artificial intelligence accelerated across business units.",
            "3. AI algorithm accuracy improved noticeably in healthcare operations.",
            "4. Data engineering pipelines were upgraded to support real-time data streaming.",
            "5. The company plans further investments in AI research and machine learning.",
        ]
        with open(filename, "w", encoding="utf-8") as file:
            for line in sample_lines:
                file.write(line + "\n")


# --- Document Search & View Functions ---

def search_keyword(filename, keyword):
    if not os.path.exists(filename):
        print(f"[ERROR] File '{filename}' does not exist.")
        return 0

    query = keyword.strip().lower()
    if not query:
        print("[ERROR] Search keyword cannot be empty.")
        return 0

    total_occurrences = 0
    matching_lines = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_no, raw_line in enumerate(file, start=1):
            clean_line = raw_line.rstrip("\r\n")
            count_in_line = clean_line.lower().count(query)
            if count_in_line > 0:
                total_occurrences += count_in_line
                matching_lines.append((line_no, clean_line))

    print(f"\n--- Search Results for '{keyword}' ---")
    if not matching_lines:
        print(f"No matches found for '{keyword}'.")
    else:
        for line_no, text in matching_lines:
            print(f"Line {line_no}: {text}")

    print(f"[SUCCESS] Total occurrences of '{keyword}': {total_occurrences}")
    return total_occurrences


def view_document(filename):
    print("\n--- Full Document Content ---")
    if not os.path.exists(filename):
        print(f"[INFO] File '{filename}' does not exist.")
        return

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if not content.strip():
        print("[INFO] Document is empty.")
        return

    print(content.rstrip("\r\n"))


# --- Main Document Search Utility Loop ---

initialize_document(DOCUMENT_FILE)

print("=" * 60)
print("                  DOCUMENT SEARCH UTILITY")
print("=" * 60)

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice_raw = input("Enter choice (1-3): ").strip()
    if not choice_raw.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 3.")
        continue

    choice = int(choice_raw)

    if choice == 1:
        keyword = input("Enter keyword to search: ").strip()
        search_keyword(DOCUMENT_FILE, keyword)

    elif choice == 2:
        view_document(DOCUMENT_FILE)

    elif choice == 3:
        print("\nThank you for using Document Search Utility. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select an option from 1 to 3.")