from .tokens import (
    Token, NUMBER, IDENT, STRING_LIT,
    PLUS, MINUS, STAR, SLASH, MOD,
    EQUALS, LPAREN, RPAREN, LBRACE, RBRACE, SEMICOLON, NEWLINE, EOF,
    GT, LT, GE, LE, EQ, NE,
    INT_TYPE, STRING_TYPE, PRINT, IF, ELSE, WHILE,
)


class Lexer:
    BANGLA_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")

    KEYWORDS = {
        "সংখ্যা": INT_TYPE,
        "শব্দ": STRING_TYPE,
        "লিখ": PRINT,
        "যদি": IF,
        "নাহলে": ELSE,
        "যতক্ষণ": WHILE,
    }

    def __init__(self, source):
        self.source = source
        self.pos = 0
        self.line = 1
        self.tokens = []
        self.errors = []

    def current_char(self):
        return self.source[self.pos] if self.pos < len(self.source) else ""

    def peek(self):
        return self.source[self.pos + 1] if self.pos + 1 < len(self.source) else ""

    def advance(self):
        ch = self.current_char()
        if ch:
            self.pos += 1
            if ch == "\n":
                self.line += 1
        return ch

    def error(self, message, line=None):
        self.errors.append(f"লেক্সার ত্রুটি (লাইন {line or self.line}): {message}")

    def read_number(self):
        start_line = self.line
        value = []
        while self.current_char() and (
            self.current_char().isdigit() or self.current_char() in "০১২৩৪৫৬৭৮৯"
        ):
            value.append(self.advance())
        return Token(NUMBER, "".join(value).translate(self.BANGLA_DIGITS), start_line)

    def read_string(self):
        start_line = self.line
        self.advance()
        value = []
        while self.current_char():
            ch = self.current_char()
            if ch == '"':
                self.advance()
                return Token(STRING_LIT, "".join(value), start_line)
            if ch == "\n":
                self.error("অসমাপ্ত স্ট্রিং - একই লাইনে শেষ উদ্ধৃতি পাওয়া যায়নি", start_line)
                return Token(STRING_LIT, "".join(value), start_line)
            if ch == "\\" and self.peek():
                self.advance()
                escaped = self.advance()
                escapes = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}
                value.append(escapes.get(escaped, escaped))
            else:
                value.append(self.advance())
        self.error("অসমাপ্ত স্ট্রিং - শেষ উদ্ধৃতি পাওয়া যায়নি", start_line)
        return Token(STRING_LIT, "".join(value), start_line)

    def read_identifier(self):
        start_line = self.line
        word = []
        while self.current_char():
            ch = self.current_char()
            if ch.isalnum() or ch == "_" or "\u0980" <= ch <= "\u09FF":
                word.append(self.advance())
            else:
                break
        text = "".join(word)
        kind = self.KEYWORDS.get(text, IDENT)
        return Token(kind, text, start_line)

    def tokenize(self):
        while self.pos < len(self.source):
            ch = self.current_char()
            if ch in " \t\r":
                self.advance()
            elif ch == "\n":
                self.tokens.append(Token(NEWLINE, "\\n", self.line))
                self.advance()
            elif ch == "/" and self.peek() == "/":
                while self.current_char() and self.current_char() != "\n":
                    self.advance()
            elif ch == '"':
                self.tokens.append(self.read_string())
            elif ch == ">":
                line = self.line
                self.advance()
                if self.current_char() == "=":
                    self.advance()
                    self.tokens.append(Token(GE, ">=", line))
                else:
                    self.tokens.append(Token(GT, ">", line))
            elif ch == "<":
                line = self.line
                self.advance()
                if self.current_char() == "=":
                    self.advance()
                    self.tokens.append(Token(LE, "<=", line))
                else:
                    self.tokens.append(Token(LT, "<", line))
            elif ch == "=":
                line = self.line
                self.advance()
                if self.current_char() == "=":
                    self.advance()
                    self.tokens.append(Token(EQ, "==", line))
                else:
                    self.tokens.append(Token(EQUALS, "=", line))
            elif ch == "!":
                line = self.line
                self.advance()
                if self.current_char() == "=":
                    self.advance()
                    self.tokens.append(Token(NE, "!=", line))
                else:
                    self.error("'!' একা ব্যবহার করা যায় না; '!=' প্রত্যাশিত", line)
            elif ch in "+-*/%(){};":
                kind_map = {
                    "+": PLUS, "-": MINUS, "*": STAR, "/": SLASH, "%": MOD,
                    "(": LPAREN, ")": RPAREN, "{": LBRACE, "}": RBRACE,
                    ";": SEMICOLON,
                }
                line = self.line
                self.advance()
                self.tokens.append(Token(kind_map[ch], ch, line))
            elif ch.isdigit() or ch in "০১২৩৪৫৬৭৮৯":
                self.tokens.append(self.read_number())
            elif ch.isalpha() or ch == "_" or "\u0980" <= ch <= "\u09FF":
                self.tokens.append(self.read_identifier())
            else:
                self.error(f"অজানা অক্ষর '{ch}'")
                self.advance()
        self.tokens.append(Token(EOF, "", self.line))
        return self.tokens

    def has_errors(self):
        return bool(self.errors)