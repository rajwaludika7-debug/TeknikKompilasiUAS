import sys
from lexer2 import Lexer
from parser2 import Parser2  # <-- Sudah diubah ke Parser2
from interpreter2 import Interpreter
from ast_nodes2 import *

def cetak_tangkal_ast(node, indent=""):
    if isinstance(node, Program):
        print(f"{indent}└── Program")
        for stmt in node.statements:
            cetak_tangkal_ast(stmt, indent + "    ")

    elif isinstance(node, VarDeclaration):
        print(f"{indent}├── VarDeclaration (jieun)")
        print(f"{indent}│   ├── ID: {node.identifier.name}")
        print(f"{indent}│   └── Nilai:")
        cetak_tangkal_ast(node.value, indent + "│       ")

    elif isinstance(node, AssignmentStatement):
        print(f"{indent}├── AssignmentStatement (=)")
        print(f"{indent}│   ├── ID: {node.identifier.name}")
        print(f"{indent}│   └── Nilai:")
        cetak_tangkal_ast(node.value, indent + "│       ")

    elif isinstance(node, CaritakeunStatement):
        print(f"{indent}├── CaritakeunStatement (caritakeun)")
        print(f"{indent}│   └── Éksprési:")
        cetak_tangkal_ast(node.expression, indent + "    └── ")

    elif isinstance(node, BinOp):
        print(f"{indent}├── BinOp ({node.op.value})")
        print(f"{indent}│   ├── Kénca:")
        cetak_tangkal_ast(node.left, indent + "│   │   ")
        print(f"{indent}│   └── Katuhu:")
        cetak_tangkal_ast(node.right, indent + "│       ")

    elif isinstance(node, Condition):
        print(f"{indent}├── Condition ({node.op.value})")
        print(f"{indent}│   ├── Kénca:")
        cetak_tangkal_ast(node.left, indent + "│   │   ")
        print(f"{indent}│   └── Katuhu:")
        cetak_tangkal_ast(node.right, indent + "│       ")

    elif isinstance(node, Block):
        print(f"{indent}├── Block {{ }}")
        for stmt in node.statements:
            cetak_tangkal_ast(stmt, indent + "│   ")

    elif isinstance(node, IfStatement):
        print(f"{indent}├── IfStatement (upami)")
        print(f"{indent}│   ├── Kondisi:")
        cetak_tangkal_ast(node.condition, indent + "│   │   ")
        print(f"{indent}│   ├── Blok Bener:")
        cetak_tangkal_ast(node.true_block, indent + "│   │   ")
        if node.false_block:
            print(f"{indent}│   └── Blok Salah (upamina):")
            cetak_tangkal_ast(node.false_block, indent + "│       ")

    elif isinstance(node, NumberLiteral):
        print(f"{indent}└── Angka: {node.value}")

    elif isinstance(node, Identifier):
        print(f"{indent}└── Identifier: {node.name}")


# ==========================================
# ALUR EKSEKUSI (PIPELINE COMPILER)
# ==========================================
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kasalahan: Argumén file teu kapendak.")
        print("Cara pamakéan: python main2.py <ngaran_file.snd>")
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        with open(file_path, 'r') as file:
            kode_sumber = file.read()
    except FileNotFoundError:
        print(f"Kasalahan Fatal: File '{file_path}' teu aya (tidak ditemukan).")
        sys.exit(1)

    print(f"--- Ngajalankeun File: {file_path} ---\n")

    print("1. Ngalakukeun Lexing (Tokenisasi)...")
    lexer = Lexer()
    tokens = lexer.tokenize(kode_sumber)
    print(tokens)

    print("\n2. Ngalakukeun Parsing (Ngawangun AST)...")
    parser = Parser2(tokens)  # <-- Sudah diubah ke Parser2
    ast = parser.parse()

    print("\n=== TAMPILAN TANGKAL SINTAKS (AST) ===")
    cetak_tangkal_ast(ast)
    print("======================================\n")

    print("3. Ngajalankeun Program (Interpreter)...")
    interpreter = Interpreter()
    interpreter.evaluate(ast)