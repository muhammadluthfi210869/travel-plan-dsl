"""
Validator untuk DSL Perencanaan Perjalanan
Melakukan validasi constraints sesuai spesifikasi
"""

import re
from datetime import datetime
from typing import List, Tuple
from src.model import Perjalanan


class ValidationError:
    """Class untuk merepresentasikan error validasi"""
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
    
    def __str__(self):
        return f"[X] [{self.field}] {self.message}"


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
        # Reset error list untuk validasi baru
        self.errors = []
        
        # Validasi info perjalanan utama (tujuan, tanggal)
        self._validate_perjalanan(perjalanan)
        
        # Validasi setiap aktivitas yang direncanakan
        for idx, aktivitas in enumerate(perjalanan.aktivitas):
            self._validate_aktivitas(aktivitas, idx)
        
        # Validasi setiap transportasi yang digunakan
        for idx, transportasi in enumerate(perjalanan.transportasi):
            self._validate_transportasi(transportasi, idx)
        
        # Validasi setiap akomodasi yang dipesan
        for idx, akomodasi in enumerate(perjalanan.akomodasi):
            self._validate_akomodasi(akomodasi, idx)
        
        # Return true jika tidak ada error
        is_valid = len(self.errors) == 0
        return is_valid, self.errors
    
    def _validate_perjalanan(self, perjalanan: Perjalanan):
        """Validasi properties Perjalanan"""
        # Validasi tujuan tidak kosong
        if not perjalanan.tujuan or perjalanan.tujuan.strip() == "":
            self.errors.append(ValidationError(
                "Perjalanan.tujuan",
                "Tujuan perjalanan tidak boleh kosong"
            ))
        
        # Validasi rentang tanggal (mulai <= selesai)
        try:
            # Parse tanggal dengan berbagai format yang didukung
            tanggal_mulai = self._parse_date(perjalanan.tanggalMulai)
            tanggal_selesai = self._parse_date(perjalanan.tanggalSelesai)
            
            # Cek apakah kedua tanggal berhasil di-parse
            if tanggal_mulai and tanggal_selesai:
                # Tanggal mulai tidak boleh setelah tanggal selesai
                if tanggal_mulai > tanggal_selesai:
                    self.errors.append(ValidationError(
                        "RENTANG TANGGAL",
                        f"Tanggal selesai '{perjalanan.tanggalSelesai}' TIDAK BOLEH lebih awal dari tanggal mulai '{perjalanan.tanggalMulai}'. Rentang tanggal tidak valid!"
                    ))
            elif not tanggal_mulai:
                # Error jika tanggal mulai tidak valid
                self.errors.append(ValidationError(
                    "Perjalanan.tanggalMulai",
                    f"Format tanggal mulai tidak valid: '{perjalanan.tanggalMulai}'"
                ))
            elif not tanggal_selesai:
                # Error jika tanggal selesai tidak valid
                self.errors.append(ValidationError(
                    "Perjalanan.tanggalSelesai",
                    f"Format tanggal selesai tidak valid: '{perjalanan.tanggalSelesai}'"
                ))
        except Exception as e:
            # Handle unexpected error saat parsing tanggal
            self.errors.append(ValidationError(
                "Perjalanan.tanggal",
                f"Error parsing tanggal: {str(e)}"
            ))
    
    def _validate_aktivitas(self, aktivitas, idx: int):
        """Validasi Aktivitas"""
        # Deteksi nama aktivitas yang mencurigakan (semantic check)
        if self._has_suspicious_pattern(aktivitas.namaKegiatan):
            self.errors.append(ValidationError(
                f"SEMANTIC ERROR - Aktivitas[{idx+1}]",
                f"Nama aktivitas '{aktivitas.namaKegiatan}' mengandung angka atau karakter mencurigakan. Gunakan nama yang natural."
            ))
        
        # Validasi tipe data durasi harus integer
        if not isinstance(aktivitas.durasi, int):
            self.errors.append(ValidationError(
                f"Aktivitas[{idx+1}]: {aktivitas.namaKegiatan}",
                f"Durasi harus berupa angka bulat, bukan '{aktivitas.durasi}'"
            ))
        # Validasi nilai durasi harus positif
        elif aktivitas.durasi <= 0:
            self.errors.append(ValidationError(
                f"DURASI AKTIVITAS[{idx+1}]: {aktivitas.namaKegiatan}",
                f"Durasi harus POSITIF (lebih besar dari 0 menit). Nilai saat ini: {aktivitas.durasi} menit"
            ))
        
        # Validasi format waktu mulai (HH:MM)
        if not self._is_valid_time(aktivitas.waktuMulai):
            self.errors.append(ValidationError(
                f"Aktivitas[{idx+1}]: {aktivitas.namaKegiatan}",
                f"Format waktu mulai tidak valid: '{aktivitas.waktuMulai}'. Gunakan format HH:MM (contoh: 09:00)"
            ))
    
    def _validate_transportasi(self, transportasi, idx: int):
        """Validasi Transportasi"""
        # Deteksi jenis kendaraan yang mencurigakan (semantic check)
        if self._has_suspicious_pattern(transportasi.jenisKendaraan):
            self.errors.append(ValidationError(
                f"SEMANTIC ERROR - Transportasi[{idx+1}]",
                f"Jenis kendaraan '{transportasi.jenisKendaraan}' mengandung angka atau karakter mencurigakan. Contoh yang benar: 'Mobil', 'Kereta Api', 'Pesawat'."
            ))
        
        # Validasi logika waktu perjalanan
        try:
            # Parse waktu berangkat dan tiba
            waktu_berangkat = self._parse_time(transportasi.waktuBerangkat)
            waktu_tiba = self._parse_time(transportasi.waktuTiba)
            
            # Cek apakah kedua waktu berhasil di-parse
            if waktu_berangkat and waktu_tiba:
                # Waktu tiba tidak boleh lebih awal dari waktu berangkat
                if waktu_berangkat >= waktu_tiba:
                    self.errors.append(ValidationError(
                        f"WAKTU TRANSPORTASI[{idx+1}]: {transportasi.jenisKendaraan}",
                        f"Waktu tiba '{transportasi.waktuTiba}' TIDAK BOLEH lebih awal atau sama dengan waktu berangkat '{transportasi.waktuBerangkat}'. Perjalanan tidak logis!"
                    ))
            elif not waktu_berangkat:
                # Error jika waktu berangkat tidak valid
                self.errors.append(ValidationError(
                    f"Transportasi[{idx+1}]: {transportasi.jenisKendaraan}",
                    f"Format waktu berangkat tidak valid: '{transportasi.waktuBerangkat}'. Gunakan format HH:MM"
                ))
            elif not waktu_tiba:
                # Error jika waktu tiba tidak valid
                self.errors.append(ValidationError(
                    f"Transportasi[{idx+1}]: {transportasi.jenisKendaraan}",
                    f"Format waktu tiba tidak valid: '{transportasi.waktuTiba}'. Gunakan format HH:MM"
                ))
        except Exception as e:
            # Handle unexpected error saat parsing waktu
            self.errors.append(ValidationError(
                f"Transportasi[{idx+1}]: {transportasi.jenisKendaraan}",
                f"Error parsing waktu: {str(e)}"
            ))
    
    def _validate_akomodasi(self, akomodasi, idx: int):
        """Validasi Akomodasi"""
        # Validasi logika waktu check-in dan check-out
        try:
            # Parse waktu check-in dan check-out
            check_in = self._parse_time(akomodasi.checkIn)
            check_out = self._parse_time(akomodasi.checkOut)
            
            # Cek apakah kedua waktu berhasil di-parse
            if check_in and check_out:
                # Waktu check-out harus setelah check-in
                if check_in > check_out:
                    self.errors.append(ValidationError(
                        f"WAKTU AKOMODASI[{idx+1}]: {akomodasi.namaHotel}",
                        f"Waktu check-out '{akomodasi.checkOut}' HARUS setelah waktu check-in '{akomodasi.checkIn}'. Jadwal tidak logis!"
                    ))
            elif not check_in:
                # Error jika waktu check-in tidak valid
                self.errors.append(ValidationError(
                    f"Akomodasi[{idx+1}]: {akomodasi.namaHotel}",
                    f"Format waktu check-in tidak valid: '{akomodasi.checkIn}'. Gunakan format HH:MM"
                ))
            elif not check_out:
                # Error jika waktu check-out tidak valid
                self.errors.append(ValidationError(
                    f"Akomodasi[{idx+1}]: {akomodasi.namaHotel}",
                    f"Format waktu check-out tidak valid: '{akomodasi.checkOut}'. Gunakan format HH:MM"
                ))
        except Exception as e:
            # Handle unexpected error saat parsing waktu
            self.errors.append(ValidationError(
                f"Akomodasi[{idx+1}]: {akomodasi.namaHotel}",
                f"Error parsing waktu: {str(e)}"
            ))
    
    def _parse_date(self, date_str: str):
        """Parse string tanggal ke datetime object"""
        # Daftar format tanggal yang didukung
        formats = [
            "%d %B %Y",      # 25 Desember 2025
            "%d-%m-%Y",      # 25-12-2025
            "%d/%m/%Y",      # 25/12/2025
            "%Y-%m-%d",      # 2025-12-25
        ]
        
        # Konversi nama bulan dari Bahasa Indonesia ke Inggris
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
        
        # Coba parse dengan setiap format sampai berhasil
        for fmt in formats:
            try:
                return datetime.strptime(date_str.strip(), fmt)
            except ValueError:
                continue
        
        # Return None jika semua format gagal
        return None
    
    def _parse_time(self, time_str: str):
        """Parse string waktu ke datetime object"""
        try:
            return datetime.strptime(time_str.strip(), "%H:%M")
        except ValueError:
            return None
    
    def _has_suspicious_pattern(self, text: str) -> bool:
        """
        Deteksi pattern mencurigakan dalam nama:
        - Angka di tengah kata (P3s4w4t, B4ndung)
        - Terlalu banyak angka
        """
        if not text:
            return False
        
        # Deteksi angka mixed dengan huruf (contoh: P3s4w4t)
        mixed_pattern = re.search(r'[a-zA-Z]+\d+[a-zA-Z]+|[a-zA-Z]*\d+[a-zA-Z]+\d+', text)
        if mixed_pattern:
            return True
        
        # Deteksi jika lebih dari 30% adalah angka
        digit_count = sum(c.isdigit() for c in text)
        if len(text) > 0 and (digit_count / len(text)) > 0.3:
            return True
        
        return False
    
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
