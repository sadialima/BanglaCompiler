from .tokens import INT_TYPE
from .ast_nodes import (
    NumberNode, StringNode, VarNode, BinOpNode,
    DeclareNode, AssignNode, PrintNode, IfNode, WhileNode,
)


def pretty_print_ast(node, indent=0, output_lines=None):
    if output_lines is None:
        output_lines = []
    prefix = "  " * indent

    if isinstance(node, NumberNode):
        output_lines.append(f"{prefix}Number: {node.value}")
    elif isinstance(node, StringNode):
        output_lines.append(f"{prefix}String: {node.value!r}")
    elif isinstance(node, VarNode):
        output_lines.append(f"{prefix}Var: {node.name}")
    elif isinstance(node, BinOpNode):
        output_lines.append(f"{prefix}BinOp: '{node.op}'")
        pretty_print_ast(node.left, indent + 1, output_lines)
        pretty_print_ast(node.right, indent + 1, output_lines)
    elif isinstance(node, DeclareNode):
        type_name = "INT" if node.var_type == INT_TYPE else "STRING"
        output_lines.append(f"{prefix}Declare: {type_name} {node.name} =")
        pretty_print_ast(node.expr, indent + 1, output_lines)
    elif isinstance(node, AssignNode):
        output_lines.append(f"{prefix}Assign: {node.name} =")
        pretty_print_ast(node.expr, indent + 1, output_lines)
    elif isinstance(node, PrintNode):
        output_lines.append(f"{prefix}Print:")
        pretty_print_ast(node.expr, indent + 1, output_lines)
    elif isinstance(node, IfNode):
        output_lines.append(f"{prefix}If:")
        output_lines.append(f"{prefix}  Condition:")
        pretty_print_ast(node.condition, indent + 2, output_lines)
        output_lines.append(f"{prefix}  Then:")
        for stmt in node.then_body:
            pretty_print_ast(stmt, indent + 2, output_lines)
        if node.else_body:
            output_lines.append(f"{prefix}  Else:")
            for stmt in node.else_body:
                pretty_print_ast(stmt, indent + 2, output_lines)
    elif isinstance(node, WhileNode):
        output_lines.append(f"{prefix}While:")
        output_lines.append(f"{prefix}  Condition:")
        pretty_print_ast(node.condition, indent + 2, output_lines)
        output_lines.append(f"{prefix}  Body:")
        for stmt in node.body:
            pretty_print_ast(stmt, indent + 2, output_lines)
    return output_lines


def format_ast_pretty(ast_list):
    if not ast_list:
        return "(empty)"
    output_lines = []
    for i, stmt in enumerate(ast_list):
        if i > 0:
            output_lines.append("")
        output_lines.append(f"Statement {i}:")
        pretty_print_ast(stmt, 1, output_lines)
    return "\n".join(output_lines)