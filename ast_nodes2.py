# ==========================================
# 1. AST (Abstract Syntax Tree) Nodes
# ==========================================
# Ieu mangrupa representasi logis tina program anjeun, sanes sekadar téks.

class Program:
    def __init__(self, statements):
        self.statements = statements

class VarDeclaration:
    def __init__(self, identifier, value):
        self.identifier = identifier
        self.value = value

class CaritakeunStatement:  # Representasi AST pikeun 'print'
    def __init__(self, expression):
        self.expression = expression

class Identifier:
    def __init__(self, name):
        self.name = name

class NumberLiteral:
    def __init__(self, value):
        self.value = value

class BinOp:
    def __init__(self, left, op, right):
        self.left = left    # Bisa mangrupa NumberLiteral, atawa BinOp séjénna
        self.op = op        # Token operator (conto: Token(TAMBIH, 'tambih'))
        self.right = right  # Bisa mangrupa NumberLiteral, atawa BinOp séjénna

class AssignmentStatement:
    def __init__(self, identifier, value_expression):
        self.identifier = identifier
        self.value = value_expression

class Block:
    def __init__(self, statements):
        self.statements = statements  # Ngandung daptar statement

class Condition:
    def __init__(self, left, op, right):
        self.left = left    # Sisi kénca (conto: umur)
        self.op = op        # Token operator (conto: Token(LANGKUNG, 'langkung'))
        self.right = right  # Sisi katuhu (conto: 30)

class IfStatement:
    def __init__(self, condition, true_block, false_block=None):
        self.condition = condition     # Objék tina kelas Condition
        self.true_block = true_block   # Objék tina kelas Block (dieksekusi lamun bener)
        self.false_block = false_block # Objék tina kelas Block (opsional, lamun salah)
