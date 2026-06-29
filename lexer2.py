import re
from typing import List, Any

# ==========================================
# 2. LEXER (Tokenizer)
# ==========================================
# Tugasna saderhana: robah string jadi label (Token).

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    # Definisi Regex pikeun basa Sunda
    RULES = [
        ('JIEUN',       r'\bjieun\b'),        # Deklarasi variabel   (damel → jieun)
        ('CARITAKEUN',  r'\bcaritakeun\b'),    # Print                (ngendika → caritakeun)
        ('UPAMI',       r'\bupami\b'),         # IF                   (bilih → upami)
        ('UPAMINA',     r'\bupamina\b'),       # ELSE                 (kejawi → upamina)
        ('TAMBIH',      r'\btambih\b'),        # Tambah               (tambah → tambih)
        ('KURANG',      r'\bkurang\b'),        # Kurang / Less than   (kirang → kurang)
        ('LANGKUNG',    r'\blangkung\b'),      # Lebih dari           (langkung — tetep sami)
        ('KALI',        r'\bkali\b'),          # Kali                 (ping → kali)
        ('BAGI',        r'\bbagi\b'),          # Bagi                 (kagem → bagi)
        ('NUMBER',      r'\d+'),               # Angka
        ('ID',          r'[a-zA-Z_]\w*'),      # Variabel
        ('ASSIGN',      r'='),                 # =
        ('LPAREN',      r'\('),                # (
        ('RPAREN',      r'\)'),                # )
        ('LBRACE',      r'\{'),                # {
        ('RBRACE',      r'\}'),                # }
        ('SEMI',        r';'),                 # ;
        ('WHITESPACE',  r'[ \t\n]+'),          # Spasi (dibuang)
        ('MISMATCH',    r'.')                  # KUDU AYA DI HANDAP!
    ]

    def tokenize(self, code: str) -> List[Token]:
        tokens = []
        pos = 0
        while pos < len(code):
            match = None
            for token_type, regex in self.RULES:
                pattern = re.compile(regex)
                match = pattern.match(code, pos)
                if match:
                    val = match.group(0)
                    if token_type != 'WHITESPACE':
                        tokens.append(Token(token_type, val))
                    pos = match.end()
                    break
            if not match or token_type == 'MISMATCH':
                raise SyntaxError(f"Karakter teu dipikawanoh di posisi {pos}: {code[pos]}")
        return tokens
