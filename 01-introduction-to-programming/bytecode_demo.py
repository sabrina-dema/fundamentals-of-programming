"""
01. From Python Source Code to Bytecode and Binary
--------------------------------------------------
Demonstrates the translation stages Python performs behind the scenes:
  1. Lexical analysis (tokenization)
  2. Parsing (Abstract Syntax Tree)
  3. Bytecode compilation (disassembly)
  4. Binary representation (bits)
"""

import ast
import dis
import io
import tokenize

SOURCE_CODE = "result = (10 + 5) * 2"

print("=== 1. SOURCE CODE ===")
print(SOURCE_CODE)

print("\n=== 2. LEXICAL ANALYSIS (TOKENS) ===")
tokens = tokenize.generate_tokens(io.StringIO(SOURCE_CODE).readline)
for tok in tokens:
    if tok.string:
        print(f"  {tokenize.tok_name[tok.type]:<10} -> {tok.string!r}")

print("\n=== 3. PARSING (ABSTRACT SYNTAX TREE) ===")
tree = ast.parse(SOURCE_CODE)
print(ast.dump(tree, indent=2))

print("\n=== 4. BYTECODE INSTRUCTIONS (EXECUTED BY THE PVM) ===")
compiled_code = compile(SOURCE_CODE, filename="<demo>", mode="exec")
dis.dis(compiled_code)

print("\n=== 5. BINARY REPRESENTATION (BITS) ===")
sample_char = "A"
sample_num = 30
print(f"  Character '{sample_char}' -> ASCII {ord(sample_char)} -> Binary {ord(sample_char):08b}")
print(f"  Integer   {sample_num}  -> Binary {sample_num:08b}")
