"""
JSON Generator untuk DSL Perencanaan Perjalanan
Menghasilkan output JSON dari model Perjalanan
"""

import json
from src.model import Perjalanan, Aktivitas, Transportasi, Akomodasi


class JSONGenerator:
    """
    Generator untuk menghasilkan JSON dari Perjalanan
    """
    
    def generate(self, perjalanan: Perjalanan, pretty: bool = True) -> str:
        """
        Generate JSON string dari object Perjalanan
        
        Args:
            perjalanan: Object Perjalanan
            pretty: Jika True, format JSON dengan indentasi
        
        Returns:
            JSON string
        """
        data = {
            "perjalanan": {
                "tujuan": perjalanan.tujuan,
                "tanggalMulai": perjalanan.tanggalMulai,
                "tanggalSelesai": perjalanan.tanggalSelesai,
                "aktivitas": [
                    self._aktivitas_to_dict(a) for a in perjalanan.aktivitas
                ],
                "transportasi": [
                    self._transportasi_to_dict(t) for t in perjalanan.transportasi
                ],
                "akomodasi": [
                    self._akomodasi_to_dict(a) for a in perjalanan.akomodasi
                ]
            }
        }
        
        if pretty:
            return json.dumps(data, indent=2, ensure_ascii=False)
        else:
            return json.dumps(data, ensure_ascii=False)
    
    def _aktivitas_to_dict(self, aktivitas: Aktivitas) -> dict:
        """Convert Aktivitas object ke dictionary"""
        return {
            "namaKegiatan": aktivitas.namaKegiatan,
            "waktuMulai": aktivitas.waktuMulai,
            "durasi": aktivitas.durasi
        }
    
    def _transportasi_to_dict(self, transportasi: Transportasi) -> dict:
        """Convert Transportasi object ke dictionary"""
        return {
            "jenisKendaraan": transportasi.jenisKendaraan,
            "detail": transportasi.detail,
            "waktuBerangkat": transportasi.waktuBerangkat,
            "waktuTiba": transportasi.waktuTiba
        }
    
    def _akomodasi_to_dict(self, akomodasi: Akomodasi) -> dict:
        """Convert Akomodasi object ke dictionary"""
        return {
            "namaHotel": akomodasi.namaHotel,
            "alamat": akomodasi.alamat,
            "checkIn": akomodasi.checkIn,
            "checkOut": akomodasi.checkOut
        }
    
    def save_to_file(self, perjalanan: Perjalanan, filename: str, pretty: bool = True):
        """
        Generate dan simpan JSON ke file
        
        Args:
            perjalanan: Object Perjalanan
            filename: Nama file output
            pretty: Jika True, format JSON dengan indentasi
        """
        json_output = self.generate(perjalanan, pretty)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(json_output)
        print(f"[OK] JSON berhasil disimpan ke: {filename}")
