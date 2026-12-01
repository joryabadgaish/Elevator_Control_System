
# Elevator Control System

CSC 404 - Language Theory and Finite Automata

## Project Overview

This project implements a lexical analyzer and a syntax analyzer for a simplified elevator control system using ANTLR v4 and Python.

The system reads an input file, generates tokens, validates the sequence according to the defined grammar, and generates a parse tree for accepted inputs.

## Requirements

- Python 3.12
- Java JDK 17
- PyCharm
- ANTLR v4 Grammar Plugin
- ANTLR 4.13.2

## Installation

Install the required Python package:

```bash
python -m pip install -r requirements.txt
```

## Language Alphabet

| Symbol | Token |
|--------|-------|
| c | CALL |
| o | OPEN |
| s1 | FLOOR_1 |
| s2 | FLOOR_2 |
| s3 | FLOOR_3 |
| d | CLOSE |
| m | MOVE |
| a | ARRIVE |
| x | EXIT |
| b | OBSTRUCTION |
| v | CLEAR |
| t | EMERGENCY |
| z | RESET |

The combined grammar is defined in `Elevator.g4`, with `trip` as the start rule.

## Running the System

Run:

```bash
python main.py
```

Enter the path of a UTF-8 text file containing an elevator operation sequence.

Example:

```text
test_cases/valid_single_destination.txt
```

The system displays the generated tokens, acceptance or rejection result, and textual parse tree for valid inputs. Invalid inputs are rejected with the corresponding error message.

New input files can also be created and tested without modifying the source code.

## Input Examples

Valid sequence:

```text
c o s2 v d m a o x
```

Invalid sequence:

```text
c o s2 m a o x
```

## Graphical Parse Tree

To visualize the parse tree in PyCharm:

1. Open `Elevator.g4`.
2. Right-click the `trip` rule.
3. Select `Test Rule trip`.
4. Enter a sequence or select an input file in ANTLR Preview.
5. View the graphical parse tree.

## Testing

Run the following commands:

```bash
python test_lexer.py
python test_parser_student2.py
python test_integration.py
```

| Testing Level | Passed | Failed |
|---------------|--------|--------|
| Lexer | 7/7 | 0 |
| Parser | 17/17 | 0 |
| Integration | 19/19 | 0 |
| Total | 43/43 | 0 |

All tests produced the expected results. Graphical parse tree visualization was also verified.

## Project Structure

- `Elevator.g4`: Combined lexer and parser grammar.
- `generated/`: ANTLR-generated files.
- `main.py`: Main integration program.
- `test_cases/`: Input test files.
- `test_lexer.py`: Lexer testing.
- `test_parser_student2.py`: Parser testing.
- `test_integration.py`: Automated integration testing.
- `requirements.txt`: Python dependencies.



