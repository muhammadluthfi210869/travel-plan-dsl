# Generated from TravelPlan.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .TravelPlanParser import TravelPlanParser
else:
    from TravelPlanParser import TravelPlanParser

# This class defines a complete generic visitor for a parse tree produced by TravelPlanParser.

class TravelPlanVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by TravelPlanParser#program.
    def visitProgram(self, ctx:TravelPlanParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TravelPlanParser#perjalanan.
    def visitPerjalanan(self, ctx:TravelPlanParser.PerjalananContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TravelPlanParser#aktivitas.
    def visitAktivitas(self, ctx:TravelPlanParser.AktivitasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TravelPlanParser#transportasi.
    def visitTransportasi(self, ctx:TravelPlanParser.TransportasiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TravelPlanParser#akomodasi.
    def visitAkomodasi(self, ctx:TravelPlanParser.AkomodasiContext):
        return self.visitChildren(ctx)



del TravelPlanParser