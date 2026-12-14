class TACInstr:
    pass


class TACBinOp(TACInstr):
    def __init__(self, dest, left, op, right):
        self.dest = dest
        self.left = left
        self.op = op
        self.right = right

    def __str__(self):
        return f"{self.dest} = {self.left} {self.op} {self.right}"


class TACCopy(TACInstr):
    def __init__(self, dest, src):
        self.dest = dest
        self.src = src

    def __str__(self):
        return f"{self.dest} = {self.src}"


class TACPrint(TACInstr):
    def __init__(self, src):
        self.src = src

    def __str__(self):
        return f"print {self.src}"


class TACLabel(TACInstr):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"LABEL {self.name}"


class TACJump(TACInstr):
    def __init__(self, target):
        self.target = target

    def __str__(self):
        return f"GOTO {self.target}"


class TACJumpIfFalse(TACInstr):
    def __init__(self, cond, target):
        self.cond = cond
        self.target = target

    def __str__(self):
        return f"IF_FALSE {self.cond} GOTO {self.target}"