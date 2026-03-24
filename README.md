```markdown
# 🎓 Student Management System

[![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Project Status](https://img.shields.io/badge/Status-Stable-success.svg)](https://github.com/Akshay94os/student-management-system)

A simple, intuitive desktop application built with Python and `ttkbootstrap` for efficiently managing student records.

## 🌟 Overview

The Student Management System is a lightweight, graphical user interface (GUI) application designed to help users easily add, view, and delete student information. It provides a clean and responsive interface for basic student data management, making it ideal for small educational settings, individual tutors, or personal use. All student data is persistently stored in a local SQLite database.

## ✨ Features

*   **Add Student Records**: Quickly input and save new student details including Name, Roll Number, and Course.
*   **View Student List**: Display all added students in an organized, tabular format within the application.
*   **Delete Student Records**: Easily remove selected student entries from the database.
*   **Persistent Storage**: All data is stored locally using SQLite, ensuring information is saved between sessions.
*   **Modern GUI**: Utilizes `ttkbootstrap` for a visually appealing and user-friendly interface with theming capabilities.
*   **Real-time Status Updates**: Provides immediate feedback on operations (e.g., "Student Added Successfully", "Record Deleted").

## 🛠️ Tech Stack

*   **Python**: The core programming language.
*   **`ttkbootstrap`**: A modern, themed extension for Tkinter, providing a professional and attractive GUI.
*   **`sqlite3`**: Python's built-in module for working with SQLite databases, used for local data storage.

## 🏗️ Architecture

This project follows a simple, single-file architecture (`std_mng_system.py`) that integrates both the GUI and database logic.

*   **Database Layer**: Uses `sqlite3` to create and interact with a local `students.db` file. It handles `CREATE TABLE`, `INSERT`, `DELETE`, and `SELECT` operations.
*   **GUI Layer**: Built with `ttkbootstrap` (a Tkinter wrapper) to provide the user interface elements like labels, entry fields, buttons, and a `Treeview` widget for displaying student data.
*   **Application Logic**: Python functions (`add_student`, `delete_student`, `load_students`, `clear_fields`) manage the flow of data between the GUI and the database.

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

*   **Python 3.6+**: Download and install from [python.org](https://www.python.org/downloads/).

### Installation

1.  **Clone the repository** (or download the `std_mng_system.py` file directly):
    ```bash
    git clone https://github.com/Akshay94os/student-management-system.git
    cd student-management-system
    ```

2.  **Install `ttkbootstrap`**:
    ```bash
    pip install ttkbootstrap
    ```

### Configuration

No explicit configuration files are needed. The application automatically creates a `students.db` SQLite database file in the same directory as `std_mng_system.py` upon its first run.

## 💡 Usage

To run the application, simply execute the Python script:

```bash
python std_mng_system.py
```

Once launched, you will see the Student Management System window:

1.  **Add a Student**:
    *   Enter the student's `Name`, `Roll No`, and `Course` into the respective input fields.
    *   Click the **"Add Student"** button.
    *   A success message will appear, and the student will be added to the table below.

2.  **View Students**:
    *   All added students are displayed in the table with columns for `ID`, `Name`, `Roll`, and `Course`.
    *   The table automatically updates when new students are added or deleted.

3.  **Delete a Student**:
    *   Select a row in the student table by clicking on it.
    *   Click the **"Delete Selected"** button.
    *   A confirmation message will appear, and the selected student will be removed from the table and database.

## ⚙️ Development

### Setting up Development Environment

1.  Ensure you have Python 3.6+ and `ttkbootstrap` installed as per the [Installation](#installation) steps.
2.  Open `std_mng_system.py` in your preferred Python IDE or text editor.

### Running Tests

This project does not currently include automated tests. Manual testing involves interacting with the GUI to verify functionality.

### Code Style Guidelines

*   Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) for Python code style.
*   Use clear and descriptive variable and function names.

## 🚀 Deployment

This is a standalone desktop application. Deployment typically involves distributing the `std_mng_system.py` file along with instructions for installing Python and `ttkbootstrap`. For a more user-friendly distribution, you could use tools like `PyInstaller` to create an executable:

1.  **Install PyInstaller**:
    ```bash
    pip install pyinstaller
    ```
2.  **Create an executable**:
    ```bash
    pyinstaller --onefile --windowed std_mng_system.py
    ```
    This will generate an executable in the `dist/` directory.

## 🤝 Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please follow these steps:

1.  **Fork** the repository.
2.  **Create a new branch** (`git checkout -b feature/YourFeature`).
3.  **Make your changes**.
4.  **Commit your changes** (`git commit -m 'Add some feature'`).
5.  **Push to the branch** (`git push origin feature/YourFeature`).
6.  **Open a Pull Request**.

## ⁉️ Troubleshooting

*   **`ModuleNotFoundError: No module named 'ttkbootstrap'`**:
    *   This means `ttkbootstrap` is not installed. Run `pip install ttkbootstrap`.
*   **Database file not found or permission issues**:
    *   Ensure the script has write permissions in the directory where it's executed, as it creates `students.db` there.
*   **Application window doesn't appear**:
    *   Check your Python installation and ensure there are no syntax errors in the `std_mng_system.py` file.

## 🗺️ Roadmap

*   **Edit Student Records**: Add functionality to modify existing student details.
*   **Search and Filter**: Implement search capabilities to find students by name, roll number, or course.
*   **Data Export/Import**: Allow exporting student data to CSV/Excel and importing from external files.
*   **Improved Error Handling**: More robust validation and user feedback for various scenarios.
*   **Advanced Theming**: Allow users to select different `ttkbootstrap` themes.

## 📄 License & Credits

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Credits:**

*   **Akshay94os**: Original author and maintainer.
*   **`ttkbootstrap`**: For providing an excellent and modern GUI framework for Tkinter.
```