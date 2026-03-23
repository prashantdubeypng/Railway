# Railway Management System

This is a backend system design project focused on building a scalable architecture for railway operations. The core goal of this project is to apply SOLID principles and object-oriented design techniques to write clean, maintainable, and scalable Python code.

## System Architecture and Design

The application is divided into independent modules to ensure isolation and clear boundaries:

- **Database Configuration (db_config)**: Manages database connections centrally to avoid redundant connections and manage resources.
- **Train Management**: Handles train-related data such as adding trains and checking details. 
- **Ticket Generation**: Handles the logic for booking, viewing, and canceling tickets.

### SOLID Principles Applied

- **Single Responsibility Principle (SRP)**: Each file and class is strictly responsible for one major function. For example, `db.py` only handles database connections, while `TicketC.py` handles ticket logic.
- **Interface Segregation Principle (ISP)** & **Dependency Inversion Principle (DIP)**: Abstract base classes (`ITrain` and `Ticket`) are used to create contracts. Concrete classes (`Train` and `TicketC`) depend on these abstractions. This ensures methods like `TrainSeatLeft` or `CancelTicket` must be rigorously implemented, preventing rigid dependencies.

## Technologies Used

- Python 3
- Relational Database: MySQL
- Standard Libraries: `abc` (Abstract Base Classes)
- External Packages: `mysql-connector-python`

## What I Learned

Through building this project, I gained practical experience in:

1. **Object-Oriented Design in Python**: How to properly use the `abc` module to enforce interfaces and abstract methods, mimicking strict contract-based programming.
2. **Project Structuring**: Organizing code into explicit packages instead of keeping everything in a single, large script.
3. **Python Import System**: Understanding how explicit relative imports work when bringing different modules into a central entry point script.
4. **Database State Management**: Managing database cursors effectively, avoiding memory leaks, and learning how to handle database states (such as fetching unread results before executing new queries).
5. **Scalable System Thinking**: Breaking down a real-world problem (booking a train ticket) into distinct programming interfaces so the application can slowly grow (e.g., adding payments or different ticket tiers) without requiring a complete rewrite of the core framework.

## How to Run

1. Make sure you have a local MySQL database running.
2. Create a schema named `Railway` and update the username/password in `db_config/db.py`.
3. Install the required MySQL connection package:
   `pip install mysql-connector-python`
4. Run the main application:
   `python Manage.py`
