from typing import List
from lexer2 import Token
from ast_nodes2 import *

class Parser2:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self, expected_type):
        token = self.current_token()
        if token and token.type == expected_type:
            self.pos += 1
            return token
        raise SyntaxError(
            f"Kasalahan sintaks: Dipiharep {expected_type}, tapi nampi "
            f"{token.type if token else 'EOF'}"
        )

    def parse(self):
        statements = []
        while self.current_token() is not None:
            statements.append(self.parse_statement())
        return Program(statements)

    def parse_statement(self):
        token = self.current_token()
        if token.type == 'JIEUN':
            return self.parse_var_declaration()
        elif token.type == 'CARITAKEUN':
            return self.parse_caritakeun_statement()
        elif token.type == 'ID':
            return self.parse_assignment()
        elif token.type == 'UPAMI':
            return self.parse_if_statement()
        else:
            raise SyntaxError(f"Paréntah teu valid: {token.value}")

    def parse_assignment(self):
        id_token = self.consume('ID')
        self.consume('ASSIGN')
        expr_node = self.parse_expression()
        self.consume('SEMI')
        return AssignmentStatement(Identifier(id_token.value), expr_node)

    def parse_var_declaration(self):
        self.consume('JIEUN')
        id_token = self.consume('ID')
        self.consume('ASSIGN')
        expr_node = self.parse_expression()
        self.consume('SEMI')
        return VarDeclaration(Identifier(id_token.value), expr_node)

    def parse_caritakeun_statement(self):
        self.consume('CARITAKEUN')
        # FIX: Menggunakan parse_expression() agar bisa mencetak angka, variabel, atau operasi matematika
        expr_node = self.parse_expression() 
        self.consume('SEMI')
        return CaritakeunStatement(expr_node)

    def parse_expression(self):
        node = self.parse_term()

        while self.current_token() and self.current_token().type in ('TAMBIH', 'KURANG'):
            op_token = self.consume(self.current_token().type)
            right = self.parse_term()
            node = BinOp(node, op_token, right)

        return node

    def parse_factor(self):
        token = self.current_token()

        if token.type == 'NUMBER':
            self.consume('NUMBER')
            return NumberLiteral(int(token.value))

        elif token.type == 'ID':
            self.consume('ID')
            return Identifier(token.value)

        elif token.type == 'LPAREN':
            self.consume('LPAREN')
            expr = self.parse_expression()
            self.consume('RPAREN')
            return expr

        else:
            raise SyntaxError(
                f"Kasalahan sintaks: Dipiharep angka atawa variabel, nampi {token.value if token else 'EOF'}"
            )

    def parse_term(self):
        node = self.parse_factor()

        while self.current_token() and self.current_token().type in ('KALI', 'BAGI'):
            op_token = self.consume(self.current_token().type)
            right = self.parse_factor()
            node = BinOp(node, op_token, right)

        return node

    def parse_block(self):
        self.consume('LBRACE')
        statements = []
        while self.current_token() and self.current_token().type != 'RBRACE':
            statements.append(self.parse_statement())
        self.consume('RBRACE')
        return Block(statements)

    def parse_condition(self):
        left = self.parse_expression()

        token = self.current_token()
        if token and token.type in ('LANGKUNG', 'KURANG'):
            op_token = self.consume(token.type)
        else:
            raise SyntaxError("Dipiharep operator 'langkung' atawa 'kurang' di jero kondisi.")

        right = self.parse_expression()
        return Condition(left, op_token, right)

    def parse_if_statement(self):
        self.consume('UPAMI')
        self.consume('LPAREN')
        condition = self.parse_condition()
        self.consume('RPAREN')

        true_block = self.parse_block()
        false_block = None

        if self.current_token() and self.current_token().type == 'UPAMINA':
            self.consume('UPAMINA')
            false_block = self.parse_block()

        return IfStatement(condition, true_block, false_block)