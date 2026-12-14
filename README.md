# 🎀 বাংলা কম্পাইলার (Bangla Compiler)

A custom Bangla-based programming language with its own compiler, featuring a cute, pastel-themed GUI for writing, compiling, and executing Bangla code!

<img width="1917" height="1017" alt="Bangla Compiler Main Interface" src="https://github.com/user-attachments/assets/44bfa5fe-0dcb-4932-8d70-749a3fea77be" />

## 📚 About the Project

বাংলা কম্পাইলার is a group project developed for the **Compiler Design and Construction Sessional (CSE-4114)** course. The goal was to explore compiler design concepts by creating a custom programming language using Bangla keywords and syntax.

The project implements the major phases of a compiler, starting from lexical analysis and parsing to semantic analysis, intermediate code generation, and target code generation. It also includes a graphical interface where users can write Bangla code, execute programs, and explore the internal compilation process.

## ✨ Features

- **Lexical Analysis:** Converts source code into tokens.
- **Syntax Analysis:** Parses code using Recursive Descent Parsing.
- **AST Generation:** Builds an Abstract Syntax Tree.
- **Semantic Analysis:** Performs semantic checking using a symbol table.
- **Intermediate Code:** Generates Three-Address Code (TAC).
- **Target Code Generation:** Translates TAC into executable Python code.
- **Bangla Support:** Supports Bangla keywords and Bangla numerals (০-৯).
- **Interactive GUI:** A pastel-themed Tkinter interface for writing and executing Bangla programs.
- **Compilation Details:** Displays tokens, AST, symbol table, TAC, and generated Python code.

## 📝 Supported Syntax & Keywords

| Feature | Bangla Syntax | Description |
|---|---|---|
| Integer | `সংখ্যা` | Integer data type |
| String | `শব্দ` | String data type |
| Print | `লিখ()` | Output statement |
| If | `যদি` | Conditional statement |
| Else | `নাহলে` | Alternative condition |
| While | `যতক্ষণ` | Loop statement |

### Operators

`+` `-` `*` `/` `%` `==` `!=` `>` `<` `>=` `<=`

## 🛠️ Built With

- **Python 3** – Core implementation.
- **Tkinter** – Graphical user interface.
- **Recursive Descent Parsing** – Syntax analysis.
- **Three-Address Code (TAC)** – Intermediate representation.

## 🚀 Getting Started

1. **Clone the repository:**

   ```bash
   git clone https://github.com/sadialima/BanglaCompiler.git
   cd BanglaCompiler
   ```

2. **Run the application:**

   ```bash
   py main.py
   ```

## 📸 Screenshots

### Compilation Output

<img width="900" alt="Compilation Output" src="https://github.com/user-attachments/assets/e0f6180a-245e-4baa-a2aa-cdf961a0a397" />

### Generated Tokens

<img width="900" alt="Generated Tokens" src="https://github.com/user-attachments/assets/bbcf30cc-be9d-44a9-aa72-6f60dd3c1dcd" />

### Generated AST

<img width="900" alt="Generated AST" src="https://github.com/user-attachments/assets/177b0f29-eca0-4d5b-8a98-9b1b7bbfc823" />

### Generated Symbol Table

<img width="900" alt="Generated Symbol Table" src="https://github.com/user-attachments/assets/b04d66ac-4659-47e7-8881-09ad37638e9d" />

### Generated Three-Address Code

<img width="900" alt="Generated Three-Address Code" src="https://github.com/user-attachments/assets/6ccde5d9-3dfd-4790-9a7f-8bca12b3a501" />

### Generated Python Code

<img width="900" alt="Generated Python Code" src="https://github.com/user-attachments/assets/3671ac49-7200-4862-a9da-68d70f811dff" />

## 🎓 Course & Project Information

- **Course:** Compiler Design and Construction Sessional
- **Course Code:** CSE-4114
- **Project Type:** Group Project
- **Language:** Python
