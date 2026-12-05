# C++ Stack-Based Text Editor
[![C++ CI](https://github.com/cavusogluercument/cpp-stack-text-editor/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/cpp-stack-text-editor/actions/workflows/ci.yml)
![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?style=flat-square&logo=cplusplus)
![Build](https://img.shields.io/badge/Build-GNU%20Make-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Data Structure](https://img.shields.io/badge/Data%20Structure-Stack-blue?style=flat-square)
![Interface](https://img.shields.io/badge/Interface-CLI-purple?style=flat-square)

## Overview

A lightweight command-line text editor developed in C++17, featuring a stack-based undo mechanism, dynamic text manipulation, and file-saving capabilities.

The project demonstrates fundamental data structures, algorithm design, state management, file handling, and Last-In-First-Out (LIFO) principles.

## Project Objectives

- Implement a command-line text editing application.
- Apply stack-based data structures to undo operations.
- Perform dynamic text manipulation.
- Manage previous text states.
- Implement file output operations.
- Demonstrate modern C++ programming techniques.
- Support automated compilation using GNU Make.

## Key Features

- Text insertion and concatenation
- Text deletion
- Partial text display
- Stack-based undo mechanism
- Text history management
- File saving
- Interactive command-line interface
- Makefile-based build automation

## Supported Commands

| Command | Operation | Description |
|---|---|---|
| 1 | append | Appends text to the current content. |
| 2 | delete | Removes the specified amount of text from the end. |
| 3 | print | Displays the specified portion of the text. |
| 4 | undo | Restores the previous text state. |
| 5 | save | Saves the text to a file and exits upon successful completion. |

## Algorithm Workflow

1. Initialize an empty text string.
2. Initialize an empty history stack.
3. Read and validate the user command.
4. Store the current text state before modification.
5. Perform the requested editing operation.
6. Restore the previous state when an undo command is received.
7. Save the final text to a file when requested.
8. Terminate the application.

## Stack-Based Undo Mechanism

The undo mechanism follows the Last-In-First-Out (LIFO) principle.

Before each text modification, the current text state is pushed onto a stack. When an undo operation is requested, the most recent state is restored and removed from the stack.

```text
Initial state: ""

Append "Hello"
Current text: "Hello"

Append " World"
Current text: "Hello World"

Undo
Current text: "Hello"
```

## Data Structures

| Data Structure | Purpose |
|---|---|
| std::string | Text storage and manipulation |
| std::stack | Previous text state management |
| std::ofstream | File output operations |

## Complexity Analysis

Let n represent the current text length, k represent the amount of text involved in an operation, and m represent the length of the previous text state.

| Operation | Time Complexity |
|---|---|
| Append | O(n + k) |
| Delete | O(n) |
| Print | O(k) |
| Undo | O(m) |
| Save | O(n) |

The snapshot-based undo mechanism stores complete text states. Memory consumption depends on the number and size of stored snapshots.

## Technologies Used

- C++17
- Standard Template Library (STL)
- Stack data structure
- LIFO algorithm
- String manipulation
- File handling
- GNU Make
- GCC / MinGW
- GDB
- Visual Studio Code

## Project Structure

```text
cpp-stack-text-editor/
│
├── src/
│   └── text_editor.cpp
│
├── .vscode/
│   ├── launch.json
│   └── tasks.json
│
├── Makefile
├── README.md
├── .gitignore
└── LICENSE
```

## Requirements

- C++17-compatible compiler
- GCC / MinGW
- GNU Make (optional)
- Visual Studio Code (optional)
- GDB (optional)

## Build and Run

### Using Makefile

Build the application:

```bash
make
```

Build and run the application:

```bash
make run
```

Clean generated files:

```bash
make clean
```

For Windows environments using MinGW:

```bash
mingw32-make
```

### Manual Compilation

**Windows**

```bash
g++ -std=c++17 -Wall -Wextra src/text_editor.cpp -o text_editor.exe
```

```powershell
.\text_editor.exe
```

**Linux / macOS**

```bash
g++ -std=c++17 -Wall -Wextra src/text_editor.cpp -o text_editor
```

```bash
./text_editor
```

### Using Visual Studio Code

1. Open the project directory.
2. Install the Microsoft C/C++ extension.
3. Configure GCC and GDB.
4. Press `Ctrl + Shift + B` to build.
5. Press `F5` to start debugging.

## Example Usage

```text
1 Hello
1 World
3 10
2 5
4
5 output.txt
```

Expected printed text:

```text
HelloWorld
```

Expected saved file content:

```text
HelloWorld
```

## Current Limitations

- Command-line interface only.
- Snapshot-based undo history.
- No redo functionality.
- No graphical user interface.
- Byte-based text indexing in the original implementation.

## Development Roadmap

- [ ] UTF-8 character-aware text manipulation
- [ ] Input validation and error handling
- [ ] Redo functionality
- [ ] File loading
- [ ] Search and replace
- [ ] Cursor-based text insertion
- [ ] Multi-line text editing
- [ ] Memory-efficient undo history
- [ ] Automated software testing
- [ ] GitHub Actions CI integration
- [ ] Cross-platform build verification
- [ ] Graphical user interface

## Author

**Ercüment Çavuşoğlu**

Electrical and Electronics Engineer | M.Sc. | Computer Programming

### Research and Development Interests

- Software Engineering
- Data Structures and Algorithms
- Artificial Intelligence and Machine Learning
- Embedded Systems
- Robotics and Autonomous Systems

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
