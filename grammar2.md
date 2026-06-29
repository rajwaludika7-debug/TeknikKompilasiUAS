Program        ::= Statement*
Block          ::= "{" Statement* "}"
Statement      ::= VarDeclaration | Assignment | PrintStatement | IfStatement

# --- LOGIKA KONDISIONAL ---
IfStatement    ::= "upami" "(" Condition ")" Block ( "upamina" Block )?
Condition      ::= Expression ("langkung" | "kurang") Expression

# --- LOGIKA MATEMATIKA ---
Expression     ::= Term ( ("tambih" | "kurang") Term )*
Term           ::= Factor ( ("kali" | "bagi") Factor )*
Factor         ::= Number | Identifier | "(" Expression ")"
