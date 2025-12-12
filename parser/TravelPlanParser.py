# Generated from TravelPlan.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,20,67,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,1,0,1,0,1,0,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,5,1,26,8,1,10,1,12,
        1,29,9,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,3,1,3,
        1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,
        1,4,1,4,1,4,1,4,1,4,1,4,1,4,0,0,5,0,2,4,6,8,0,0,64,0,10,1,0,0,0,
        2,13,1,0,0,0,4,30,1,0,0,0,6,40,1,0,0,0,8,53,1,0,0,0,10,11,3,2,1,
        0,11,12,5,0,0,1,12,1,1,0,0,0,13,14,5,1,0,0,14,15,5,15,0,0,15,16,
        5,18,0,0,16,17,5,2,0,0,17,18,5,15,0,0,18,19,5,18,0,0,19,20,5,3,0,
        0,20,21,5,15,0,0,21,27,5,18,0,0,22,26,3,4,2,0,23,26,3,6,3,0,24,26,
        3,8,4,0,25,22,1,0,0,0,25,23,1,0,0,0,25,24,1,0,0,0,26,29,1,0,0,0,
        27,25,1,0,0,0,27,28,1,0,0,0,28,3,1,0,0,0,29,27,1,0,0,0,30,31,5,4,
        0,0,31,32,5,15,0,0,32,33,5,18,0,0,33,34,5,7,0,0,34,35,5,15,0,0,35,
        36,5,16,0,0,36,37,5,8,0,0,37,38,5,15,0,0,38,39,5,17,0,0,39,5,1,0,
        0,0,40,41,5,5,0,0,41,42,5,15,0,0,42,43,5,18,0,0,43,44,5,9,0,0,44,
        45,5,15,0,0,45,46,5,18,0,0,46,47,5,10,0,0,47,48,5,15,0,0,48,49,5,
        16,0,0,49,50,5,11,0,0,50,51,5,15,0,0,51,52,5,16,0,0,52,7,1,0,0,0,
        53,54,5,6,0,0,54,55,5,15,0,0,55,56,5,18,0,0,56,57,5,12,0,0,57,58,
        5,15,0,0,58,59,5,18,0,0,59,60,5,13,0,0,60,61,5,15,0,0,61,62,5,16,
        0,0,62,63,5,14,0,0,63,64,5,15,0,0,64,65,5,16,0,0,65,9,1,0,0,0,2,
        25,27
    ]

class TravelPlanParser ( Parser ):

    grammarFileName = "TravelPlan.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'Perjalanan'", "'Mulai'", "'Selesai'", 
                     "'Aktivitas'", "'Transportasi'", "'Akomodasi'", "'WaktuMulai'", 
                     "'Durasi'", "'Detail'", "'Berangkat'", "'Tiba'", "'Alamat'", 
                     "'CheckIn'", "'CheckOut'", "':'" ]

    symbolicNames = [ "<INVALID>", "PERJALANAN", "MULAI", "SELESAI", "AKTIVITAS", 
                      "TRANSPORTASI", "AKOMODASI", "WAKTU_MULAI", "DURASI", 
                      "DETAIL", "BERANGKAT", "TIBA", "ALAMAT", "CHECKIN", 
                      "CHECKOUT", "COLON", "TIME", "NUMBER", "STRING", "WS", 
                      "COMMENT" ]

    RULE_program = 0
    RULE_perjalanan = 1
    RULE_aktivitas = 2
    RULE_transportasi = 3
    RULE_akomodasi = 4

    ruleNames =  [ "program", "perjalanan", "aktivitas", "transportasi", 
                   "akomodasi" ]

    EOF = Token.EOF
    PERJALANAN=1
    MULAI=2
    SELESAI=3
    AKTIVITAS=4
    TRANSPORTASI=5
    AKOMODASI=6
    WAKTU_MULAI=7
    DURASI=8
    DETAIL=9
    BERANGKAT=10
    TIBA=11
    ALAMAT=12
    CHECKIN=13
    CHECKOUT=14
    COLON=15
    TIME=16
    NUMBER=17
    STRING=18
    WS=19
    COMMENT=20

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def perjalanan(self):
            return self.getTypedRuleContext(TravelPlanParser.PerjalananContext,0)


        def EOF(self):
            return self.getToken(TravelPlanParser.EOF, 0)

        def getRuleIndex(self):
            return TravelPlanParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = TravelPlanParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 10
            self.perjalanan()
            self.state = 11
            self.match(TravelPlanParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PerjalananContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.tujuan = None # Token
            self.tanggalMulai = None # Token
            self.tanggalSelesai = None # Token

        def PERJALANAN(self):
            return self.getToken(TravelPlanParser.PERJALANAN, 0)

        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.COLON)
            else:
                return self.getToken(TravelPlanParser.COLON, i)

        def MULAI(self):
            return self.getToken(TravelPlanParser.MULAI, 0)

        def SELESAI(self):
            return self.getToken(TravelPlanParser.SELESAI, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.STRING)
            else:
                return self.getToken(TravelPlanParser.STRING, i)

        def aktivitas(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TravelPlanParser.AktivitasContext)
            else:
                return self.getTypedRuleContext(TravelPlanParser.AktivitasContext,i)


        def transportasi(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TravelPlanParser.TransportasiContext)
            else:
                return self.getTypedRuleContext(TravelPlanParser.TransportasiContext,i)


        def akomodasi(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TravelPlanParser.AkomodasiContext)
            else:
                return self.getTypedRuleContext(TravelPlanParser.AkomodasiContext,i)


        def getRuleIndex(self):
            return TravelPlanParser.RULE_perjalanan

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPerjalanan" ):
                listener.enterPerjalanan(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPerjalanan" ):
                listener.exitPerjalanan(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPerjalanan" ):
                return visitor.visitPerjalanan(self)
            else:
                return visitor.visitChildren(self)




    def perjalanan(self):

        localctx = TravelPlanParser.PerjalananContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_perjalanan)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 13
            self.match(TravelPlanParser.PERJALANAN)
            self.state = 14
            self.match(TravelPlanParser.COLON)
            self.state = 15
            localctx.tujuan = self.match(TravelPlanParser.STRING)
            self.state = 16
            self.match(TravelPlanParser.MULAI)
            self.state = 17
            self.match(TravelPlanParser.COLON)
            self.state = 18
            localctx.tanggalMulai = self.match(TravelPlanParser.STRING)
            self.state = 19
            self.match(TravelPlanParser.SELESAI)
            self.state = 20
            self.match(TravelPlanParser.COLON)
            self.state = 21
            localctx.tanggalSelesai = self.match(TravelPlanParser.STRING)
            self.state = 27
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 112) != 0):
                self.state = 25
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [4]:
                    self.state = 22
                    self.aktivitas()
                    pass
                elif token in [5]:
                    self.state = 23
                    self.transportasi()
                    pass
                elif token in [6]:
                    self.state = 24
                    self.akomodasi()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 29
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AktivitasContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.namaKegiatan = None # Token
            self.waktuMulai = None # Token
            self.durasi = None # Token

        def AKTIVITAS(self):
            return self.getToken(TravelPlanParser.AKTIVITAS, 0)

        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.COLON)
            else:
                return self.getToken(TravelPlanParser.COLON, i)

        def WAKTU_MULAI(self):
            return self.getToken(TravelPlanParser.WAKTU_MULAI, 0)

        def DURASI(self):
            return self.getToken(TravelPlanParser.DURASI, 0)

        def STRING(self):
            return self.getToken(TravelPlanParser.STRING, 0)

        def TIME(self):
            return self.getToken(TravelPlanParser.TIME, 0)

        def NUMBER(self):
            return self.getToken(TravelPlanParser.NUMBER, 0)

        def getRuleIndex(self):
            return TravelPlanParser.RULE_aktivitas

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAktivitas" ):
                listener.enterAktivitas(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAktivitas" ):
                listener.exitAktivitas(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAktivitas" ):
                return visitor.visitAktivitas(self)
            else:
                return visitor.visitChildren(self)




    def aktivitas(self):

        localctx = TravelPlanParser.AktivitasContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_aktivitas)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 30
            self.match(TravelPlanParser.AKTIVITAS)
            self.state = 31
            self.match(TravelPlanParser.COLON)
            self.state = 32
            localctx.namaKegiatan = self.match(TravelPlanParser.STRING)
            self.state = 33
            self.match(TravelPlanParser.WAKTU_MULAI)
            self.state = 34
            self.match(TravelPlanParser.COLON)
            self.state = 35
            localctx.waktuMulai = self.match(TravelPlanParser.TIME)
            self.state = 36
            self.match(TravelPlanParser.DURASI)
            self.state = 37
            self.match(TravelPlanParser.COLON)
            self.state = 38
            localctx.durasi = self.match(TravelPlanParser.NUMBER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TransportasiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.jenisKendaraan = None # Token
            self.detail = None # Token
            self.waktuBerangkat = None # Token
            self.waktuTiba = None # Token

        def TRANSPORTASI(self):
            return self.getToken(TravelPlanParser.TRANSPORTASI, 0)

        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.COLON)
            else:
                return self.getToken(TravelPlanParser.COLON, i)

        def DETAIL(self):
            return self.getToken(TravelPlanParser.DETAIL, 0)

        def BERANGKAT(self):
            return self.getToken(TravelPlanParser.BERANGKAT, 0)

        def TIBA(self):
            return self.getToken(TravelPlanParser.TIBA, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.STRING)
            else:
                return self.getToken(TravelPlanParser.STRING, i)

        def TIME(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.TIME)
            else:
                return self.getToken(TravelPlanParser.TIME, i)

        def getRuleIndex(self):
            return TravelPlanParser.RULE_transportasi

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTransportasi" ):
                listener.enterTransportasi(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTransportasi" ):
                listener.exitTransportasi(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTransportasi" ):
                return visitor.visitTransportasi(self)
            else:
                return visitor.visitChildren(self)




    def transportasi(self):

        localctx = TravelPlanParser.TransportasiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_transportasi)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.match(TravelPlanParser.TRANSPORTASI)
            self.state = 41
            self.match(TravelPlanParser.COLON)
            self.state = 42
            localctx.jenisKendaraan = self.match(TravelPlanParser.STRING)
            self.state = 43
            self.match(TravelPlanParser.DETAIL)
            self.state = 44
            self.match(TravelPlanParser.COLON)
            self.state = 45
            localctx.detail = self.match(TravelPlanParser.STRING)
            self.state = 46
            self.match(TravelPlanParser.BERANGKAT)
            self.state = 47
            self.match(TravelPlanParser.COLON)
            self.state = 48
            localctx.waktuBerangkat = self.match(TravelPlanParser.TIME)
            self.state = 49
            self.match(TravelPlanParser.TIBA)
            self.state = 50
            self.match(TravelPlanParser.COLON)
            self.state = 51
            localctx.waktuTiba = self.match(TravelPlanParser.TIME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AkomodasiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.namaHotel = None # Token
            self.alamat = None # Token
            self.checkIn = None # Token
            self.checkOut = None # Token

        def AKOMODASI(self):
            return self.getToken(TravelPlanParser.AKOMODASI, 0)

        def COLON(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.COLON)
            else:
                return self.getToken(TravelPlanParser.COLON, i)

        def ALAMAT(self):
            return self.getToken(TravelPlanParser.ALAMAT, 0)

        def CHECKIN(self):
            return self.getToken(TravelPlanParser.CHECKIN, 0)

        def CHECKOUT(self):
            return self.getToken(TravelPlanParser.CHECKOUT, 0)

        def STRING(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.STRING)
            else:
                return self.getToken(TravelPlanParser.STRING, i)

        def TIME(self, i:int=None):
            if i is None:
                return self.getTokens(TravelPlanParser.TIME)
            else:
                return self.getToken(TravelPlanParser.TIME, i)

        def getRuleIndex(self):
            return TravelPlanParser.RULE_akomodasi

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAkomodasi" ):
                listener.enterAkomodasi(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAkomodasi" ):
                listener.exitAkomodasi(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAkomodasi" ):
                return visitor.visitAkomodasi(self)
            else:
                return visitor.visitChildren(self)




    def akomodasi(self):

        localctx = TravelPlanParser.AkomodasiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_akomodasi)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 53
            self.match(TravelPlanParser.AKOMODASI)
            self.state = 54
            self.match(TravelPlanParser.COLON)
            self.state = 55
            localctx.namaHotel = self.match(TravelPlanParser.STRING)
            self.state = 56
            self.match(TravelPlanParser.ALAMAT)
            self.state = 57
            self.match(TravelPlanParser.COLON)
            self.state = 58
            localctx.alamat = self.match(TravelPlanParser.STRING)
            self.state = 59
            self.match(TravelPlanParser.CHECKIN)
            self.state = 60
            self.match(TravelPlanParser.COLON)
            self.state = 61
            localctx.checkIn = self.match(TravelPlanParser.TIME)
            self.state = 62
            self.match(TravelPlanParser.CHECKOUT)
            self.state = 63
            self.match(TravelPlanParser.COLON)
            self.state = 64
            localctx.checkOut = self.match(TravelPlanParser.TIME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





