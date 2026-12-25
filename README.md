# Library Management System – Team 3

## Project Overview

The Library Management System is a Python-based group project
developed as part of the Week 4 Python module.

The project demonstrates Object-Oriented Programming (OOP),
team collaboration, version control, automated testing,
and JSON-based data persistence.

## Features

### Implemented Features

- Add books and users.
- Prevent duplicate book and user registration.
- Authenticate users with a username and password.
- Search for books and users.
- Borrow and return books.
- Prevent double borrowing.
- Track borrowed books.
- Support Book, Novel, and Magazine classes.
- Convert model data into dictionaries.

### Planned or Pending Verification

- Display all available and borrowed books correctly.
- Save and load library data using JSON.
- Restore relationships between books and users.
- Provide a command-line interface.
- Complete end-to-end testing.

## Project Structure

```text
Team3_LibMngSyst_Week4/
├── models/
│   ├── book.py
│   └── user.py
├── data/
│   └── library.json
├── tests/
│   └── test_library.py
├── library.py
├── first.py
├── .gitignore
└── README.md
```

The storage.py and main.py modules will be included
after team integration.

## Object-Oriented Programming

The project applies the following OOP concepts:

- Classes and objects
- Constructors
- Instance attributes
- Instance methods
- Inheritance
- Method overriding
- The super() function
- Object interaction

### Book Class

Represents a library book and manages its information,
borrowing status, and return operations.

### Novel Class

Inherits from Book and includes a genre attribute.

### Magazine Class

Inherits from Book and includes an issue attribute.

### User Class

Represents a library user and manages authentication,
borrowed books, and return operations.

### Library Class

Manages books, users, registration, authentication,
and search operations.

## Installation

Requirements:

- Python 3
- Git

The currently implemented modules and automated tests
use Python's standard library.

Clone the repository:

```bash
git clone https://github.com/WIT12-Course/Team3_LibMngSyst_Week4.git
cd Team3_LibMngSyst_Week4
```

## Usage

The final command-line interface will be available
after main.py has been integrated and verified.

## JSON Data Persistence

The sample JSON file is located at:

```text
data/library.json
```

The file contains:

- Library information
- Book records
- Novel records
- Magazine records
- User records
- Borrowing status
- Borrowed book relationships

Validate the JSON file:

```bash
python -m json.tool data/library.json
```

The sample JSON file has passed syntax validation.
Compatibility with the final storage module is pending.

Sample usernames and passwords are fictional test data.
Plaintext passwords are used for educational purposes
and are not suitable for production systems.

## Automated Testing

The project uses Python's built-in unittest framework.

Test file:

```text
tests/test_library.py
```

Run the automated tests from the project root:

```bash
python -m unittest discover -s tests -v
```

### Test Coverage

- Library initialization
- Book registration
- Duplicate book prevention
- User registration
- Duplicate user prevention
- Valid and invalid login
- Book and user search
- Book information display
- Borrowing and returning books
- Double borrowing prevention
- Unauthorized return prevention
- Novel and Magazine information
- Same-title book borrowing conflicts
- Book serialization using `to_dict()`.
- Novel serialization including genre information.
- Magazine serialization including issue information.
- User serialization using `to_dict()`.
- User deserialization using `from_dict()`.
- Borrowed book and user data consistency during serialization.
All six serialization and deserialization tests passed successfully.

JSON file persistence, data restoration, and end-to-end testing
are pending until the storage and CLI implementations are available.

### Current Test Results

| Metric | Result |
|---|---:|
| Total Tests | 26 |
| Passed | 24 |
| Failed | 2 |
| Skipped | 0 |
| Success Rate | 92.31% |

These results represent the current integration testing
snapshot and will be updated after further integration.

JSON persistence and end-to-end tests are pending.

## Known Issues

| Bug ID | Description | Status |
|--------|-------------|--------|
| BUG-001 | Book AttributeError | Closed |
| BUG-002 | User Password AttributeError | Closed |
| BUG-003 | Book information is not displayed | Open |
| BUG-004 | Same-title book borrowing conflict | Open |

BUG-004 requires team agreement on how books with
identical titles should be identified.

Known failing tests are retained to support regression
testing and verification of future bug fixes.

## Team Responsibilities

| Team Member | Responsibility |
|-------------|----------------|
| Fevzi | Book, Novel and Magazine models |
| Sinan | User model |
| Güven | Library core |
| Canan | JSON persistence |
| Nur | Command-line interface |
| Testing and Documentation | Integration tests, sample JSON, README and final verification |

## Git Workflow

Each team member works on a dedicated branch.

Changes are submitted through pull requests and reviewed
before merging into the main branch.

Direct changes to the main branch should be avoided.

## Project Status

The project is currently in the integration and testing phase.

Final storage integration, command-line integration,
bug fixes, and end-to-end testing are pending.

## Educational Purpose

This project was developed to improve Python programming,
Object-Oriented Programming, software testing,
documentation, Git, GitHub, and teamwork skills.