
from pathlib import Path
from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener

from generated.ElevatorLexer import ElevatorLexer
from generated.ElevatorParser import ElevatorParser


# Collect lexical and syntax errors
class CollectErrors(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol,
                    line, column, msg, e):
        self.errors.append(f"Line {line}:{column}: {msg}")


# Read the input file
def read_input_file(file_path):
    return Path(file_path).read_text(encoding="utf-8")


# Display the generated tokens
def display_tokens(tokens, lexer):
    print("\nGenerated Tokens:")
    print("-" * 40)

    for token in tokens.tokens:
        if token.type != Token.EOF:
            token_name = lexer.symbolicNames[token.type]
            print(f"{token.text:<10} -> {token_name}")


# Analyze the elevator operation sequence
def analyze_input(source):

    print("\nInput Sequence:")
    print(source.strip() or "(Empty input)")

    # Phase 1: Lexical analysis
    lexer = ElevatorLexer(InputStream(source))

    lexical_errors = CollectErrors()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexical_errors)

    tokens = CommonTokenStream(lexer)
    tokens.fill()

    display_tokens(tokens, lexer)

    # Reject input containing lexical errors
    if lexical_errors.errors:
        print("\nResult: REJECTED")
        print("Error Type: Lexical Error")

        for error in lexical_errors.errors:
            print(error)

        return False

    # Phase 2: Syntax analysis
    parser = ElevatorParser(tokens)

    syntax_errors = CollectErrors()
    parser.removeErrorListeners()
    parser.addErrorListener(syntax_errors)

    tree = parser.trip()

    # Reject input containing syntax errors
    if syntax_errors.errors or parser.getNumberOfSyntaxErrors():
        print("\nResult: REJECTED")
        print("Error Type: Syntax Error")

        for error in syntax_errors.errors:
            print(error)

        return False

    # Display the parse tree for valid input
    print("\nResult: ACCEPTED")
    print("\nParse Tree:")
    print(tree.toStringTree(recog=parser))

    return True


# Main program
def main():

    print("=" * 50)
    print("        ELEVATOR CONTROL SYSTEM")
    print("     Lexical and Syntax Analyzer")
    print("=" * 50)

    file_path = input("\nEnter input file path: ").strip().strip('"')

    try:
        source = read_input_file(file_path)

    except FileNotFoundError:
        print("\nResult: REJECTED")
        print("File Error: Input file not found.")
        return

    except UnicodeDecodeError:
        print("\nResult: REJECTED")
        print("File Error: The file must use UTF-8 encoding.")
        return

    except OSError as error:
        print("\nResult: REJECTED")
        print(f"File Error: {error}")
        return

    analyze_input(source)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
