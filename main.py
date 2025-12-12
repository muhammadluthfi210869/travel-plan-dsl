"""
Main script untuk DSL Perencanaan Perjalanan
Menjalankan parser, validator, dan generator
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
    Parse file DSL dan return object Perjalanan
    
    Args:
        filename: Path ke file DSL
    
    Returns:
        Object Perjalanan atau None jika error
    """
    try:
        # Baca file
        input_stream = FileStream(filename, encoding='utf-8')
        
        # Lexer
        lexer = TravelPlanLexer(input_stream)
        
        # Create custom error listener untuk lexer
        lexer_error_listener = TravelPlanErrorListener()
        lexer.removeErrorListeners()  # Remove default console error listener
        lexer.addErrorListener(lexer_error_listener)
        
        stream = CommonTokenStream(lexer)
        
        # Parser
        parser = TravelPlanParser(stream)
        
        # Create custom error listener untuk parser
        parser_error_listener = TravelPlanErrorListener()
        parser.removeErrorListeners()  # Remove default console error listener
        parser.addErrorListener(parser_error_listener)
        
        # Parse
        tree = parser.program()
        
        # Check for lexer errors
        if lexer_error_listener.has_errors():
            print("\n❌ KESALAHAN PADA TOKENISASI (LEXER)")
            lexer_error_listener.print_errors()
            return None
        
        # Check for parser errors BEFORE visiting the tree
        if parser_error_listener.has_errors():
            parser_error_listener.print_errors()
            return None
        
        # Visitor - convert parse tree ke Python object (only if no errors)
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        return perjalanan
    
    except FileNotFoundError:
        print(f"❌ File tidak ditemukan: {filename}")
        return None
    except Exception as e:
        print(f"❌ Error tidak terduga saat parsing: {e}")
        return None


def main():
    """Main function"""
    print("=" * 70)
    print("🌍 DSL PERENCANAAN PERJALANAN - ANTLR + Python")
    print("=" * 70)
    print()
    
    # Check argument
    if len(sys.argv) < 2:
        print("Usage: python main.py <file.dsl>")
        print("Example: python main.py examples/contoh.dsl")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    # Check file exists
    if not os.path.exists(input_file):
        print(f"❌ File tidak ditemukan: {input_file}")
        sys.exit(1)
    
    print(f"📂 Membaca file: {input_file}")
    print()
    
    # 1. PARSING
    print("🔍 Step 1: Parsing DSL...")
    perjalanan = parse_dsl_file(input_file)
    
    if not perjalanan:
        print("❌ Parsing gagal! Perbaiki kesalahan sintaks di atas.")
        sys.exit(1)
    
    print(f"✅ Parsing berhasil!")
    print(f"   {perjalanan}")
    print()
    
    # 2. VALIDASI
    print("🔍 Step 2: Validasi constraints...")
    validator = TravelPlanValidator()
    is_valid, errors = validator.validate(perjalanan)
    
    if is_valid:
        print("✅ Validasi berhasil! Tidak ada error.")
    else:
        print(f"⚠️  Ditemukan {len(errors)} error validasi:")
        for error in errors:
            print(f"   {error}")
        print()
        print("⚠️  Lanjutkan generate output meskipun ada error validasi...")
    
    print()
    
    # 3. GENERATE TEXT REPORT
    print("🔍 Step 3: Generate laporan text...")
    text_gen = TextGenerator()
    
    # Print ke console
    report = text_gen.generate(perjalanan)
    print(report)
    print()
    
    # Save ke file
    output_text = input_file.replace('.dsl', '_report.txt')
    text_gen.save_to_file(perjalanan, output_text)
    print()
    
    # 4. GENERATE JSON
    print("🔍 Step 4: Generate JSON output...")
    json_gen = JSONGenerator()
    
    # Print ke console
    json_output = json_gen.generate(perjalanan)
    print(json_output)
    print()
    
    # Save ke file
    output_json = input_file.replace('.dsl', '_output.json')
    json_gen.save_to_file(perjalanan, output_json)
    print()
    
    # Summary
    print("=" * 70)
    print("✅ SELESAI!")
    print("=" * 70)
    print(f"📄 Laporan text: {output_text}")
    print(f"📄 JSON output: {output_json}")
    print()


if __name__ == "__main__":
    main()
