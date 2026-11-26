# Elevator Control System

CSC 404 - Language Theory and Finite Automata

## Project Overview

This project implements a lexical analyzer and a syntax analyzer for a simplified elevator control system using ANTLR v4 and Python.

## Requirements

- Python 3.12
- Java
- PyCharm
- ANTLR v4 plugin
- ANTLR 4.13.2

## Installation

Install the required Python package using:

```bash
python -m pip install -r requirements.txt
```

## Team Responsibilities

- Student 1: Lexer and environment setup
- Student 2: Parser and parse tree
- Student 3: Integration and validation

## Lexer Implementation

The lexer is implemented using ANTLR 4.13.2. It recognizes
the 13 symbols defined in our elevator control system
and ignores whitespace.

The lexer converts input symbols into tokens that will
be used by the parser.

## Lexer Testing

The lexer was tested using the following cases:

- Normal trip
- Two destinations
- Door obstruction
- Emergency stop
- Repeated obstruction
- Repeated emergency
- Invalid character

All tests produced the expected results. Valid symbols
were recognized correctly, and invalid characters
produced a token recognition error.

The parser will check whether the sequence of tokens
follows the grammar rules.

## Running the Lexer Test

Run the following command:

```bash
python test_lexer.py
```

Make sure the required Python package is installed
before running the test.