# Generated from C:/Users/jawah/PycharmProjects/Elevator_Control_System/Elevator.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ElevatorParser import ElevatorParser
else:
    from ElevatorParser import ElevatorParser

# This class defines a complete generic visitor for a parse tree produced by ElevatorParser.

class ElevatorVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ElevatorParser#trip.
    def visitTrip(self, ctx:ElevatorParser.TripContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#floorSelection.
    def visitFloorSelection(self, ctx:ElevatorParser.FloorSelectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#afterFloor1.
    def visitAfterFloor1(self, ctx:ElevatorParser.AfterFloor1Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#afterFloor2.
    def visitAfterFloor2(self, ctx:ElevatorParser.AfterFloor2Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#afterFloor3.
    def visitAfterFloor3(self, ctx:ElevatorParser.AfterFloor3Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#singleDestination.
    def visitSingleDestination(self, ctx:ElevatorParser.SingleDestinationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#twoDestinations.
    def visitTwoDestinations(self, ctx:ElevatorParser.TwoDestinationsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#secondDestination.
    def visitSecondDestination(self, ctx:ElevatorParser.SecondDestinationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ElevatorParser#movement.
    def visitMovement(self, ctx:ElevatorParser.MovementContext):
        return self.visitChildren(ctx)



del ElevatorParser