"""
Model classes untuk DSL Perencanaan Perjalanan
Merepresentasikan struktur data dari DSL
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Aktivitas:
    """Concept: Aktivitas dalam perjalanan"""
    namaKegiatan: str
    waktuMulai: str
    durasi: int  # dalam menit
    
    def __str__(self):
        return f"Aktivitas({self.namaKegiatan}, {self.waktuMulai}, {self.durasi} menit)"


@dataclass
class Transportasi:
    """Concept: Transportasi dalam perjalanan"""
    jenisKendaraan: str
    detail: str
    waktuBerangkat: str
    waktuTiba: str
    
    def __str__(self):
        return f"Transportasi({self.jenisKendaraan}, {self.detail}, {self.waktuBerangkat} → {self.waktuTiba})"


@dataclass
class Akomodasi:
    """Concept: Akomodasi dalam perjalanan"""
    namaHotel: str
    alamat: str
    checkIn: str
    checkOut: str
    
    def __str__(self):
        return f"Akomodasi({self.namaHotel}, {self.alamat})"


@dataclass
class Perjalanan:
    """Concept: Perjalanan (root concept)"""
    tujuan: str
    tanggalMulai: str
    tanggalSelesai: str
    aktivitas: List[Aktivitas] = field(default_factory=list)
    transportasi: List[Transportasi] = field(default_factory=list)
    akomodasi: List[Akomodasi] = field(default_factory=list)
    
    def __str__(self):
        return f"Perjalanan ke {self.tujuan} ({self.tanggalMulai} - {self.tanggalSelesai})"
    
    def add_aktivitas(self, aktivitas: Aktivitas):
        """Menambahkan aktivitas ke perjalanan"""
        self.aktivitas.append(aktivitas)
    
    def add_transportasi(self, transportasi: Transportasi):
        """Menambahkan transportasi ke perjalanan"""
        self.transportasi.append(transportasi)
    
    def add_akomodasi(self, akomodasi: Akomodasi):
        """Menambahkan akomodasi ke perjalanan"""
        self.akomodasi.append(akomodasi)
