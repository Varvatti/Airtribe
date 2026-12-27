# Library Management System (Python OOP)

## Project Overview

A console-based Library Management System built in Python 3.12+ using Object-Oriented Programming (OOP) principles. The system models a campus library that lends Books, Magazines, and DVDs to members while tracking item availability, enforcing borrowing limits, calculating type-specific late fees, and handling invalid operations with exceptions.

## Objectives

- Design a clean, modular console application without external dependencies or databases.
- Demonstrate core OOP concepts: abstraction, inheritance, encapsulation, polymorphism, class attributes, constructors, and exception handling.
- Enforce business rules for borrowing, returning, and late fee calculation.

## Features

- **Abstract Base Class (`LibraryItem`)**: Defines common attributes (`title`, `item_id`, private `__available`, and class attribute `total_items`) and enforces `late_fee(days_late)` on all subclasses.
- **Specialized Item Types (`Book`, `Magazine`, `DVD`)**: Inherit from `LibraryItem` using `super().__init__()`, provide custom `describe()` outputs, and calculate daily late fees (Book: Rs 2/day, Magazine: Rs 1/day, DVD: Rs 5/day).
- **Member Management (`Member`)**: Tracks borrowed items privately, enforces `max_items` borrowing limits, validates availability and ownership on borrow/return, and exposes only item titles via `borrowed_titles()`.
- **Exception Handling**: Raises and catches `ValueError` for invalid borrow/return actions and demonstrates `AttributeError` when accessing private attributes directly.

## Technologies Used

- Python 3.12+
- Built-in `abc` module (`ABC`, `abstractmethod`)
- Standard library only (no external packages)

## Project Structure

```text
library_manager/
│
├── main.py       # Console demonstration of all scenarios
├── models.py     # OOP classes: LibraryItem, Book, Magazine, DVD, Member
├── README.md     # Project documentation and reflection answers
└── output.txt    # Actual console output from running main.py
```

## How to Execute the Program

1. Open a terminal and navigate to the `library_manager` directory:
   ```bash
   cd library_manager
   ```
2. Run the program using Python 3.12+:
   ```bash
   python main.py
   ```

## OOP Concepts Demonstrated

- **Abstraction**: `LibraryItem` inherits from `ABC` and declares `late_fee(days_late)` as an `@abstractmethod`, preventing direct instantiation of incomplete base items.
- **Inheritance**: `Book`, `Magazine`, and `DVD` inherit shared attributes and methods from `LibraryItem` and initialize parent state via `super().__init__()`.
- **Encapsulation**: `LibraryItem.__available` and `Member.__borrowed` use double-underscore name mangling and are accessed only through controlled methods (`is_available()`, `mark_borrowed()`, `mark_returned()`, `borrowed_titles()`).
- **Polymorphism**: Iterating over a mixed list of `Book`, `Magazine`, and `DVD` objects and calling `describe()` and `late_fee(3)` invokes each subclass's own implementation without type checks.
- **Class Attributes**: `LibraryItem.total_items` is shared across all instances and increments whenever any library item is created.
- **Exception Handling**: `ValueError` is raised for already-borrowed items, exceeded borrowing limits, and returning unborrowed items.

## Reflection Questions

### Question 1: Why is `LibraryItem` abstract, and what happens if `DVD` forgets to implement `late_fee()`?

`LibraryItem` is abstract because it represents a general concept rather than a specific borrowable item, and different item types have different late fee rules. By marking `late_fee()` with `@abstractmethod`, Python ensures every subclass defines its own fee calculation. If `DVD` forgets to implement `late_fee()`, attempting to instantiate `DVD(...)` will raise a `TypeError` stating that `DVD` cannot be instantiated without implementing the abstract method `late_fee`.

### Question 2: What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError` because Python applies name mangling to double-underscore attributes (renaming it internally to `_LibraryItem__available`). We use `is_available()` instead to provide a safe, controlled public interface to check availability without letting external code accidentally overwrite or corrupt the internal state.

### Question 3: What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a **class attribute** shared across the `LibraryItem` class and all its subclasses, so there is only one counter tracking the total number of items created. In contrast, `self.title` is an **instance attribute** stored separately on each individual object, meaning every book, magazine, or DVD has its own distinct title.
