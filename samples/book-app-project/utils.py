def print_menu():
    print("\n📚 Book Collection App")
    print("1. Add a book")
    print("2. List books")
    print("3. Mark book as read")
    print("4. Remove a book")
    print("5. Exit")


def get_user_choice() -> str:
    while True:
        choice = input("Choose an option (1-5): ").strip()

        if not choice:
            print("No input detected. Please enter a number between 1 and 5.")
            continue

        if not choice.isdigit():
            print("Invalid input. Please enter a number between 1 and 5.")
            continue

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Option out of range. Please enter a number between 1 and 5.")
            continue

        return choice


def get_book_details():
    """Collect and validate book details from user input.

    This function interactively prompts the user for a book title, author,
    and publication year.

    1. The title prompt repeats until a non-empty value is entered.
    2. The author is read once and trimmed.
    3. The year is parsed as an integer. If parsing fails, the function
       prints a message and defaults the year to 0.

    Args:
        None: This function does not accept any arguments and reads input
        directly from standard input.

    Returns:
        tuple[str, str, int]: A tuple containing:
            - title (str): Non-empty, trimmed book title.
            - author (str): Trimmed author name (may be empty if user enters
              nothing).
            - year (int): Parsed publication year, or 0 when invalid input is
              provided.
    """
    while True:
        title = input("Enter book title: ").strip()
        if title:
            break
        print("Title cannot be empty. Please enter a book title.")

    author = input("Enter author: ").strip()

    year_input = input("Enter publication year: ").strip()
    try:
        year = int(year_input)
    except ValueError:
        print("Invalid year. Defaulting to 0.")
        year = 0

    return title, author, year


def print_books(books):
    if not books:
        print("No books in your collection.")
        return

    print("\nYour Books:")
    for index, book in enumerate(books, start=1):
        status = "✅ Read" if book.read else "📖 Unread"
        print(f"{index}. {book.title} by {book.author} ({book.year}) - {status}")
