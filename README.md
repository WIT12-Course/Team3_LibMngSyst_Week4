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
- Initial inventory generation with 12 books.
- Automated unit and integration testing.

### Pending Integration and Verification

- Automatic inventory initialization on first startup.
- Missing JSON file handling.
- Missing data directory handling.
- Complete CLI and Storage integration.
- Borrowed book display through the CLI.
- Save and exit functionality.
- Final end-to-end testing.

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
|   `-- test_seed_books.py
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
- The super() function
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

Manages JSON-based data persistence, model reconstruction, and legacy borrowed-book data normalization.

## Installation

### Requirements

- Python 3.10 or later
- Git

The project uses Python's standard library. No external Python packages are currently required.

Clone the repository:

```bash
git clone https://github.com/WIT12-Course/Team3_LibMngSyst_Week4.git
cd Team3_LibMngSyst_Week4
```

## Usage

Start the command-line application:

```bash
python main.py
```

The command-line interface is currently under integration and testing.

Full persistence and end-to-end functionality must be verified before final release.

## Initial Book Inventory

The `seed_books()` function generates an initial inventory containing:

| Book Type | Quantity |
|---|---:|
| Book | 4 |
| Novel | 4 |
| Magazine | 4 |
| Total | 12 |

All generated books are initially available for borrowing.

Inventory generation, object independence, duplicate prevention, and JSON compatibility have been tested successfully.

Automatic inventory initialization during application startup is pending verification.

## JSON Data Persistence

The sample JSON file is located at:

```text
data/library.json
```

The JSON structure contains library information, book records, user records, borrowing status, and relationships between books and users.

Borrowed books are represented using title and author information.

Example:

```json
{
    "name": "Ali",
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

Validate the sample JSON file:

```bash
python -m json.tool data/library.json
```

JSON serialization, deserialization, data restoration, and tested legacy compatibility scenarios have been verified.

Sample usernames and passwords are fictional test data.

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

### Test Suite

| Test File | Tests | Passed | Failed |
|---|---:|---:|---:|
| test_library.py | 26 | 26 | 0 |
| test_storage.py | 17 | 17 | 0 |
| test_user.py | 6 | 6 | 0 |
| test_legacy.py | 9 | 9 | 0 |
| test_seed_books.py | 11 | 11 | 0 |
| **Total** | **69** | **69** | **0** |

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

### Latest Automated Test Results

| Metric | Result |
|---|---:|
| Total Tests | 69 |
| Passed | 69 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Success Rate | 100% |
| Execution Time | 0.043 seconds |
| Test Date | 26 December 2026 |

These results represent the current integration testing snapshot.

A 100% test pass rate does not represent 100% code coverage or guarantee that the application is free of defects.

Final CLI integration and end-to-end testing are pending.

## Bug Tracking

| Bug ID | Description | Status |
|---|---|---|
| BUG-001 | Book AttributeError | Closed |
| BUG-002 | User password AttributeError | Closed |
| BUG-003 | Book information display issue | Closed |
| BUG-004 | Same-title book borrowing conflict | Closed - Model Level |
| BUG-005 | Legacy JSON borrowing compatibility | Closed |
| BUG-006 | Missing JSON file handling | Open |
| BUG-007 | Missing data directory handling | Pending |

Resolved issues are retained in the test suite where applicable to prevent regressions.

BUG-004 requires further CLI-level verification because title-only searches may remain ambiguous.

BUG-005 has been verified through User model and Storage integration tests.

## Known Limitations

- Passwords are stored as plaintext for educational purposes.
- Full CLI persistence integration is pending.
- Missing JSON file handling requires further implementation or verification.
- Missing directory handling requires further implementation or verification.
- Title-only book selection may be ambiguous.
- Final application restart and end-to-end scenarios have not yet been verified.
- Automated code coverage has not been measured.

## Team Responsibilities

| Team Member | Responsibility |
|---|---|
| Fevzi | Book models, initial inventory and additional Storage integration |
| Sinan | User model, ownership validation and legacy compatibility |
| Güven | Library core, authentication and search |
| Canan | JSON persistence |
| Nur | Command-line interface |
| Mustafa | Automated testing, integration testing, regression testing, sample JSON, documentation and final verification |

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

**Current status: Integration and Testing**

- Model testing: Completed.
- Storage testing: Completed for current automated scenarios.
- Legacy integration testing: Completed for tested scenarios.
- Initial inventory testing: Completed.
- Automated regression testing: 69/69 passed.
- Final CLI integration: Pending.
- Final bug verification: Pending.
- End-to-end testing: Pending.
- Final submission: Pending.

## Educational Purpose

This project was developed to improve Python programming, Object-Oriented Programming, software testing, debugging, JSON data persistence, documentation, Git, GitHub, and teamwork skills.