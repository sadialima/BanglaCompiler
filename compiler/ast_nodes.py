class ASTNode:
    pass


class NumberNode(ASTNode):
    def __init__(self, value):
        self.value = int(value)
        self.type = None

    def __repr__(self):
        return f"NumberNode({self.value})"


class StringNode(ASTNode):
    def __init__(self, value):
        self.value = value
        self.type = None

    def __repr__(self):
        return f"StringNode({self.value!r})"


class VarNode(ASTNode):
    def __init__(self, name):
        self.name = name
        self.type = None

    def __repr__(self):
        return f"VarNode({self.name})"


class BinOpNode(ASTNode):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right
        self.type = None

    def __repr__(self):
        return f"BinOpNode({self.left}, {self.op!r}, {self.right})"


class DeclareNode(ASTNode):
    def __init__(self, var_type, name, expr):
        self.var_type = var_type
        self.name = name
        self.expr = expr

    def __repr__(self):
        return f"DeclareNode({self.var_type}, {self.name}, {self.expr})"


class AssignNode(ASTNode):
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr

    def __repr__(self):
        return f"AssignNode({self.name}, {self.expr})"


class PrintNode(ASTNode):
    def __init__(self, expr):
        self.expr = expr

    def __repr__(self):
        return f"PrintNode({self.expr})"


class IfNode(ASTNode):
    def __init__(self, condition, then_body, else_body=None):
        self.condition = condition
        self.then_body = then_body
        self.else_body = else_body

    def __repr__(self):
        return f"IfNode({self.condition}, {self.then_body}, {self.else_body})"


class WhileNode(ASTNode):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

    def __repr__(self):
        return f"WhileNode({self.condition}, {self.body})"