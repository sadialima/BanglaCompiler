from .tokens import INT_TYPE, STRING_TYPE
from .ast_nodes import (
    NumberNode, StringNode, VarNode, BinOpNode,
    DeclareNode, AssignNode, PrintNode, IfNode, WhileNode,
)
from .symbol_table import SymbolTable


class SemanticAnalyzer:
    TYPE_NAMES = {INT_TYPE: "সংখ্যা", STRING_TYPE: "শব্দ"}

    def __init__(self):
        self.table = SymbolTable()
        self.errors = []

    def add_error(self, message):
        if message not in self.errors:
            self.errors.append(message)

    def analyse(self, statements):
        for stmt in statements:
            self.check_stmt(stmt)

    def check_stmt(self, node):
        if isinstance(node, DeclareNode):
            self.check_declare(node)
        elif isinstance(node, AssignNode):
            self.check_assign(node)
        elif isinstance(node, PrintNode):
            self.check_expr(node.expr)
        elif isinstance(node, IfNode):
            self.check_if(node)
        elif isinstance(node, WhileNode):
            self.check_while(node)

    def check_declare(self, node):
        if self.table.is_defined(node.name):
            self.add_error(f"ভেরিয়েবল '{node.name}' ইতিমধ্যে ঘোষণা করা হয়েছে")
            return
        expr_type = self.check_expr(node.expr)
        if expr_type is not None and expr_type != node.var_type:
            self.add_error(
                f"টাইপ মিসম্যাচ: '{node.name}' এর জন্য "
                f"'{self.TYPE_NAMES.get(expr_type, expr_type)}' পাওয়া গেছে, "
                f"কিন্তু '{self.TYPE_NAMES.get(node.var_type, node.var_type)}' প্রত্যাশিত"
            )
        else:
            self.table.define(node.name, node.var_type)

    def check_assign(self, node):
        info = self.table.lookup(node.name)
        if info is None:
            self.add_error(f"ভেরিয়েবল '{node.name}' ঘোষণা করা হয়নি")
            self.check_expr(node.expr)
            return
        expr_type = self.check_expr(node.expr)
        if expr_type is not None and expr_type != info["type"]:
            self.add_error(
                f"টাইপ মিসম্যাচ: '{node.name}' এর জন্য "
                f"'{self.TYPE_NAMES.get(expr_type, expr_type)}' দেওয়া হয়েছে, "
                f"কিন্তু '{self.TYPE_NAMES.get(info['type'], info['type'])}' প্রত্যাশিত"
            )

    def check_if(self, node):
        cond_type = self.check_expr(node.condition)
        if cond_type is not None and cond_type != INT_TYPE:
            self.add_error("যদি-এর শর্তে সংখ্যা বা সংখ্যার তুলনা প্রত্যাশিত")
        for stmt in node.then_body:
            self.check_stmt(stmt)
        if node.else_body is not None:
            for stmt in node.else_body:
                self.check_stmt(stmt)

    def check_while(self, node):
        cond_type = self.check_expr(node.condition)
        if cond_type is not None and cond_type != INT_TYPE:
            self.add_error("যতক্ষণ-এর শর্তে সংখ্যা বা সংখ্যার তুলনা প্রত্যাশিত")
        for stmt in node.body:
            self.check_stmt(stmt)

    def check_expr(self, node):
        if isinstance(node, NumberNode):
            node.type = INT_TYPE
            return INT_TYPE
        if isinstance(node, StringNode):
            node.type = STRING_TYPE
            return STRING_TYPE
        if isinstance(node, VarNode):
            info = self.table.lookup(node.name)
            if info is None:
                self.add_error(f"ভেরিয়েবল '{node.name}' ঘোষণা করা হয়নি")
                return None
            node.type = info["type"]
            return info["type"]
        if isinstance(node, BinOpNode):
            left_type = self.check_expr(node.left)
            right_type = self.check_expr(node.right)
            if left_type is None or right_type is None:
                return None
            if node.op in ("+", "-", "*", "/", "%"):
                if node.op == "+" and left_type == STRING_TYPE and right_type == STRING_TYPE:
                    node.type = STRING_TYPE
                    return STRING_TYPE
                if left_type == INT_TYPE and right_type == INT_TYPE:
                    node.type = INT_TYPE
                    return INT_TYPE
                self.add_error(f"অপারেটর '{node.op}' ব্যবহার করতে একই ধরনের বৈধ মান প্রয়োজন")
                return None
            if node.op in (">", "<", ">=", "<="):
                if left_type == INT_TYPE and right_type == INT_TYPE:
                    node.type = INT_TYPE
                    return INT_TYPE
                self.add_error(f"তুলনা অপারেটর '{node.op}' শুধুমাত্র সংখ্যার জন্য ব্যবহার করা যাবে")
                return None
            if node.op in ("==", "!="):
                if left_type == right_type:
                    node.type = INT_TYPE
                    return INT_TYPE
                self.add_error(f"'{node.op}' দিয়ে একই ধরনের মান তুলনা করতে হবে")
                return None
        self.add_error("অজানা এক্সপ্রেশন পাওয়া গেছে")
        return None