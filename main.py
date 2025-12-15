"""
Main script untuk DSL Perencanaan Perjalanan
STRICT MODE: Fail-Fast Implementation
"""

import sys
import os
from antlr4 import *
from parser.TravelPlanLexer import TravelPlanLexer
from parser.TravelPlanParser import TravelPlanParser
from src.visitor import TravelPlanDSLVisitor
from src.validator import TravelPlanValidator
from src.generator_text import TextGenerator
from src.generator_json import JSONGenerator
from src.error_listener import TravelPlanErrorListener


def parse_dsl_file(filename: str):
    """
    Parse file DSL dengan Strict Error Handling
    Returns: Object Perjalanan atau None jika error
    """
    try:
        input_stream = FileStream(filename, encoding='utf-8')
        
        # 1. Lexer Setup
        lexer = TravelPlanLexer(input_stream)
        lexer.removeErrorListeners()
        lexer_listener = TravelPlanErrorListener()
        lexer.addErrorListener(lexer_listener)
        
        stream = CommonTokenStream(lexer)
        
        # 2. Parser Setup
        parser = TravelPlanParser(stream)
        parser.removeErrorListeners()
        parser_listener = TravelPlanErrorListener()
        parser.addErrorListener(parser_listener)
        
        # 3. Parse Tree Creation
        tree = parser.program()
        
        # 4. STRICT CHECK: Syntax Errors
        # Jika ada error sedikitpun di Lexer atau Parser, BERHENTI.
        if lexer_listener.has_errors():
            print("\n[X] GAGAL: Terdeteksi kesalahan token (Lexer).")
            lexer_listener.print_errors()
            return None
            
        if parser_listener.has_errors():
            print("\n[X] GAGAL: Terdeteksi kesalahan struktur (Parser).")
            parser_listener.print_errors()
            return None
        
        # 5. Visitor (Hanya jalan jika Syntax bersih)
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        return perjalanan
    
    except Exception as e:
        print(f"[X] System Error: {e}")
        return None


def main():
    print("=" * 70)
    print("[*] TRAVELPLAN DSL COMPILER")
    print("    Mode: Strict Validation (Fail-Fast)")
    print("=" * 70)
    
    # Argumen Check
    if len(sys.argv) < 2:
        print("Usage: python main.py <file.dsl>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    if not os.path.exists(input_file):
        print(f"[X] File tidak ditemukan: {input_file}")
        sys.exit(1)
    
    print(f"\n[>] Memproses file: {input_file}")

    # --- TAHAP 1: PARSING ---
    print("[1] Melakukan Parsing & Syntax Check...")
    perjalanan = parse_dsl_file(input_file)
    
    if not perjalanan:
        # Stop jika return None (artinya ada syntax error)
        print("\n[!] PROSES DIHENTIKAN AKIBAT ERROR SINTAKS.")
        sys.exit(1) 
    
    print("[OK] Sintaks Valid.")

    # --- TAHAP 2: LOGIC VALIDATION ---
    print("[2] Melakukan Validasi Logika Bisnis...")
    validator = TravelPlanValidator()
    is_valid, errors = validator.validate(perjalanan)
    
    if not is_valid:
        # STOP! Jangan generate report kalau tanggal ngaco.
        print(f"\n[X] VALIDASI GAGAL: Ditemukan {len(errors)} masalah logika.")
        print("-" * 60)
        for err in errors:
            print(f"   Ref: {err}")
        print("-" * 60)
        print("\n[!] PROSES DIHENTIKAN. Silakan perbaiki logika data Anda.")
        sys.exit(1) # Keluar program disini!
    
    print("[OK] Logika Valid.")

    # --- TAHAP 3: GENERATION (Hanya sampai sini jika suci dari error) ---
    print("[3] Generating Output...")
    
    # Buat folder output jika belum ada
    os.makedirs("output", exist_ok=True)
    
    # Ambil nama file tanpa path
    base_name = os.path.basename(input_file).replace('.dsl', '')
    
    # Text Report
    text_gen = TextGenerator()
    report_file = f"output/{base_name}_report.txt"
    text_gen.save_to_file(perjalanan, report_file)
    
    # JSON Data
    json_gen = JSONGenerator()
    json_file = f"output/{base_name}_output.json"
    json_gen.save_to_file(perjalanan, json_file)
    
    print("\n" + "=" * 70)
    print("[v] SUKSES! Laporan berhasil dibuat.")
    print(f"[*] Text: {report_file}")
    print(f"[*] JSON: {json_file}")
    print("=" * 70)

if __name__ == "__main__":
    main()