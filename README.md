# Library Management System - Team 3

## Project Overview

The Library Management System is a Python-based group project developed as part of the Week 4 Python module.

The project demonstrates Object-Oriented Programming (OOP), software testing, JSON-based data persistence, version control, documentation, and team collaboration.

## Features

### Implemented and Verified Features

- Book and user registration.
- Duplicate book and user prevention.
- Username and password authentication.
- Book and user search.
- Book borrowing and returning.
- Double borrowing prevention.
- Unauthorized return prevention.
- Borrowed book tracking.
- Book, Novel, and Magazine models.
- Model serialization and deserialization.
- JSON data saving and loading.
- Restoration of borrowing relationships.
- Legacy JSON compatibility for tested scenarios.
- Automatic initial inventory generation with 12 books.
- Missing JSON file and directory handling.
- Command-line interface and Storage integration.
- Automatic saving after registration, borrowing, returning, and on exit.
- Borrowed book display through the CLI.
- Save and exit functionality.
- Automated unit, integration, regression, and end-to-end testing.

## Project Structure

```text
Team3_LibMngSyst_Week4/
|-- models/
|   |-- book.py
|   `-- user.py
|-- data/
|   `-- library.json
|-- tests/
|   |-- test_library.py
|   |-- test_storage.py
|   |-- test_user.py
|   |-- test_legacy.py
|   |-- test_seed_books.py
|   `-- test_startup.py
|-- library.py
|-- storage.py
|-- main.py
|-- .gitignore
`-- README.md
```

## Object-Oriented Programming

The project applies the following OOP concepts:

- Classes and objects
- Constructors
- Instance attributes
- Instance methods
- Encapsulation
- Inheritance
- Polymorphism
- Method overriding
- The `super()` function
- Object interaction

### Book Class

Represents a library book and manages its information, borrowing status, borrower information, and return operations.

### Novel Class

Inherits from Book and includes a genre attribute.

### Magazine Class

Inherits from Book and includes an issue attribute.

### User Class

Represents a library user and manages authentication, borrowed books, ownership validation, serialization, and return operations.

### Library Class

Manages books, users, registration, authentication, search operations, and book information display.

### Storage Class

Manages JSON-based data persistence, model reconstruction, initial inventory creation, missing directory handling, and legacy borrowed-book data normalization.

### Command-Line Interface

Provides an interactive interface for user registration, authentication, book listing, borrowing, returning, borrowed book tracking, and saving library data.

## Installation

### Requirements

- Python 3.10 or later (expected compatibility)
- Git

The project uses Python's standard library. No external Python packages are required.

Testing was performed using Python 3.15. Compatibility with earlier Python versions has not been independently verified.

Clone the repository:

```bash
git clone https://github.com/WIT12-Course/Team3_LibMngSyst_Week4.git
cd Team3_LibMngSyst_Week4
```

## Usage

Start the command-line application from the project root:

```bash
python main.py
```

### Authentication Menu

```text
1. Login
2. Register
3. Exit
```

New users can create an account before logging in.

### User Menu

```text
1 - List all books
2 - Borrow a book
3 - Return a book
4 - Show my borrowed books
5 - Save and exit
```

Books can be borrowed and returned by entering their titles.

Library changes are automatically saved after successful registration, borrowing, returning, and application exit.

Saved users, books, and borrowing relationships are restored when the application restarts.

## Initial Book Inventory

The `seed_books()` function generates the following initial inventory:

| Book Type | Quantity |
|---|---:|
| Book | 4 |
| Novel | 4 |
| Magazine | 4 |
| **Total** | **12** |

All newly generated books are initially available for borrowing.

If the JSON file does not exist, the application creates an initial library containing 12 books and saves it.

Existing library data is loaded instead of generating another inventory.

Inventory generation, object independence, duplicate prevention, JSON compatibility, and first-startup functionality have been tested successfully.

## JSON Data Persistence

The library data file is located at:

```text
data/library.json
```

The JSON structure contains library information, book records, user records, borrowing status, and relationships between books and users.

Borrowed books are represented using title and author information.

Example:

```json
{
    "name": "DemoUser",
    "password": "1234",
    "borrowed_books": [
        {
            "title": "1984",
            "author": "George Orwell"
        }
    ]
}
```

The combination of title and author allows the User model to distinguish books with identical titles and different authors.

Validate the JSON file:

```bash
python -m json.tool data/library.json
```

The included sample data contains 12 books and one demonstration user.

Demo credentials:

- Username: `a`
- Password: `a`

The demonstration user has borrowed Travel World.

JSON serialization, deserialization, data restoration, missing file handling, missing directory handling, and tested legacy compatibility scenarios have been verified on the integrated testing branch.

Sample usernames and passwords are demonstration data.

Plaintext passwords are used for educational purposes and are not suitable for production systems.

## Automated Testing

The project uses Python's built-in `unittest` framework.

Run all automated tests from the project root:

```bash
python -m unittest discover -s tests -v
```

Run the tests with reduced output:

```bash
python -m unittest discover -s tests -q
```

### Automated Test Suite

| Test File | Tests | Passed | Failed |
|---|---:|---:|---:|
| test_library.py | 26 | 26 | 0 |
| test_storage.py | 17 | 17 | 0 |
| test_user.py | 6 | 6 | 0 |
| test_legacy.py | 9 | 9 | 0 |
| test_seed_books.py | 11 | 11 | 0 |
| test_startup.py | 10 | 10 | 0 |
| **Total** | **79** | **79** | **0** |

### Tested Scenarios

#### Library and Models

- Library initialization.
- Book and user registration.
- Duplicate prevention.
- Authentication.
- Book and user search.
- Book information display.
- Borrowing and returning.
- Unauthorized return prevention.
- Serialization and deserialization.
- Same-title books with different authors.

#### Storage

- JSON file creation.
- JSON saving and loading.
- Library data restoration.
- Book subclass reconstruction.
- User credential restoration.
- Borrowing relationship persistence.
- Empty library persistence.
- Invalid JSON handling.
- Invalid data structure handling.
- Unicode compatibility.
- Legacy data conversion.

#### User Model

- Ownership protection.
- Legacy book returns.
- Unauthorized legacy returns.
- Borrowed book listing.
- Backward-compatible method aliases.
- Borrowed list protection.

#### Legacy Integration

- Loading legacy JSON records.
- Same-title books with different authors.
- Ownership validation.
- Correct book returns.
- Saving and reloading updated borrowing information.

#### Initial Inventory

- Inventory size.
- Book, Novel, and Magazine distribution.
- Initial borrowing status.
- Duplicate detection.
- Genre and issue information.
- JSON save/load compatibility.
- Independent object creation.

#### Application Startup

- Missing JSON file creation.
- Initial book count.
- Initial empty user list.
- Initial book availability.
- Duplicate prevention after reloading.
- Existing JSON preservation.
- Missing directory creation.
- JSON saving in a new directory.
- Saved JSON restoration.
- Complete first-startup functionality.

## End-to-End Testing

The actual command-line application was tested in an isolated temporary directory using three separate application sessions.

The original repository data was not modified during these tests.

### End-to-End Test Results

| Test ID | Test Scenario | Result |
|---|---|---|
| E2E-01 | First startup and creation of 12 books | PASS |
| E2E-02 | User registration | PASS |
| E2E-03 | User login | PASS |
| E2E-04 | List all books | PASS |
| E2E-05 | Borrow a book | PASS |
| E2E-06 | Show borrowed books | PASS |
| E2E-07 | Save and exit | PASS |
| E2E-08 | Restart and restore borrowing | PASS |
| E2E-09 | Return a book | PASS |
| E2E-10 | Returned book persistence | PASS |

All 10 end-to-end checks passed successfully.

These checks were executed separately from the automated unittest suite using a temporary subprocess-based test script.

## Final Testing Summary

| Test Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Automated tests | 79 | 79 | 0 |
| End-to-end checks | 10 | 10 | 0 |
| **Total** | **89** | **89** | **0** |

### Latest Regression Test Results

| Metric | Result |
|---|---:|
| Automated Tests | 79 |
| Passed | 79 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Success Rate | 100% |
| Execution Time | 0.106 seconds |
| Test Date | 26 December 2026 |

All executed automated tests and end-to-end checks passed on the integrated testing branch.

Some scenarios overlap between test categories.

A 100% test pass rate does not represent 100% code coverage or guarantee that the application is free of defects.

## Bug Tracking

| Bug ID | Description | Status |
|---|---|---|
| BUG-001 | Book AttributeError | Closed |
| BUG-002 | User password AttributeError | Closed |
| BUG-003 | Book information display issue | Closed |
| BUG-004 | Same-title book borrowing conflict | Closed - Model Level |
| BUG-005 | Legacy JSON borrowing compatibility | Closed |
| BUG-006 | Missing JSON file handling | Verified - Pending Merge |
| BUG-007 | Missing data directory handling | Verified - Pending Merge |

Resolved issues are retained in the test suite where applicable to prevent regressions.

BUG-004 has been resolved at the model level. Title-only CLI searches may remain ambiguous when multiple books share the same title.

BUG-005 has been verified through User model and Storage integration tests.

BUG-006 and BUG-007 have been addressed and verified on the integrated testing branch. Their final closure requires review and merging into the main branch.

## Known Limitations

- Passwords are stored as plaintext for educational purposes.
- Title-only CLI book selection may be ambiguous when books share the same title.
- Initial inventory initialization logic exists in both the CLI and Storage layers.
- JSON saving is not atomic.
- Graceful CLI error handling for corrupted JSON and storage failures is limited.
- Automated code coverage has not been measured.
- End-to-end checks are not currently included in the repository's unittest suite.
- Compatibility with earlier supported Python versions has not been independently verified.

## Team Responsibilities

| Team Member | Responsibility |
|---|---|
| Fevzi | Book models, initial inventory, additional Storage and CLI integration |
| Sinan | User model, ownership validation and legacy compatibility |
| Güven | Library core, authentication and search |
| Canan | JSON persistence |
| Nur | Command-line interface |
| Mustafa | Automated testing, integration testing, regression testing, startup fixes, sample JSON, documentation and final verification |

## Git Workflow

Each team member works on a dedicated branch.

Changes are submitted through pull requests and reviewed before merging into the main branch.

Direct changes to the main branch should be avoided.

The testing workflow includes:

1. Code review.
2. Isolated branch testing.
3. Functional testing.
4. Bug retesting.
5. Integration testing.
6. Regression testing.
7. End-to-end testing.
8. Final documentation and submission verification.

## Project Status

**Current status: Final Testing Completed - Pending Review and Merge**

| Activity | Status |
|---|---|
| Model development and testing | Completed |
| JSON persistence testing | Completed |
| Legacy integration testing | Completed for tested scenarios |
| Initial inventory testing | Completed |
| Startup testing | Completed |
| CLI integration testing | Completed |
| Automated regression testing | 79/79 passed |
| End-to-end testing | 10/10 passed |
| Final documentation | Prepared |
| Peer review | Pending |
| Final merge | Pending |
| Final submission verification | Pending |

The core project requirements have been implemented and successfully tested on the integrated testing branch.

Final release requires peer review, merging the remaining changes, and verification of the main branch.

## Educational Purpose

This project was developed to improve Python programming, Object-Oriented Programming, software testing, debugging, JSON data persistence, documentation, Git, GitHub, and teamwork skills.