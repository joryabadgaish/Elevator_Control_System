from antlr4 import InputStream, CommonTokenStream, Token
from generated.ElevatorLexer import ElevatorLexer

test_cases = {
    "Normal trip": "c o s2 v d m a o x",
    "Two destinations": "c o s1 s3 v d m a o v d m a o x",
    "Door obstruction": "c o s1 b o v d m a o x",
    "Emergency stop": "c o s3 v d m t z m a o x",
    "Repeated obstruction": "c o s2 b o b o v d m a o x",
    "Repeated emergency": "c o s1 v d m t z m t z m a o x",
    "Invalid character": "c o s2 k v d m a o x"
}

for name, input_text in test_cases.items():
    print("\nTest:", name)
    print("Input:", input_text)
    print("Generated Tokens:")

    lexer = ElevatorLexer(InputStream(input_text))
    tokens = CommonTokenStream(lexer)
    tokens.fill()

    for token in tokens.tokens:
        if token.type != Token.EOF:
            print(token.text, "->", lexer.symbolicNames[token.type])

    print("-" * 40)