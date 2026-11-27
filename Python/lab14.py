print("=" * 60)
print("              LIBRARY BOOK COLLECTION MANAGER")
print("=" * 60)

# 1. Data Initialization
books = [
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2020", "AI"),
    ("Python for Data Analysis", "Wes McKinney", "2022", "Data Science"),
    ("Clean Code", "Robert C. Martin", "2008", "Programming"),
    ("Designing Data-Intensive Applications", "Martin Kleppmann", "2017", "Software Engineering"),
]

library_categories = {book[3] for book in books}
student_wishlist = {"AI", "Cloud Computing", "Robotics", "Cybersecurity"}

# 2. Control Flow (while True menu loop)
while True:
    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice_input = input("Enter your choice (1-6): ").strip()
    if not choice_input.isdigit():
        print("[ERROR] Invalid choice. Please enter a number from 1 to 6.")
        continue

    choice = int(choice_input)

    # Choice 1: View Books
    if choice == 1:
        print("\n--- Cataloged Books ---")
        if not books:
            print("No books in the catalog.")
        else:
            for idx, book in enumerate(books, start=1):
                title, author, year, category = book
                print(f"{idx}. {title} | Author: {author} | Year: {year} | Category: {category}")
        print(f"Total Books: {len(books)}")

    # Choice 2: Add Book
    elif choice == 2:
        print("\n--- Add New Book Record ---")
        title = input("Enter book title   : ").strip()
        author = input("Enter author name  : ").strip()
        year = input("Enter year (string): ").strip()
        category = input("Enter category     : ").strip()

        if title and author and year and category:
            new_book = (title, author, year, category)
            books.append(new_book)
            library_categories.add(category)
            print(f'[SUCCESS] "{title}" added to catalog and "{category}" recorded in library categories.')
        else:
            print("[ERROR] All fields (title, author, year, and category) are required.")

    # Choice 3: View Categories
    elif choice == 3:
        print("\n--- Unique Categories Available in Library (Set) ---")
        sorted_categories = sorted(library_categories)
        for cat in sorted_categories:
            print(f"- {cat}")
        print(f"Total Unique Genres: {len(sorted_categories)}")

    # Choice 4: Add to Wishlist
    elif choice == 4:
        print("\n--- Add to Student Wishlist ---")
        requested_category = input("Enter requested category: ").strip()
        if requested_category:
            student_wishlist.add(requested_category)
            print(f'[SUCCESS] "{requested_category}" added to student wishlist.')
        else:
            print("[ERROR] Category cannot be empty.")

    # Choice 5: Gap Analysis
    elif choice == 5:
        already_in_stock = sorted(library_categories & student_wishlist)
        purchase_order_needed = sorted(student_wishlist - library_categories)
        full_genre_coverage = sorted(library_categories | student_wishlist)

        print("\n" + "=" * 60)
        print("                  CATEGORY GAP ANALYSIS")
        print("=" * 60)
        print(f"Library Holdings (Set): {sorted(library_categories)}")
        print(f"Student Wishlist (Set): {sorted(student_wishlist)}")
        print()
        print(f"1. Already in Stock (Intersection &): {already_in_stock}")
        print(f"2. Purchase Order Needed (Difference -): {purchase_order_needed}")
        print(f"3. Full Combined Genre Coverage (Union |): {full_genre_coverage}")
        print("=" * 60)

    # Choice 6: Exit
    elif choice == 6:
        print("\nThank you for using the Library Manager. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice. Please select a number between 1 and 6.")