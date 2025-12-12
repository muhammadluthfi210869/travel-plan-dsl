"""
Validator untuk DSL Perencanaan Perjalanan
Melakukan validasi constraints sesuai spesifikasi
"""

from datetime import datetime
from typing import List, Tuple
from src.model import Perjalanan


class ValidationError:
    """Class untuk merepresentasikan error validasi"""
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
    
    def __str__(self):
        return f"❌ [{self.field}] {self.message}"


class TravelPlanValidator:
    """
    Validator untuk memvalidasi Perjalanan sesuai constraints:
    1. tujuan tidak boleh kosong
    2. tanggalMulai ≤ tanggalSelesai
    3. waktuBerangkat < waktuTiba
    4. durasi harus angka
    5. check-in ≤ check-out
    """
    
    def __init__(self):
        self.errors: List[ValidationError] = []
    
    def validate(self, perjalanan: Perjalanan) -> Tuple[bool, List[ValidationError]]:
        """
        Validasi object Perjalanan
        Returns: (is_valid, list_of_errors)
        """
        self.errors = []
        
        # Validasi Perjalanan
        self._validate_perjalanan(perjalanan)
        
        # Validasi Aktivitas
        for idx, aktivitas in enumerate(perjalanan.aktivitas):
            self._validate_aktivitas(aktivitas, idx)
        
        # Validasi Transportasi
        for idx, transportasi in enumerate(perjalanan.transportasi):
            self._validate_transportasi(transportasi, idx)
        
        # Validasi Akomodasi
        for idx, akomodasi in enumerate(perjalanan.akomodasi):
            self._validate_akomodasi(akomodasi, idx)
        
        is_valid = len(self.errors) == 0
        return is_valid, self.errors
    
    def _validate_perjalanan(self, perjalanan: Perjalanan):
        """Validasi properties Perjalanan"""
        # Constraint 1: tujuan tidak boleh kosong
        if not perjalanan.tujuan or perjalanan.tujuan.strip() == "":
            self.errors.append(ValidationError(
                "Perjalanan.tujuan",
                "Tujuan tidak boleh kosong"
            ))
        
        # Constraint 2: tanggalMulai ≤ tanggalSelesai
        try:
            # Coba parse berbagai format tanggal
            tanggal_mulai = self._parse_date(perjalanan.tanggalMulai)
            tanggal_selesai = self._parse_date(perjalanan.tanggalSelesai)
            
            if tanggal_mulai and tanggal_selesai:
                if tanggal_mulai > tanggal_selesai:
                    self.errors.append(ValidationError(
                        "Perjalanan.tanggal",
                        f"Tanggal mulai ({perjalanan.tanggalMulai}) harus sebelum atau sama dengan tanggal selesai ({perjalanan.tanggalSelesai})"
                    ))
        except Exception as e:
            self.errors.append(ValidationError(
                "Perjalanan.tanggal",
                f"Format tanggal tidak valid: {str(e)}"
            ))
    
    def _validate_aktivitas(self, aktivitas, idx: int):
        """Validasi Aktivitas"""
        # Constraint 4: durasi harus integer positif
        if not isinstance(aktivitas.durasi, int):
            self.errors.append(ValidationError(
                f"Aktivitas[{idx}].durasi",
                f"Durasi harus berupa integer (nilai: {aktivitas.durasi})"
            ))
        elif aktivitas.durasi <= 0:
            self.errors.append(ValidationError(
                f"Aktivitas[{idx}].durasi",
                f"Durasi harus lebih dari 0 (nilai: {aktivitas.durasi})"
            ))
        
        # Validasi waktu mulai
        if not self._is_valid_time(aktivitas.waktuMulai):
            self.errors.append(ValidationError(
                f"Aktivitas[{idx}].waktuMulai",
                f"Format waktu tidak valid: {aktivitas.waktuMulai}"
            ))
    
    def _validate_transportasi(self, transportasi, idx: int):
        """Validasi Transportasi"""
        # Constraint 3: waktuBerangkat < waktuTiba
        try:
            waktu_berangkat = self._parse_time(transportasi.waktuBerangkat)
            waktu_tiba = self._parse_time(transportasi.waktuTiba)
            
            if waktu_berangkat and waktu_tiba:
                if waktu_berangkat >= waktu_tiba:
                    self.errors.append(ValidationError(
                        f"Transportasi[{idx}].waktu",
                        f"Waktu berangkat ({transportasi.waktuBerangkat}) harus sebelum waktu tiba ({transportasi.waktuTiba})"
                    ))
        except Exception as e:
            self.errors.append(ValidationError(
                f"Transportasi[{idx}].waktu",
                f"Format waktu tidak valid: {str(e)}"
            ))
    
    def _validate_akomodasi(self, akomodasi, idx: int):
        """Validasi Akomodasi"""
        # Constraint 5: check-in ≤ check-out
        try:
            check_in = self._parse_time(akomodasi.checkIn)
            check_out = self._parse_time(akomodasi.checkOut)
            
            if check_in and check_out:
                if check_in > check_out:
                    self.errors.append(ValidationError(
                        f"Akomodasi[{idx}].waktu",
                        f"Check-in ({akomodasi.checkIn}) harus sebelum atau sama dengan check-out ({akomodasi.checkOut})"
                    ))
        except Exception as e:
            self.errors.append(ValidationError(
                f"Akomodasi[{idx}].waktu",
                f"Format waktu tidak valid: {str(e)}"
            ))
    
    def _parse_date(self, date_str: str):
        """Parse string tanggal ke datetime object"""
        # Coba berbagai format
        formats = [
            "%d %B %Y",      # 25 Desember 2025
            "%d-%m-%Y",      # 25-12-2025
            "%d/%m/%Y",      # 25/12/2025
            "%Y-%m-%d",      # 2025-12-25
        ]
        
        # Mapping bulan Indonesia ke Inggris
        date_str = date_str.replace("Januari", "January")
        date_str = date_str.replace("Februari", "February")
        date_str = date_str.replace("Maret", "March")
        date_str = date_str.replace("April", "April")
        date_str = date_str.replace("Mei", "May")
        date_str = date_str.replace("Juni", "June")
        date_str = date_str.replace("Juli", "July")
        date_str = date_str.replace("Agustus", "August")
        date_str = date_str.replace("September", "September")
        date_str = date_str.replace("Oktober", "October")
        date_str = date_str.replace("November", "November")
        date_str = date_str.replace("Desember", "December")
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str.strip(), fmt)
            except ValueError:
                continue
        
        return None
    
    def _parse_time(self, time_str: str):
        """Parse string waktu ke datetime object"""
        try:
            return datetime.strptime(time_str.strip(), "%H:%M")
        except ValueError:
            return None
    
    def _is_valid_time(self, time_str: str) -> bool:
        """Check apakah format waktu valid"""
        return self._parse_time(time_str) is not None
    
    def print_errors(self):
        """Print semua error validasi"""
        if not self.errors:
            print("✅ Validasi berhasil! Tidak ada error.")
        else:
            print(f"\n⚠️  Ditemukan {len(self.errors)} error validasi:\n")
            for error in self.errors:
                print(f"  {error}")
