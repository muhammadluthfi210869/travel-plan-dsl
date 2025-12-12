"""
Unit tests untuk Parser DSL Perencanaan Perjalanan
"""

import pytest
import os
from antlr4 import *
from parser.TravelPlanLexer import TravelPlanLexer
from parser.TravelPlanParser import TravelPlanParser
from src.visitor import TravelPlanDSLVisitor
from src.model import Perjalanan


class TestParser:
    """Test cases untuk parser"""
    
    def test_parse_simple_perjalanan(self):
        """Test parsing perjalanan sederhana"""
        dsl_content = """
Perjalanan: Jakarta
Mulai: 1 Januari 2025
Selesai: 5 Januari 2025
"""
        input_stream = InputStream(dsl_content)
        lexer = TravelPlanLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = TravelPlanParser(stream)
        tree = parser.program()
        
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        assert perjalanan is not None
        assert perjalanan.tujuan == "Jakarta"
        assert perjalanan.tanggalMulai == "1 Januari 2025"
        assert perjalanan.tanggalSelesai == "5 Januari 2025"
    
    def test_parse_with_aktivitas(self):
        """Test parsing dengan aktivitas"""
        dsl_content = """
Perjalanan: Bandung
Mulai: 1 Mei 2025
Selesai: 3 Mei 2025

Aktivitas: Hiking
WaktuMulai: 06:00
Durasi: 180
"""
        input_stream = InputStream(dsl_content)
        lexer = TravelPlanLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = TravelPlanParser(stream)
        tree = parser.program()
        
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        assert len(perjalanan.aktivitas) == 1
        assert perjalanan.aktivitas[0].namaKegiatan == "Hiking"
        assert perjalanan.aktivitas[0].waktuMulai == "06:00"
        assert perjalanan.aktivitas[0].durasi == 180  # Now expects int
    
    def test_parse_with_transportasi(self):
        """Test parsing dengan transportasi"""
        dsl_content = """
Perjalanan: Surabaya
Mulai: 10 Juni 2025
Selesai: 15 Juni 2025

Transportasi: Kereta
Detail: Argo Bromo Anggrek
Berangkat: 19:00
Tiba: 07:00
"""
        input_stream = InputStream(dsl_content)
        lexer = TravelPlanLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = TravelPlanParser(stream)
        tree = parser.program()
        
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        assert len(perjalanan.transportasi) == 1
        assert perjalanan.transportasi[0].jenisKendaraan == "Kereta"
        assert perjalanan.transportasi[0].detail == "Argo Bromo Anggrek"
    
    def test_parse_with_akomodasi(self):
        """Test parsing dengan akomodasi"""
        dsl_content = """
Perjalanan: Yogyakarta
Mulai: 20 Juli 2025
Selesai: 25 Juli 2025

Akomodasi: Hotel Tentrem
Alamat: Jalan Malioboro 10
CheckIn: 14:00
CheckOut: 12:00
"""
        input_stream = InputStream(dsl_content)
        lexer = TravelPlanLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = TravelPlanParser(stream)
        tree = parser.program()
        
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        assert len(perjalanan.akomodasi) == 1
        assert perjalanan.akomodasi[0].namaHotel == "Hotel Tentrem"
        assert perjalanan.akomodasi[0].alamat == "Jalan Malioboro 10"
    
    def test_parse_complete_example(self):
        """Test parsing contoh lengkap"""
        dsl_content = """
Perjalanan: Bali
Mulai: 25 Desember 2025
Selesai: 30 Desember 2025

Aktivitas: Snorkeling
WaktuMulai: 10:00
Durasi: 120

Transportasi: Pesawat
Detail: Garuda GA-123
Berangkat: 08:00
Tiba: 10:00

Akomodasi: Hotel Nusantara
Alamat: Jalan Kuta 123
CheckIn: 13:00
CheckOut: 12:00
"""
        input_stream = InputStream(dsl_content)
        lexer = TravelPlanLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = TravelPlanParser(stream)
        tree = parser.program()
        
        visitor = TravelPlanDSLVisitor()
        perjalanan = visitor.visit(tree)
        
        assert perjalanan.tujuan == "Bali"
        assert len(perjalanan.aktivitas) == 1
        assert len(perjalanan.transportasi) == 1
        assert len(perjalanan.akomodasi) == 1
