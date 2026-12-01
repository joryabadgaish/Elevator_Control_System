"""Student 2 local parser checks. Run AFTER generating Python ANTLR files.

This is a development test; Student 3 owns the final main.py integration.
Run: python test_parser_student2.py
"""

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from generated.ElevatorLexer import ElevatorLexer
from generated.ElevatorParser import ElevatorParser


class CollectErrors(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"line {line}:{column}: {msg}")


def parse_trip(source):
    lexer = ElevatorLexer(InputStream(source))
    lex_errors = CollectErrors()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lex_errors)

    tokens = CommonTokenStream(lexer)
    tokens.fill()  # Tokenize the ENTIRE input; lexical errors cannot be missed.
    if lex_errors.errors:
        return False, "lexical", lex_errors.errors, None

    parser = ElevatorParser(tokens)
    parse_errors = CollectErrors()
    parser.removeErrorListeners()
    parser.addErrorListener(parse_errors)
    tree = parser.trip()  # The grammar's trip rule ends in EOF.

    if parse_errors.errors or parser.getNumberOfSyntaxErrors():
        return False, "syntax", parse_errors.errors, None

    return True, "accepted", [], tree.toStringTree(recog=parser)


TEST_CASES = [
    # Eight accepted cases from the team implementation plan
    ("one destination", "c o s2 v d m a o x", True),
    ("two destinations", "c o s1 s3 v d m a o v d m a o x", True),
    ("door obstruction", "c o s1 b o v d m a o x", True),
    ("repeated obstruction", "c o s2 b o b o v d m a o x", True),
    ("emergency stop", "c o s3 v d m t z m a o x", True),
    ("repeated emergency", "c o s2 v d m t z m t z m a o x", True),
    ("second floor after obstruction", "c o s1 b o s3 v d m a o v d m a o x", True),
    ("obstruction & emergency on second leg", "c o s1 s3 v d m a o b o v d m t z m a o x", True),
    # Nine rejected cases from the team implementation plan
    ("same floor selected twice", "c o s1 s1 v d m a o x", False),
    ("three floors selected", "c o s1 s2 s3 v d m a o x", False),
    ("moving before door closes", "c o s2 m a o x", False),
    ("moving without reset", "c o s2 v d m t m a o x", False),
    ("exit before second destination", "c o s1 s3 v d m a o x", False),
    ("unknown character", "c o s2 k v d m a o x", False),
    ("incomplete trip", "c o s2 v d m", False),
    ("empty input", "", False),
    ("trailing character", "c o s2 v d m a o x c", False),
]


def main():
    passed = 0
    for name, source, expected in TEST_CASES:
        accepted, error_type, errors, tree = parse_trip(source)
        ok = accepted == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} | {name}: {'ACCEPT' if accepted else 'REJECT'}")
        if errors:
            print("   ", "; ".join(errors))
        if tree and name == "one destination":
            print("    Parse tree:", tree)

    print(f"\nResults: {passed}/{len(TEST_CASES)}")
    if passed != len(TEST_CASES):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
