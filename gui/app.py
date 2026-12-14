
import tkinter as tk
from tkinter import ttk
import os

from compiler import (
    Lexer,
    Parser,
    SemanticAnalyzer,
    TACGenerator,
    PythonBackend,
    format_ast_pretty
)
from compiler.tokens import INT_TYPE


class BanglaScriptGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("বাংলা কম্পাইলার ✨")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        # Vibrant pastel color palette
        self.bg = "#FFF0F7"
        self.panel = "#FFFFFF"
        self.text_bg = "#FFFAFE"
        self.accent = "#A78BFA"
        self.accent_dark = "#8B5CF6"
        self.border = "#E9D5F5"
        self.muted = "#88758F"

        self.pink = "#FFB3D9"
        self.pink_dark = "#F995C9"
        self.blue = "#A5D8FF"
        self.blue_dark = "#83C5F4"
        self.mint = "#A8E6CF"
        self.peach = "#FFD1A9"
        self.heading = "#7041A6"
        self.text_color = "#44324F"

        self.root.configure(bg=self.bg)

        # Store compiler data
        self.last_tokens = []
        self.last_ast = []
        self.last_tac = []
        self.last_symbols = {}
        self.last_python = ""
        self.last_source = ""
        self.show_output = True

        self.build_ui()

    def build_ui(self):
        # Notebook styling
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TNotebook",
            background=self.panel,
            borderwidth=0
        )
        style.configure(
            "TNotebook.Tab",
            background="#F3E8FF",
            foreground=self.heading,
            padding=(14, 8),
            font=("Segoe UI", 9, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", self.accent)],
            foreground=[("selected", "white")]
        )

        # Header
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=28, pady=(22, 12))

        tk.Label(
            header,
            text="🌸 বাংলা কম্পাইলার",
            font=("Segoe UI", 26, "bold"),
            bg=self.bg,
            fg=self.heading
        ).pack(anchor="w")

        tk.Label(
            header,
            text="বাংলা কোড লিখুন, কম্পাইল করুন এবং আউটপুট দেখুন।",
            font=("Segoe UI", 10),
            bg=self.bg,
            fg=self.muted
        ).pack(anchor="w")

        # Main Content
        content = tk.Frame(self.root, bg=self.bg)
        content.pack(fill="both", expand=True, padx=28, pady=8)

        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=3)
        content.rowconfigure(1, weight=1)

        # Section Labels
        tk.Label(
            content,
            text="✏️ SOURCE CODE",
            font=("Segoe UI", 10, "bold"),
            bg=self.bg,
            fg=self.heading
        ).grid(row=0, column=0, sticky="w", pady=(0, 7))

        self.flip_btn = tk.Button(
            content,
            text="📊 বিস্তারিত দেখুন",
            command=self.flip_view,
            font=("Segoe UI", 9, "bold"),
            bg=self.blue,
            fg=self.text_color,
            activebackground=self.blue_dark,
            relief="flat",
            padx=14,
            pady=7,
            cursor="hand2",
            bd=0
        )
        self.flip_btn.grid(
            row=0, column=1, sticky="e", pady=(0, 7)
        )

        # Source Editor
        source_frame = tk.Frame(
            content,
            bg=self.panel,
            highlightbackground=self.border,
            highlightthickness=2
        )
        source_frame.grid(
            row=1, column=0, sticky="nsew", padx=(0, 7)
        )

        self.editor = tk.Text(
            source_frame,
            wrap="none",
            undo=True,
            font=("Consolas", 12),
            bg=self.text_bg,
            fg=self.text_color,
            insertbackground=self.heading,
            selectbackground="#E9D5FF",
            selectforeground=self.text_color,
            relief="flat",
            padx=14,
            pady=14
        )
        self.editor.pack(fill="both", expand=True)

        self.editor.insert(
            "1.0", "✏️ এখানে আপনার কোড লিখুন..."
        )
        self.editor.bind("<FocusIn>", self.on_focus_in)
        self.editor.bind("<FocusOut>", self.on_focus_out)
        self.editor.bind("<Key>", self.on_key_press)
        self.placeholder_active = True

        # Right Frame
        self.right_frame = tk.Frame(
            content,
            bg=self.panel,
            highlightbackground=self.border,
            highlightthickness=2
        )
        self.right_frame.grid(
            row=1, column=1, sticky="nsew", padx=(7, 0)
        )
        self.right_frame.grid_propagate(False)
        self.right_frame.columnconfigure(0, weight=1)
        self.right_frame.rowconfigure(0, weight=1)

        # Output View
        self.output_view = tk.Frame(
            self.right_frame, bg=self.panel
        )
        self.output_view.grid(
            row=0, column=0, sticky="nsew"
        )

        self.output_label = tk.Label(
            self.output_view,
            text="✨ OUTPUT",
            font=("Segoe UI", 10, "bold"),
            bg=self.panel,
            fg=self.heading
        )
        self.output_label.pack(
            anchor="w", padx=14, pady=(10, 5)
        )

        self.output = tk.Text(
            self.output_view,
            wrap="word",
            state="disabled",
            font=("Consolas", 12),
            bg=self.text_bg,
            fg=self.text_color,
            relief="flat",
            padx=14,
            pady=14
        )
        self.output.pack(
            fill="both", expand=True, padx=10, pady=(0, 10)
        )

        # Details View
        self.details_view = tk.Frame(
            self.right_frame, bg=self.panel
        )
        self.details_view.grid(
            row=0, column=0, sticky="nsew"
        )
        self.details_view.grid_remove()

        self.details_label = tk.Label(
            self.details_view,
            text="📚 COMPILER DETAILS",
            font=("Segoe UI", 10, "bold"),
            bg=self.panel,
            fg=self.heading
        )
        self.details_label.pack(
            anchor="w", padx=14, pady=(10, 5)
        )

        # Notebook
        self.notebook = ttk.Notebook(self.details_view)
        self.notebook.pack(
            fill="both", expand=True, padx=10, pady=(0, 10)
        )

        # Tokens Tab
        tab_tokens = tk.Frame(
            self.notebook, bg=self.panel
        )
        self.notebook.add(tab_tokens, text="📜 টোকেন")

        self.tokens_display = self.create_display(tab_tokens)

        # AST Tab
        tab_ast = tk.Frame(
            self.notebook, bg=self.panel
        )
        self.notebook.add(tab_ast, text="🌳 AST")

        self.ast_display = self.create_display(tab_ast)

        # Symbol Table Tab
        tab_symbols = tk.Frame(
            self.notebook, bg=self.panel
        )
        self.notebook.add(tab_symbols, text="📊 সিম্বল টেবিল")

        self.symbols_display = self.create_display(tab_symbols)

        # TAC Tab
        tab_tac = tk.Frame(
            self.notebook, bg=self.panel
        )
        self.notebook.add(tab_tac, text="⚙️ TAC")

        self.tac_display = self.create_display(tab_tac)

        # Python Tab
        tab_python = tk.Frame(
            self.notebook, bg=self.panel
        )
        self.notebook.add(tab_python, text="🐍 Python")

        self.python_display = self.create_display(tab_python)

        # Controls
        controls = tk.Frame(self.root, bg=self.bg)
        controls.pack(
            fill="x", padx=28, pady=(12, 10)
        )

        self.compile_btn = tk.Button(
            controls,
            text="▶ কম্পাইল ও রান",
            command=self.compile,
            font=("Segoe UI", 10, "bold"),
            bg=self.accent,
            fg="white",
            activebackground=self.accent_dark,
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=11,
            cursor="hand2",
            bd=0
        )
        self.compile_btn.pack(side="left")

        self.clear_btn = tk.Button(
            controls,
            text="🗑 মুছুন",
            command=self.clear,
            font=("Segoe UI", 10, "bold"),
            bg=self.pink,
            fg=self.text_color,
            activebackground=self.pink_dark,
            relief="flat",
            padx=20,
            pady=11,
            cursor="hand2",
            bd=0
        )
        self.clear_btn.pack(side="left", padx=10)

        self.status = tk.Label(
            controls,
            text="● প্রস্তুত",
            font=("Segoe UI", 10, "bold"),
            bg=self.bg,
            fg=self.muted
        )
        self.status.pack(side="right")

    def create_display(self, parent):
        widget = tk.Text(
            parent,
            wrap="word",
            font=("Consolas", 10),
            bg=self.text_bg,
            fg=self.text_color,
            relief="flat",
            padx=12,
            pady=12,
            state="disabled"
        )
        widget.pack(fill="both", expand=True)
        return widget

    def to_bangla_number(self, text):
        bangla_digits = {
            '0': '০', '1': '১', '2': '২',
            '3': '৩', '4': '৪', '5': '৫',
            '6': '৬', '7': '৭', '8': '৮',
            '9': '৯'
        }
        return ''.join(
            bangla_digits.get(ch, ch) for ch in text
        )

    def flip_view(self):
        self.show_output = not self.show_output

        if self.show_output:
            self.output_view.grid()
            self.details_view.grid_remove()
            self.flip_btn.config(
                text="📊 বিস্তারিত দেখুন"
            )
        else:
            self.output_view.grid_remove()
            self.details_view.grid()
            self.flip_btn.config(
                text="📝 আউটপুট দেখুন"
            )
            self.update_details()

    def on_focus_in(self, event):
        if self.placeholder_active:
            self.editor.delete("1.0", tk.END)
            self.placeholder_active = False

    def on_focus_out(self, event):
        if not self.editor.get("1.0", tk.END).strip():
            self.editor.delete("1.0", tk.END)
            self.editor.insert(
                "1.0", "✏️ এখানে আপনার কোড লিখুন..."
            )
            self.placeholder_active = True

    def on_key_press(self, event):
        if self.placeholder_active:
            self.editor.delete("1.0", tk.END)
            self.placeholder_active = False

    def set_output(self, text):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert(
            "1.0", self.to_bangla_number(text)
        )
        self.output.configure(state="disabled")

    def update_details(self):
        if not self.last_source:
            empty = "কোনো কোড কম্পাইল করা হয়নি।"
            self.set_details(
                empty, empty, empty, empty, empty
            )
            return

        # Tokens
        tokens_text = (
            f"মোট টোকেন: {len(self.last_tokens)}\n\n"
        )

        for i, token in enumerate(self.last_tokens):
            tokens_text += f"{i:>3}: {token}\n"

        # AST
        ast_text = format_ast_pretty(self.last_ast)

        # Symbol Table
        symbols_text = ""

        if self.last_symbols:
            max_len = max(
                len(name) for name in self.last_symbols
            )

            symbols_text += (
                f"{'Variable':<{max_len + 2}}  Type\n"
            )
            symbols_text += "-" * (max_len + 15) + "\n"

            for name, info in self.last_symbols.items():
                type_name = (
                    "সংখ্যা"
                    if info["type"] == INT_TYPE
                    else "শব্দ"
                )
                symbols_text += (
                    f"{name:<{max_len + 2}}  {type_name}\n"
                )
        else:
            symbols_text = "(empty)"

        # TAC
        tac_text = ""

        if self.last_tac:
            for i, instr in enumerate(self.last_tac):
                tac_text += f"{i:>3}: {instr}\n"
        else:
            tac_text = "(কোনো TAC তৈরি হয়নি)"

        # Generated Python
        python_text = (
            self.last_python
            if self.last_python
            else "(কোনো Python কোড তৈরি হয়নি)"
        )

        self.set_details(
            tokens_text,
            ast_text,
            symbols_text,
            tac_text,
            python_text
        )

    def set_details(
        self,
        tokens_text,
        ast_text,
        symbols_text,
        tac_text,
        python_text
    ):
        displays = [
            (self.tokens_display, tokens_text),
            (self.ast_display, ast_text),
            (self.symbols_display, symbols_text),
            (self.tac_display, tac_text),
            (self.python_display, python_text)
        ]

        for widget, text in displays:
            widget.configure(state="normal")
            widget.delete("1.0", "end")
            widget.insert("1.0", text)
            widget.configure(state="disabled")

    def compile(self):
        source = self.editor.get("1.0", "end-1c")

        if not source.strip() or self.placeholder_active:
            self.set_output("কোনো কোড দেওয়া হয়নি।")
            self.status.config(
                text="✗ কোড নেই",
                fg="#E66B91"
            )
            self.last_source = ""
            return

        self.last_source = source

        try:
            # 1. Lexical Analysis
            lexer = Lexer(source)
            tokens = lexer.tokenize()
            self.last_tokens = tokens

            if lexer.has_errors():
                self.set_output("\n".join(lexer.errors))
                self.status.config(
                    text="✗ লেক্সার ত্রুটি",
                    fg="#E66B91"
                )
                return

            # 2. Syntax Analysis
            parser = Parser(tokens)
            ast = parser.parse()
            self.last_ast = ast

            if parser.has_errors():
                self.set_output("\n".join(parser.errors))
                self.status.config(
                    text="✗ পার্সার ত্রুটি",
                    fg="#E66B91"
                )
                return

            # 3. Semantic Analysis
            analyzer = SemanticAnalyzer()
            analyzer.analyse(ast)
            self.last_symbols = analyzer.table.symbols

            if analyzer.errors:
                self.set_output(
                    "\n".join(analyzer.errors)
                )
                self.status.config(
                    text="✗ সিমান্টিক ত্রুটি",
                    fg="#E66B91"
                )
                return

            # 4. TAC Generation
            tac_gen = TACGenerator()
            tac = tac_gen.generate(ast)
            self.last_tac = tac

            # 5. TAC to Python
            backend = PythonBackend()
            python_code = backend.generate_from_tac(tac)
            self.last_python = python_code

            os.makedirs("output", exist_ok=True)

            with open(
                "output/generated.py",
                "w",
                encoding="utf-8"
            ) as f:
                f.write(python_code)

            with open(
                "output/tac.txt",
                "w",
                encoding="utf-8"
            ) as f:
                for instr in tac:
                    f.write(str(instr) + "\n")

            # 6. Execute
            success, result = backend.execute(python_code)

            if success:
                self.set_output(
                    result if result else "(কোনো আউটপুট নেই)"
                )
                self.status.config(
                    text="✓ কম্পাইলেশন সফল",
                    fg="#39A982"
                )
                self.update_details()

            else:
                self.set_output(result)
                self.status.config(
                    text="✗ রানটাইম ত্রুটি",
                    fg="#E66B91"
                )

        except Exception as e:
            self.set_output(
                f"অভ্যন্তরীণ ত্রুটি: {e}"
            )
            self.status.config(
                text="✗ অভ্যন্তরীণ ত্রুটি",
                fg="#E66B91"
            )

    def clear(self):
        self.editor.delete("1.0", "end")
        self.editor.insert(
            "1.0", "✏️ এখানে আপনার কোড লিখুন..."
        )
        self.placeholder_active = True

        self.set_output("")

        self.last_source = ""
        self.last_tokens = []
        self.last_ast = []
        self.last_tac = []
        self.last_symbols = {}
        self.last_python = ""

        self.status.config(
            text="● প্রস্তুত",
            fg=self.muted
        )

        self.set_details("", "", "", "", "")

        if not self.show_output:
            self.flip_view()


def start_gui():
    root = tk.Tk()
    BanglaScriptGUI(root)
    root.mainloop()


if __name__ == "__main__":
    start_gui()
