NUMBER = "NUMBER"
IDENT = "IDENT"
STRING_LIT = "STRING_LIT"

PLUS = "PLUS"
MINUS = "MINUS"
STAR = "STAR"
SLASH = "SLASH"
MOD = "MOD"

EQUALS = "EQUALS"
LPAREN = "LPAREN"
RPAREN = "RPAREN"
LBRACE = "LBRACE"
RBRACE = "RBRACE"
SEMICOLON = "SEMICOLON"
NEWLINE = "NEWLINE"
EOF = "EOF"

GT = "GT"
LT = "LT"
GE = "GE"
LE = "LE"
EQ = "EQ"
NE = "NE"

INT_TYPE = "INT_TYPE"
STRING_TYPE = "STRING_TYPE"

PRINT = "PRINT"
IF = "IF"
ELSE = "ELSE"
WHILE = "WHILE"


class Token:
    def __init__(self, kind, lexeme, line):
        self.kind = kind
        self.lexeme = lexeme
        self.line = line

    def __repr__(self):
        return f"Token({self.kind}, {self.lexeme!r}, line={self.line})"