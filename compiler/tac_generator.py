from .ast_nodes import DeclareNode, AssignNode, PrintNode, IfNode, WhileNode, NumberNode, StringNode, VarNode, BinOpNode
from .tac import TACBinOp, TACCopy, TACPrint, TACLabel, TACJump, TACJumpIfFalse


class TACGenerator:
    def __init__(self):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0

    def new_temp(self):
        name = f"t{self.temp_count}"
        self.temp_count += 1
        return name

    def new_label(self):
        name = f"L{self.label_count}"
        self.label_count += 1
        return name

    def emit(self, instr):
        self.instructions.append(instr)

    def generate(self, statements):
        self.instructions = []
        self.temp_count = 0
        self.label_count = 0
        for stmt in statements:
            self.gen_stmt(stmt)
        return self.instructions

    def gen_stmt(self, node):
        if isinstance(node, (DeclareNode, AssignNode)):
            result = self.gen_expr(node.expr)
            self.emit(TACCopy(node.name, result))
        elif isinstance(node, PrintNode):
            self.emit(TACPrint(self.gen_expr(node.expr)))
        elif isinstance(node, IfNode):
            self.gen_if(node)
        elif isinstance(node, WhileNode):
            self.gen_while(node)

    def gen_expr(self, node):
        if isinstance(node, NumberNode):
            return str(node.value)
        if isinstance(node, StringNode):
            return repr(node.value)
        if isinstance(node, VarNode):
            return node.name
        if isinstance(node, BinOpNode):
            left = self.gen_expr(node.left)
            right = self.gen_expr(node.right)
            dest = self.new_temp()
            self.emit(TACBinOp(dest, left, node.op, right))
            return dest
        return None

    def gen_if(self, node):
        else_label = self.new_label()
        end_label = self.new_label()
        cond = self.gen_expr(node.condition)
        self.emit(TACJumpIfFalse(cond, else_label))
        for stmt in node.then_body:
            self.gen_stmt(stmt)
        self.emit(TACJump(end_label))
        self.emit(TACLabel(else_label))
        if node.else_body:
            for stmt in node.else_body:
                self.gen_stmt(stmt)
        self.emit(TACLabel(end_label))

    def gen_while(self, node):
        start_label = self.new_label()
        end_label = self.new_label()
        self.emit(TACLabel(start_label))
        cond = self.gen_expr(node.condition)
        self.emit(TACJumpIfFalse(cond, end_label))
        for stmt in node.body:
            self.gen_stmt(stmt)
        self.emit(TACJump(start_label))
        self.emit(TACLabel(end_label))