class SymbolTable:
    def __init__(self):
        self.symbols = {}

    def define(self, name, var_type):
        self.symbols[name] = {"type": var_type}

    def lookup(self, name):
        return self.symbols.get(name)

    def is_defined(self, name):
        return name in self.symbols