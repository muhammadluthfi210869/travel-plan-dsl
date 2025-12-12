"""
Visitor untuk mengkonversi ANTLR parse tree ke Python objects
"""

from parser.TravelPlanParser import TravelPlanParser
from parser.TravelPlanVisitor import TravelPlanVisitor
from src.model import Perjalanan, Aktivitas, Transportasi, Akomodasi


class TravelPlanDSLVisitor(TravelPlanVisitor):
    """
    Visitor yang mengkonversi parse tree ANTLR menjadi Python objects
    """
    
    def visitProgram(self, ctx: TravelPlanParser.ProgramContext):
        """Visit root program node"""
        return self.visit(ctx.perjalanan())
    
    def visitPerjalanan(self, ctx: TravelPlanParser.PerjalananContext):
        """Visit Perjalanan node dan buat object Perjalanan"""
        # Extract properties
        tujuan = ctx.tujuan.text.strip()
        tanggal_mulai = ctx.tanggalMulai.text.strip()
        tanggal_selesai = ctx.tanggalSelesai.text.strip()
        
        # Buat object Perjalanan
        perjalanan = Perjalanan(
            tujuan=tujuan,
            tanggalMulai=tanggal_mulai,
            tanggalSelesai=tanggal_selesai
        )
        
        # Process children (aktivitas, transportasi, akomodasi)
        for child in ctx.children:
            if isinstance(child, TravelPlanParser.AktivitasContext):
                aktivitas = self.visitAktivitas(child)
                perjalanan.add_aktivitas(aktivitas)
            elif isinstance(child, TravelPlanParser.TransportasiContext):
                transportasi = self.visitTransportasi(child)
                perjalanan.add_transportasi(transportasi)
            elif isinstance(child, TravelPlanParser.AkomodasiContext):
                akomodasi = self.visitAkomodasi(child)
                perjalanan.add_akomodasi(akomodasi)
        
        return perjalanan
    
    def visitAktivitas(self, ctx: TravelPlanParser.AktivitasContext):
        """Visit Aktivitas node dan buat object Aktivitas"""
        nama_kegiatan = ctx.namaKegiatan.text.strip()
        waktu_mulai = ctx.waktuMulai.text.strip()
        durasi = int(ctx.durasi.text.strip())  # Cast to int for type safety
        
        return Aktivitas(
            namaKegiatan=nama_kegiatan,
            waktuMulai=waktu_mulai,
            durasi=durasi
        )
    
    def visitTransportasi(self, ctx: TravelPlanParser.TransportasiContext):
        """Visit Transportasi node dan buat object Transportasi"""
        jenis_kendaraan = ctx.jenisKendaraan.text.strip()
        detail = ctx.detail.text.strip()
        waktu_berangkat = ctx.waktuBerangkat.text.strip()
        waktu_tiba = ctx.waktuTiba.text.strip()
        
        return Transportasi(
            jenisKendaraan=jenis_kendaraan,
            detail=detail,
            waktuBerangkat=waktu_berangkat,
            waktuTiba=waktu_tiba
        )
    
    def visitAkomodasi(self, ctx: TravelPlanParser.AkomodasiContext):
        """Visit Akomodasi node dan buat object Akomodasi"""
        nama_hotel = ctx.namaHotel.text.strip()
        alamat = ctx.alamat.text.strip()
        check_in = ctx.checkIn.text.strip()
        check_out = ctx.checkOut.text.strip()
        
        return Akomodasi(
            namaHotel=nama_hotel,
            alamat=alamat,
            checkIn=check_in,
            checkOut=check_out
        )
