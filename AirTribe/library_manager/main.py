"""Console demonstration for the Library Management System.

Demonstrates borrowing, returning, exception handling, polymorphism,
encapsulation, availability tracking, and class attributes.
"""

from models import LibraryItem, Book, Magazine, DVD, Member


def print_heading(title):
    """Print a formatted section heading for readable console output."""
    print(f"\n=== {title} ===")


def main():
    """Run all Library Management System demonstration scenarios."""
    # 1. Create one Book, one Magazine, and one DVD
    print_heading("1. Creating Library Items")
    book = Book("Python Crash Course", "B101", "Eric Matthes")
    magazine = Magazine("National Geographic", "M202", 45)
    dvd = DVD("Inception", "D303", 148)
    print(book.describe())
    print(magazine.describe())
    print(dvd.describe())

    # 2. Create two members: Alice (default limit 3) and Bob (limit 1)
    print_heading("2. Creating Library Members")
    alice = Member("Alice", "MEM001")
    bob = Member("Bob", "MEM002", max_items=1)
    print(f"Member: {alice.name} (ID: {alice.member_id}, Max items: {alice.max_items})")
    print(f"Member: {bob.name} (ID: {bob.member_id}, Max items: {bob.max_items})")

    # 3. Alice successfully borrows a book
    print_heading("3. Successful Borrowing")
    alice.borrow(book)
    print(f"{alice.name} successfully borrowed '{book.title}'.")
    print(f"{alice.name}'s borrowed items: {alice.borrowed_titles()}")

    # 4. Bob attempts to borrow the same book (already borrowed)
    print_heading("4. Already-Borrowed Error Handling")
    try:
        bob.borrow(book)
    except ValueError as e:
        print(f"Error caught: {e}")

    # 5. Demonstrate borrowing limit error for Bob (limit is 1)
    print_heading("5. Borrowing Limit Error Handling")
    bob.borrow(magazine)
    print(f"{bob.name} successfully borrowed '{magazine.title}'.")
    try:
        bob.borrow(dvd)
    except ValueError as e:
        print(f"Error caught: {e}")

    # 6. Demonstrate returning an item that was never borrowed by that member
    print_heading("6. Invalid Return Error Handling")
    try:
        bob.return_item(dvd)
    except ValueError as e:
        print(f"Error caught: {e}")

    # 7 & 8 & 9. Demonstrate polymorphism using a mixed list
    print_heading("7. Polymorphism: Describe & Late Fee for 3 Days")
    items = [book, magazine, dvd]
    for item in items:
        fee = item.late_fee(3)
        print(f"{item.describe()} -> Late fee for 3 days: Rs {fee}")

    # 10. Successfully return an item and display the calculated late fee
    print_heading("8. Successful Return with Late Fee")
    fee = alice.return_item(book, days_late=3)
    print(f"{alice.name} returned '{book.title}' (3 days late). Late fee: Rs {fee}")

    # 11. Demonstrate encapsulation by attempting to access __available directly
    print_heading("9. Encapsulation Check (Private Attribute Access)")
    try:
        print(book.__available)
    except AttributeError as e:
        print(f"AttributeError caught: {e}")

    # 12. Display availability using is_available()
    print_heading("10. Availability Check Using is_available()")
    for item in items:
        status = "Available" if item.is_available() else "Borrowed"
        print(f"'{item.title}' -> {status}")

    # 13. Display each member's borrowed_titles()
    print_heading("11. Borrowed Items by Member")
    print(f"{alice.name}'s borrowed titles: {alice.borrowed_titles()}")
    print(f"{bob.name}'s borrowed titles: {bob.borrowed_titles()}")

    # 14. Display LibraryItem.total_items
    print_heading("12. Total Library Items")
    print(f"Total items in library (LibraryItem.total_items): {LibraryItem.total_items}")


if __name__ == "__main__":
    main()
