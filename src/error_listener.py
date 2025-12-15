"""
Custom Error Listener untuk DSL Perencanaan Perjalanan
Memberikan feedback error yang user-friendly dalam Bahasa Indonesia
"""

from antlr4.error.ErrorListener import ErrorListener
from typing import List


class TravelPlanError:
    """Class untuk merepresentasikan syntax error"""
    def __init__(self, line: int, column: int, message: str, offending_symbol: str = None):
        self.line = line
        self.column = column
        self.message = message
        self.offending_symbol = offending_symbol
    
    def __str__(self):
        return f"Baris {self.line}, Kolom {self.column}: {self.message}"


class TravelPlanErrorListener(ErrorListener):
    """
    Custom Error Listener yang memberikan pesan error yang ramah untuk pengguna.
    Menggantikan pesan error standar ANTLR yang berbahasa Inggris dan teknis.
    """
    
    def __init__(self):
        super().__init__()
        self.errors: List[TravelPlanError] = []
    
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """
        Override method syntaxError untuk menangkap dan menterjemahkan error.
        """
        # Translate common ANTLR error messages to Indonesian
        friendly_msg = self._translate_error(msg, offendingSymbol)
        
        symbol_text = offendingSymbol.text if offendingSymbol else None
        error = TravelPlanError(line, column, friendly_msg, symbol_text)
        self.errors.append(error)
    
    def _translate_error(self, msg: str, offending_symbol) -> str:
        """
        Translate ANTLR error messages to user-friendly Indonesian messages.
        """
        # Get the offending symbol text if available
        symbol_text = offending_symbol.text if offending_symbol else "?"
        
        # Common error patterns and their translations
        if "mismatched input" in msg.lower():
            # Extract expected tokens if available
            if "expecting" in msg.lower():
                expected = msg.split("expecting")[-1].strip()
                return f"Input tidak sesuai: '{symbol_text}'. Seharusnya {expected}"
            return f"Input tidak sesuai: '{symbol_text}'"
        
        elif "no viable alternative" in msg.lower():
            return f"Sintaks tidak valid pada: '{symbol_text}'. Periksa format penulisan DSL."
        
        elif "extraneous input" in msg.lower():
            return f"Input berlebih: '{symbol_text}'. Hapus karakter atau kata ini."
        
        elif "missing" in msg.lower():
            # Extract what's missing
            missing = msg.replace("missing", "").strip()
            return f"Token hilang: {missing}"
        
        elif "token recognition error" in msg.lower():
            return f"Karakter tidak dikenali: '{symbol_text}'. Gunakan hanya karakter yang valid."
        
        elif "expecting" in msg.lower():
            expected = msg.split("expecting")[-1].strip()
            return f"Seharusnya {expected}, tapi ditemukan '{symbol_text}'"
        
        else:
            # Return original with some cleanup
            return f"Kesalahan sintaks: {msg}"
    
    def has_errors(self) -> bool:
        """Check apakah ada error"""
        return len(self.errors) > 0
    
    def get_errors(self) -> List[TravelPlanError]:
        """Get semua error"""
        return self.errors
    
    def print_errors(self):
        """Print semua error dengan format yang rapi"""
        if not self.errors:
            print("[OK] Tidak ada kesalahan sintaks.")
            return
        
        print()
        print("=" * 60)
        print("[X] KESALAHAN SINTAKS DITEMUKAN")
        print("=" * 60)
        print()
        print(f"[!] Ditemukan {len(self.errors)} kesalahan sintaks:\n")
        
        for idx, error in enumerate(self.errors, 1):
            print(f"  {idx}. [X] {error}")
            if error.offending_symbol:
                print(f"      +-- Token bermasalah: '{error.offending_symbol}'")
            print()
        
        print("-" * 60)
        print("[i] Tips: Periksa kembali format DSL Anda.")
        print("    Pastikan setiap keyword diikuti dengan ':' dan nilai.")
        print("    Contoh format yang benar:")
        print("    Perjalanan: Bali")
        print("    Mulai: 25 Desember 2025")
        print("    Selesai: 30 Desember 2025")
        print("-" * 60)
        print()
