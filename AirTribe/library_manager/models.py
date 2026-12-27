"""Models for the Console-Based Library Management System.

Demonstrates core Object-Oriented Programming (OOP) concepts:
- Abstraction (ABC and @abstractmethod)
- Inheritance (Book, Magazine, DVD inheriting from LibraryItem)
- Encapsulation (private attributes with double underscores)
- Polymorphism (uniform late_fee() and describe() across item types)
- Class attributes (total_items shared across all LibraryItem instances)
"""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class representing a general item in the library."""

    # Class attribute shared across all LibraryItem subclasses
    total_items = 0

    def __init__(self, title, item_id):
        """Initialize a library item with title, ID, and default availability."""
        self.title = title
        self.item_id = item_id
        # Private attribute to enforce encapsulation
        self.__available = True
        LibraryItem.total_items += 1

    def is_available(self):
        """Return True if the item is currently available to borrow."""
        return self.__available

    def mark_borrowed(self):
        """Mark the item as borrowed (unavailable)."""
        self.__available = False

    def mark_returned(self):
        """Mark the item as returned (available)."""
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late):
        """Calculate and return the late fee for the given number of days."""
        pass


class Book(LibraryItem):
    """Represents a book in the library with a Rs 2 daily late fee."""

    def __init__(self, title, item_id, author):
        """Initialize a Book with title, item_id, and author."""
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late):
        """Return the late fee for a book (Rs 2 per day)."""
        return days_late * 2

    def describe(self):
        """Return a readable description of the book."""
        return f"Book: '{self.title}' by {self.author} (ID: {self.item_id})"


class Magazine(LibraryItem):
    """Represents a magazine in the library with a Rs 1 daily late fee."""

    def __init__(self, title, item_id, issue_number):
        """Initialize a Magazine with title, item_id, and issue_number."""
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def late_fee(self, days_late):
        """Return the late fee for a magazine (Rs 1 per day)."""
        return days_late * 1

    def describe(self):
        """Return a readable description of the magazine."""
        return (
            f"Magazine: '{self.title}' - Issue #{self.issue_number} "
            f"(ID: {self.item_id})"
        )


class DVD(LibraryItem):
    """Represents a DVD in the library with a Rs 5 daily late fee."""

    def __init__(self, title, item_id, duration_minutes):
        """Initialize a DVD with title, item_id, and duration in minutes."""
        super().__init__(title, item_id)
        self.duration_minutes = duration_minutes

    def late_fee(self, days_late):
        """Return the late fee for a DVD (Rs 5 per day)."""
        return days_late * 5

    def describe(self):
        """Return a readable description of the DVD."""
        return (
            f"DVD: '{self.title}' ({self.duration_minutes} mins) "
            f"(ID: {self.item_id})"
        )


class Member:
    """Represents a library member who can borrow and return items."""

    def __init__(self, name, member_id, max_items=3):
        """Initialize a Member with name, ID, and borrowing limit."""
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        # Private list to prevent external modification of borrowed items
        self.__borrowed = []

    def borrow(self, item):
        """Borrow an available library item if within the member's limit."""
        if not item.is_available():
            raise ValueError(
                f"Cannot borrow '{item.title}': item is already borrowed."
            )

        if len(self.__borrowed) >= self.max_items:
            raise ValueError(
                f"Cannot borrow '{item.title}': {self.name} has reached "
                f"the borrowing limit of {self.max_items} item(s)."
            )

        item.mark_borrowed()
        self.__borrowed.append(item)

    def return_item(self, item, days_late=0):
        """Return a borrowed item and return the calculated late fee."""
        if item not in self.__borrowed:
            raise ValueError(
                f"Cannot return '{item.title}': {self.name} did not borrow this item."
            )

        item.mark_returned()
        self.__borrowed.remove(item)
        return item.late_fee(days_late)

    def borrowed_titles(self):
        """Return a list of titles currently borrowed by the member."""
        return [item.title for item in self.__borrowed]
