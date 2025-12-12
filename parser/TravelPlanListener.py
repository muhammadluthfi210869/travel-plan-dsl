# Generated from TravelPlan.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .TravelPlanParser import TravelPlanParser
else:
    from TravelPlanParser import TravelPlanParser

# This class defines a complete listener for a parse tree produced by TravelPlanParser.
class TravelPlanListener(ParseTreeListener):

    # Enter a parse tree produced by TravelPlanParser#program.
    def enterProgram(self, ctx:TravelPlanParser.ProgramContext):
        pass

    # Exit a parse tree produced by TravelPlanParser#program.
    def exitProgram(self, ctx:TravelPlanParser.ProgramContext):
        pass


    # Enter a parse tree produced by TravelPlanParser#perjalanan.
    def enterPerjalanan(self, ctx:TravelPlanParser.PerjalananContext):
        pass

    # Exit a parse tree produced by TravelPlanParser#perjalanan.
    def exitPerjalanan(self, ctx:TravelPlanParser.PerjalananContext):
        pass


    # Enter a parse tree produced by TravelPlanParser#aktivitas.
    def enterAktivitas(self, ctx:TravelPlanParser.AktivitasContext):
        pass

    # Exit a parse tree produced by TravelPlanParser#aktivitas.
    def exitAktivitas(self, ctx:TravelPlanParser.AktivitasContext):
        pass


    # Enter a parse tree produced by TravelPlanParser#transportasi.
    def enterTransportasi(self, ctx:TravelPlanParser.TransportasiContext):
        pass

    # Exit a parse tree produced by TravelPlanParser#transportasi.
    def exitTransportasi(self, ctx:TravelPlanParser.TransportasiContext):
        pass


    # Enter a parse tree produced by TravelPlanParser#akomodasi.
    def enterAkomodasi(self, ctx:TravelPlanParser.AkomodasiContext):
        pass

    # Exit a parse tree produced by TravelPlanParser#akomodasi.
    def exitAkomodasi(self, ctx:TravelPlanParser.AkomodasiContext):
        pass



del TravelPlanParser