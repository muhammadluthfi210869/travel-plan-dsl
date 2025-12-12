"""
Unit tests untuk Generator (Text & JSON)
"""

import pytest
import json
from src.model import Perjalanan, Aktivitas, Transportasi, Akomodasi
from src.generator_text import TextGenerator
from src.generator_json import JSONGenerator


class TestGenerators:
    """Test cases untuk text dan JSON generator"""
    
    def setup_method(self):
        """Setup test data"""
        self.perjalanan = Perjalanan(
            tujuan="Bali",
            tanggalMulai="25 Desember 2025",
            tanggalSelesai="30 Desember 2025"
        )
        
        self.perjalanan.add_aktivitas(Aktivitas(
            namaKegiatan="Snorkeling",
            waktuMulai="10:00",
            durasi=120  # Now int
        ))
        
        self.perjalanan.add_transportasi(Transportasi(
            jenisKendaraan="Pesawat",
            detail="Garuda GA-123",
            waktuBerangkat="08:00",
            waktuTiba="10:00"
        ))
        
        self.perjalanan.add_akomodasi(Akomodasi(
            namaHotel="Hotel Nusantara",
            alamat="Jalan Kuta 123",
            checkIn="13:00",
            checkOut="12:00"
        ))
    
    def test_text_generator_not_empty(self):
        """Test text generator menghasilkan output"""
        gen = TextGenerator()
        report = gen.generate(self.perjalanan)
        
        assert report is not None
        assert len(report) > 0
        assert "Bali" in report
    
    def test_text_generator_contains_sections(self):
        """Test text generator memiliki semua section"""
        gen = TextGenerator()
        report = gen.generate(self.perjalanan)
        
        assert "AKTIVITAS" in report
        assert "TRANSPORTASI" in report
        assert "AKOMODASI" in report
        assert "Snorkeling" in report
        assert "Pesawat" in report
        assert "Hotel Nusantara" in report
    
    def test_json_generator_valid_json(self):
        """Test JSON generator menghasilkan JSON valid"""
        gen = JSONGenerator()
        json_str = gen.generate(self.perjalanan)
        
        # Parse JSON untuk validasi
        data = json.loads(json_str)
        
        assert data is not None
        assert "perjalanan" in data
    
    def test_json_generator_structure(self):
        """Test struktur JSON yang dihasilkan"""
        gen = JSONGenerator()
        json_str = gen.generate(self.perjalanan)
        data = json.loads(json_str)
        
        perjalanan_data = data["perjalanan"]
        
        assert perjalanan_data["tujuan"] == "Bali"
        assert perjalanan_data["tanggalMulai"] == "25 Desember 2025"
        assert perjalanan_data["tanggalSelesai"] == "30 Desember 2025"
        
        assert len(perjalanan_data["aktivitas"]) == 1
        assert len(perjalanan_data["transportasi"]) == 1
        assert len(perjalanan_data["akomodasi"]) == 1
    
    def test_json_generator_aktivitas_data(self):
        """Test data aktivitas dalam JSON"""
        gen = JSONGenerator()
        json_str = gen.generate(self.perjalanan)
        data = json.loads(json_str)
        
        aktivitas = data["perjalanan"]["aktivitas"][0]
        
        assert aktivitas["namaKegiatan"] == "Snorkeling"
        assert aktivitas["waktuMulai"] == "10:00"
        assert aktivitas["durasi"] == 120  # Now int in JSON
    
    def test_json_generator_transportasi_data(self):
        """Test data transportasi dalam JSON"""
        gen = JSONGenerator()
        json_str = gen.generate(self.perjalanan)
        data = json.loads(json_str)
        
        transportasi = data["perjalanan"]["transportasi"][0]
        
        assert transportasi["jenisKendaraan"] == "Pesawat"
        assert transportasi["detail"] == "Garuda GA-123"
        assert transportasi["waktuBerangkat"] == "08:00"
        assert transportasi["waktuTiba"] == "10:00"
    
    def test_json_generator_akomodasi_data(self):
        """Test data akomodasi dalam JSON"""
        gen = JSONGenerator()
        json_str = gen.generate(self.perjalanan)
        data = json.loads(json_str)
        
        akomodasi = data["perjalanan"]["akomodasi"][0]
        
        assert akomodasi["namaHotel"] == "Hotel Nusantara"
        assert akomodasi["alamat"] == "Jalan Kuta 123"
        assert akomodasi["checkIn"] == "13:00"
        assert akomodasi["checkOut"] == "12:00"
    
    def test_json_pretty_print(self):
        """Test JSON pretty printing"""
        gen = JSONGenerator()
        
        # Pretty print
        json_pretty = gen.generate(self.perjalanan, pretty=True)
        assert "\n" in json_pretty
        assert "  " in json_pretty
        
        # Compact
        json_compact = gen.generate(self.perjalanan, pretty=False)
        assert json_compact.count("\n") < json_pretty.count("\n")
