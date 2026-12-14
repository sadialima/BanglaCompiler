import io
from contextlib import redirect_stdout

from .tac import (
    TACBinOp, TACCopy, TACPrint,
    TACLabel, TACJump, TACJumpIfFalse,
)


class PythonBackend:
    def __init__(self):
        self.lines = []
        self.indent_level = 0

    def indent(self):
        return "    " * self.indent_level

    def emit(self, line=""):
        self.lines.append(self.indent() + line)

    def generate_from_tac(self, tac):
        self.lines = []
        self.indent_level = 0
        self._generate_block(tac, 0, len(tac))
        return "\n".join(self.lines)

    def _generate_block(self, tac, start, end):
        i = start
        while i < end:
            instr = tac[i]

            if isinstance(instr, TACBinOp):
                self.emit(f"{instr.dest} = {instr.left} {instr.op} {instr.right}")
                i += 1

            elif isinstance(instr, TACCopy):
                self.emit(f"{instr.dest} = {instr.src}")
                i += 1

            elif isinstance(instr, TACPrint):
                self.emit(f"print({instr.src})")
                i += 1

            elif isinstance(instr, TACLabel):
                self.emit(f"# {instr.name}:")
                i += 1

            elif isinstance(instr, TACJump):
                i += 1

            elif isinstance(instr, TACJumpIfFalse):
                cond = instr.cond
                target = instr.target

                end_label_pos = None
                for j in range(i + 1, end):
                    if isinstance(tac[j], TACLabel) and tac[j].name == target:
                        end_label_pos = j
                        break

                is_while = False
                back_edge_pos = None
                start_label_pos = None

                if end_label_pos is not None:
                    for j in range(i + 1, end_label_pos):
                        if isinstance(tac[j], TACJump):
                            for k in range(start, i):
                                if isinstance(tac[k], TACLabel) and tac[k].name == tac[j].target:
                                    is_while = True
                                    back_edge_pos = j
                                    start_label_pos = k
                                    break
                            if is_while:
                                break

                if is_while:
                    self.emit("while True:")
                    self.indent_level += 1
                    self._generate_block(tac, start_label_pos + 1, i)
                    self.emit(f"if not {cond}:")
                    self.indent_level += 1
                    self.emit("break")
                    self.indent_level -= 1
                    self._generate_block(tac, i + 1, back_edge_pos)
                    self.indent_level -= 1
                    i = end_label_pos + 1

                else:
                    then_end = None
                    has_else = False
                    else_start = None
                    final_end_pos = None
                    else_label_pos = end_label_pos

                    if else_label_pos is not None and else_label_pos > i + 1:
                        prev = tac[else_label_pos - 1]
                        if isinstance(prev, TACJump):
                            end_target = prev.target
                            then_end = else_label_pos - 1

                            else_has_code = False
                            for j in range(else_label_pos + 1, end):
                                if isinstance(tac[j], TACLabel) and tac[j].name == end_target:
                                    final_end_pos = j
                                    break
                                if not isinstance(tac[j], (TACLabel, TACJump)):
                                    else_has_code = True

                            if else_has_code:
                                has_else = True
                                else_start = else_label_pos + 1
                            else:
                                has_else = False
                        else:
                            then_end = else_label_pos
                            final_end_pos = else_label_pos

                    if then_end is None:
                        then_end = else_label_pos if else_label_pos is not None else end

                    self.emit(f"if {cond}:")
                    self.indent_level += 1
                    self._generate_block(tac, i + 1, then_end)
                    self.indent_level -= 1

                    if has_else and else_start is not None and final_end_pos is not None:
                        self.emit("else:")
                        self.indent_level += 1
                        self._generate_block(tac, else_start, final_end_pos)
                        self.indent_level -= 1
                        i = final_end_pos + 1
                    else:
                        i = (final_end_pos + 1) if final_end_pos is not None else (
                            else_label_pos + 1 if else_label_pos is not None else end
                        )
            else:
                i += 1

    def execute(self, code):
        namespace = {"__builtins__": {"print": print}}
        captured = io.StringIO()
        with redirect_stdout(captured):
            try:
                exec(code, namespace)
                return True, captured.getvalue().strip()
            except Exception as error:
                return False, f"রানটাইম ত্রুটি: {error}"