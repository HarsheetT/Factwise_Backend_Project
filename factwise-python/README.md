# Team Project Planner

## Overview

This project is a Team Project Planner developed using Python and Django.

The application provides APIs for managing:

- Users
- Teams
- Project Boards
- Tasks

The application stores all data using local JSON files instead of a database as required by the assignment.

---

## Project Structure

```
factwise-python/
│
├── api/
│   ├── implementations/
│   │   ├── user_implementation.py
│   │   ├── team_implementation.py
│   │   └── board_implementation.py
│   │
│   ├── storage/
│   │   └── file_storage.py
│   │
│   └── utils/
│       ├── helpers.py
│       ├── validators.py
│       └── constants.py
│
├── planner/
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Features

### User Management

- Create User
- List Users
- Describe User
- Update User
- List User Teams

### Team Management

- Create Team
- List Teams
- Describe Team
- Update Team
- Add Users
- Remove Users
- List Team Users

### Board Management

- Create Board
- Close Board
- List Boards
- Export Board

### Task Management

- Add Task
- Update Task Status

---

## Persistence

The application uses local JSON files for persistence.

Data is stored inside the `db/` folder.

Each entity has its own JSON file.

- users.json
- teams.json
- boards.json
- tasks.json

The storage layer is completely abstracted through the `FileStorage` class.

---

## Design Decisions

The project is divided into separate modules:

### Storage Layer

Responsible for reading and writing JSON files.

Implemented reusable methods:

- read()
- write()
- find_by_id()
- find_by_field()
- update_by_id()
- delete_by_id()

---

### Utility Layer

Contains helper functions for:

- JSON parsing
- JSON response creation
- Date and time generation
- Validation

---

### Implementation Layer

Each module implements the abstract base classes provided in the assignment.

- UserImplementation
- TeamImplementation
- BoardImplementation

---

## Assumptions

The following assumptions were made due to ambiguities in the assignment:

1. `describe_user()` returns `display_name` instead of `description`, because users are created using `display_name`.

2. `add_task()` requires `board_id` in the request although it is not mentioned in the problem statement. Without it, it is not possible to identify the board where the task should be added.

3. Team administrators are automatically added as members of the team during team creation.

4. A team cannot contain more than 50 users.

5. A board can only be closed when every task on that board is marked as COMPLETE.

---

## Export Board

The application exports a project board into a text file inside the `out/` directory.

The exported file contains:

- Board Information
- Status
- Task List
- Assigned User
- Task Status
- Descriptions

---

## Thought Process

The project was designed with modularity and code reusability in mind.

Instead of directly reading and writing JSON files inside every API, a reusable `FileStorage` class was implemented.

Validation logic, helper functions and constants were separated into dedicated utility modules to avoid code duplication.

Relationships between Users, Teams, Boards and Tasks were maintained using unique UUIDs.

This structure makes the application easy to extend and maintain.

---

## Technologies Used

- Python 3
- Django
- JSON
- UUID
- Standard Python Libraries

---

## Future Improvements

- Replace JSON storage with SQLite/PostgreSQL
- Convert APIs into Django REST Framework endpoints
- Add Authentication
- Unit Testing
- Logging
- Pagination
- Search and Filtering

---

## How to Run

Install dependencies

```
pip install -r requirements.txt
```

Run the Django project

```
python manage.py runserver
```

---

## Author

Harsheet Trambadia