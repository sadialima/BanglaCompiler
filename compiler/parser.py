from .tokens import (
    NUMBER, IDENT, STRING_LIT,
    PLUS, MINUS, STAR, SLASH, MOD,
    EQUALS, LPAREN, RPAREN, LBRACE, RBRACE, SEMICOLON, NEWLINE, EOF,
    GT, LT, GE, LE, EQ, NE,
    INT_TYPE, STRING_TYPE, PRINT, IF, ELSE, WHILE,
)
from .ast_nodes import (
    NumberNode, StringNode, VarNode, BinOpNode,
    DeclareNode, AssignNode, PrintNode, IfNode, WhileNode,
)


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.errors = []

    def current(self):
        return self.tokens[self.pos]

    def peek(self, offset=1):
        index = self.pos + offset
        return self.tokens[index] if index < len(self.tokens) else self.tokens[-1]

    def advance(self):
        token = self.current()
        if token.kind != EOF:
            self.pos += 1
        return token

    def expect(self, kind, message=None):
        token = self.current()
        if token.kind != kind:
            msg = message or f"'{kind}' প্রত্যাশিত, পেয়েছি '{token.lexeme}'"
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): {msg}")
            return None
        return self.advance()

    def consume_statement_end(self):
        if self.current().kind == SEMICOLON:
            self.advance()
            if self.current().kind == NEWLINE:
                self.advance()
            return True
        if self.current().kind == NEWLINE:
            self.advance()
            return True
        if self.current().kind in (EOF, RBRACE):
            return True
        token = self.current()
        self.errors.append(
            f"ব্যাকরণ ত্রুটি (লাইন {token.line}): স্টেটমেন্টের শেষে নতুন লাইন বা ';' প্রত্যাশিত"
        )
        self.skip_to_safe()
        return False

    def skip_to_safe(self):
        while self.current().kind not in (NEWLINE, SEMICOLON, RBRACE, EOF):
            self.advance()
        if self.current().kind in (NEWLINE, SEMICOLON):
            self.advance()

    def parse(self):
        statements = []
        while self.current().kind != EOF:
            if self.current().kind in (NEWLINE, SEMICOLON):
                self.advance()
                continue
            start_pos = self.pos
            stmt = self.parse_statement()
            if stmt is not None:
                statements.append(stmt)
            if self.pos == start_pos:
                self.advance()
        return statements

    def parse_statement(self):
        token = self.current()
        if token.kind in (INT_TYPE, STRING_TYPE):
            return self.parse_declaration()
        if token.kind == IDENT:
            return self.parse_assignment()
        if token.kind == PRINT:
            return self.parse_print()
        if token.kind == IF:
            return self.parse_if()
        if token.kind == WHILE:
            return self.parse_while()
        self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): অপ্রত্যাশিত '{token.lexeme}'")
        self.skip_to_safe()
        return None

    def parse_declaration(self):
        type_token = self.advance()
        name_token = self.expect(IDENT, f"ভেরিয়েবলের নাম প্রত্যাশিত, পেয়েছি '{self.current().lexeme}'")
        if not name_token:
            self.skip_to_safe()
            return None
        if not self.expect(EQUALS, "'=' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        expr = self.parse_expression()
        if expr is None:
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {type_token.line}): '=' এর পরে এক্সপ্রেশন প্রত্যাশিত")
            self.skip_to_safe()
            return None
        if not self.consume_statement_end():
            return None
        return DeclareNode(type_token.kind, name_token.lexeme, expr)

    def parse_assignment(self):
        name_token = self.advance()
        if not self.expect(EQUALS, "'=' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        expr = self.parse_expression()
        if expr is None:
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {name_token.line}): '=' এর পরে এক্সপ্রেশন প্রত্যাশিত")
            self.skip_to_safe()
            return None
        if not self.consume_statement_end():
            return None
        return AssignNode(name_token.lexeme, expr)

    def parse_print(self):
        token = self.advance()
        if not self.expect(LPAREN, "'(' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        expr = self.parse_expression()
        if expr is None:
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): লিখ() এর ভিতরে এক্সপ্রেশন প্রত্যাশিত")
            self.skip_to_safe()
            return None
        if not self.expect(RPAREN, "')' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        if not self.consume_statement_end():
            return None
        return PrintNode(expr)

    def parse_if(self):
        token = self.advance()
        if not self.expect(LPAREN, "'(' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        condition = self.parse_expression()
        if condition is None:
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): যদি() এর ভিতরে শর্ত প্রত্যাশিত")
            self.skip_to_safe()
            return None
        if not self.expect(RPAREN, "')' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        then_body = self.parse_block()
        if then_body is None:
            return None
        while self.current().kind == NEWLINE:
            self.advance()
        else_body = None
        if self.current().kind == ELSE:
            self.advance()
            else_body = self.parse_block()
        return IfNode(condition, then_body, else_body)

    def parse_while(self):
        token = self.advance()
        if not self.expect(LPAREN, "'(' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        condition = self.parse_expression()
        if condition is None:
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): যতক্ষণ() এর ভিতরে শর্ত প্রত্যাশিত")
            self.skip_to_safe()
            return None
        if not self.expect(RPAREN, "')' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        body = self.parse_block()
        if body is None:
            return None
        return WhileNode(condition, body)

    def parse_block(self):
        if not self.expect(LBRACE, "'{' প্রত্যাশিত"):
            self.skip_to_safe()
            return None
        statements = []
        while self.current().kind not in (RBRACE, EOF):
            if self.current().kind in (NEWLINE, SEMICOLON):
                self.advance()
                continue
            start_pos = self.pos
            stmt = self.parse_statement()
            if stmt is not None:
                statements.append(stmt)
            if self.pos == start_pos:
                self.skip_to_safe()
        if self.current().kind == EOF:
            token = self.current()
            self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {token.line}): '}}' প্রত্যাশিত, কিন্তু ফাইল শেষ হয়েছে")
            return statements
        self.advance()
        return statements

    def parse_expression(self):
        return self.parse_comparison()

    def parse_comparison(self):
        left = self.parse_add_sub()
        if left is None:
            return None
        while self.current().kind in (GT, LT, GE, LE, EQ, NE):
            op = self.advance().lexeme
            right = self.parse_add_sub()
            if right is None:
                self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {self.current().line}): তুলনার ডান পাশে এক্সপ্রেশন প্রত্যাশিত")
                return None
            left = BinOpNode(left, op, right)
        return left

    def parse_add_sub(self):
        left = self.parse_mul_div()
        if left is None:
            return None
        while self.current().kind in (PLUS, MINUS):
            op = self.advance().lexeme
            right = self.parse_mul_div()
            if right is None:
                self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {self.current().line}): অপারেটরের পরে এক্সপ্রেশন প্রত্যাশিত")
                return None
            left = BinOpNode(left, op, right)
        return left

    def parse_mul_div(self):
        left = self.parse_factor()
        if left is None:
            return None
        while self.current().kind in (STAR, SLASH, MOD):
            op = self.advance().lexeme
            right = self.parse_factor()
            if right is None:
                self.errors.append(f"ব্যাকরণ ত্রুটি (লাইন {self.current().line}): অপারেটরের পরে এক্সপ্রেশন প্রত্যাশিত")
                return None
            left = BinOpNode(left, op, right)
        return left

    def parse_factor(self):
        token = self.current()
        if token.kind == NUMBER:
            self.advance()
            return NumberNode(token.lexeme)
        if token.kind == STRING_LIT:
            self.advance()
            return StringNode(token.lexeme)
        if token.kind == IDENT:
            self.advance()
            return VarNode(token.lexeme)
        if token.kind == LPAREN:
            self.advance()
            expr = self.parse_expression()
            if expr is None:
                return None
            if not self.expect(RPAREN, "')' প্রত্যাশিত"):
                return None
            return expr
        return None

    def has_errors(self):
        return bool(self.errors)