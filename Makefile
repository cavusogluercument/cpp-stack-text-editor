# Project: C++ Stack-Based Text Editor
# Author: Ercument Cavusoglu
# Standard: C++17

CXX := g++
CXXFLAGS := -std=c++17 -Wall -Wextra -Wpedantic -O2

SRC := src/text_editor.cpp

ifeq ($(OS),Windows_NT)
    TARGET := text_editor.exe
    RUN := .\$(TARGET)
    CLEAN := cmd /C del /Q
else
    TARGET := text_editor
    RUN := ./$(TARGET)
    CLEAN := rm -f
endif

.PHONY: all run clean

all: $(TARGET)

$(TARGET): $(SRC)
	$(CXX) $(CXXFLAGS) $(SRC) -o $(TARGET)

run: $(TARGET)
	$(RUN)

clean:
	$(CLEAN) $(TARGET)
