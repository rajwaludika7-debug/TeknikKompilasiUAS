from typing import Any
from ast_nodes2 import *

class Interpreter:
    def __init__(self):
        self.environment = {}  # Tempat nyimpen variabel di memori

    def evaluate(self, node: Any):
        # 1. ÉVALUASI STRUKTUR PROGRAM
        if isinstance(node, Program):
            for stmt in node.statements:
                self.evaluate(stmt)

        elif isinstance(node, VarDeclaration):
            hasil_evaluasi = self.evaluate(node.value)
            self.environment[node.identifier.name] = hasil_evaluasi

        elif isinstance(node, CaritakeunStatement):
            # FIX: Evaluasi ekspresinya secara rekursif agar bisa mencetak angka langsung,
            # variabel, ataupun operasi matematika (BinOp).
            nilai_kaluaran = self.evaluate(node.expression)
            print(f"Kaluaran: {nilai_kaluaran}")

        elif isinstance(node, AssignmentStatement):
            var_name = node.identifier.name
            if var_name not in self.environment:
                raise NameError(
                    f"Kasalahan: Variabel '{var_name}' can acan dijieun. Teu tiasa dirobah."
                )
            nilai_baru = self.evaluate(node.value)
            self.environment[var_name] = nilai_baru

        # ---------------------------------------------------------
        # 2. ÉVALUASI MATEMATIKA & NILAI
        # ---------------------------------------------------------
        elif isinstance(node, BinOp):
            left_val = self.evaluate(node.left)
            right_val = self.evaluate(node.right)

            if node.op.type == 'TAMBIH':
                return left_val + right_val
            elif node.op.type == 'KURANG':
                return left_val - right_val
            elif node.op.type == 'KALI':
                return left_val * right_val
            elif node.op.type == 'BAGI':
                return left_val / right_val

        elif isinstance(node, NumberLiteral):
            return node.value

        elif isinstance(node, Identifier):
            var_name = node.name
            if var_name in self.environment:
                return self.environment[var_name]
            else:
                raise NameError(f"Variabel '{var_name}' can acan dijieun.")

        elif isinstance(node, Block):
            for stmt in node.statements:
                self.evaluate(stmt)

        elif isinstance(node, Condition):
            left_val = self.evaluate(node.left)
            right_val = self.evaluate(node.right)

            if node.op.type == 'LANGKUNG':
                return left_val > right_val
            elif node.op.type == 'KURANG':
                return left_val < right_val

        elif isinstance(node, IfStatement):
            kondisi_terpenuhi = self.evaluate(node.condition)
            if kondisi_terpenuhi:
                self.evaluate(node.true_block)
            elif node.false_block:
                self.evaluate(node.false_block)