/*
 * Project: C++ Stack-Based Text Editor
 * Author: Ercüment Çavuşoğlu
 * Standard: C++17
 *
 * Description:
 * A command-line text editor featuring stack-based undo,
 * text manipulation, input validation and file saving.
 */

#include <iostream>
#include <string>
#include <stack>
#include <fstream>
#include <sstream>

class TextEditor {
private:
    std::string text;
    std::stack<std::string> history;

public:
    // Append new content to the current text.
    void append(const std::string& content) {
        if (content.empty()) {
            return;
        }

        history.push(text);
        text += content;
    }

    // Remove the last count bytes from the text.
    bool remove(long long count) {
        if (count < 0 ||
            static_cast<unsigned long long>(count) > text.size()) {
            return false;
        }

        if (count == 0) {
            return true;
        }

        history.push(text);
        text.erase(text.size() - static_cast<std::size_t>(count));

        return true;
    }

    // Display the first count bytes of the text.
    bool print(long long count) const {
        if (count < 0 ||
            static_cast<unsigned long long>(count) > text.size()) {
            return false;
        }

        std::cout << text.substr(
            0, static_cast<std::size_t>(count)
        ) << '\n';

        return true;
    }

    // Restore the most recent text state.
    bool undo() {
        if (history.empty()) {
            return false;
        }

        text = history.top();
        history.pop();

        return true;
    }

    // Save the current text to a file.
    bool save(const std::string& filename) const {
        if (filename.empty()) {
            return false;
        }

        std::ofstream file(filename, std::ios::binary);

        if (!file.is_open()) {
            return false;
        }

        file << text;
        file.close();

        return !file.fail();
    }
};

// Display the available editor commands.
void displayMenu() {
    std::cout
        << "========================================\n"
        << "       C++ Stack-Based Text Editor      \n"
        << "========================================\n"
        << "1 <text>     - Append text\n"
        << "2 <count>    - Delete text from the end\n"
        << "3 <count>    - Print text from the beginning\n"
        << "4            - Undo last modification\n"
        << "5 <filename> - Save and exit\n"
        << "========================================\n";
}

int main() {
    TextEditor editor;
    std::string line;

    displayMenu();

    while (true) {
        std::cout << "\nEnter command: ";

        if (!std::getline(std::cin, line)) {
            break;
        }

        std::istringstream input(line);
        int command;

        if (!(input >> command)) {
            std::cerr << "Error: Invalid command.\n";
            continue;
        }

        switch (command) {

            case 1: {
                std::string content;
                std::getline(input, content);

                // Remove the command separator.
                if (!content.empty() && content.front() == ' ') {
                    content.erase(0, 1);
                }

                if (content.empty()) {
                    std::cerr << "Error: Text cannot be empty.\n";
                    break;
                }

                editor.append(content);
                std::cout << "Text appended successfully.\n";
                break;
            }

            case 2: {
                long long count;
                std::string extra;

                if (!(input >> count) || (input >> extra) ||
                    !editor.remove(count)) {
                    std::cerr << "Error: Invalid deletion count.\n";
                } else {
                    std::cout << "Text deleted successfully.\n";
                }

                break;
            }

            case 3: {
                long long count;
                std::string extra;

                if (!(input >> count) || (input >> extra) ||
                    !editor.print(count)) {
                    std::cerr << "Error: Invalid print count.\n";
                }

                break;
            }

            case 4: {
                std::string extra;

                if (input >> extra) {
                    std::cerr << "Error: Undo takes no arguments.\n";
                } else if (editor.undo()) {
                    std::cout << "Undo completed successfully.\n";
                } else {
                    std::cerr << "Error: No previous state available.\n";
                }

                break;
            }

            case 5: {
                std::string filename;
                std::getline(input >> std::ws, filename);

                if (editor.save(filename)) {
                    std::cout << "File saved successfully.\n";
                    std::cout << "Exiting Text Editor...\n";
                    return 0;
                }

                std::cerr << "Error: Unable to save the file.\n";
                break;
            }

            default:
                std::cerr << "Error: Unknown command.\n";
                break;
        }
    }

    return 0;
}
