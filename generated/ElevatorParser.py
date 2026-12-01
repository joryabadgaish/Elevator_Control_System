# Generated from C:/Users/jawah/PycharmProjects/Elevator_Control_System/Elevator.g4 by ANTLR 4.13.2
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
        4,1,14,105,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,1,0,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,3,
        1,30,8,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,2,40,8,2,1,3,1,3,1,3,
        1,3,1,3,1,3,1,3,1,3,3,3,50,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,
        4,60,8,4,1,5,1,5,1,5,1,5,1,5,1,5,1,6,1,6,5,6,70,8,6,10,6,12,6,73,
        9,6,1,6,1,6,1,6,1,6,1,6,1,6,1,7,1,7,5,7,83,8,7,10,7,12,7,86,9,7,
        1,7,1,7,1,7,1,7,1,7,1,7,1,8,1,8,1,8,1,8,5,8,98,8,8,10,8,12,8,101,
        9,8,1,8,1,8,1,8,0,0,9,0,2,4,6,8,10,12,14,16,0,0,109,0,18,1,0,0,0,
        2,29,1,0,0,0,4,39,1,0,0,0,6,49,1,0,0,0,8,59,1,0,0,0,10,61,1,0,0,
        0,12,71,1,0,0,0,14,84,1,0,0,0,16,93,1,0,0,0,18,19,5,1,0,0,19,20,
        5,2,0,0,20,21,3,2,1,0,21,22,5,0,0,1,22,1,1,0,0,0,23,24,5,3,0,0,24,
        30,3,4,2,0,25,26,5,4,0,0,26,30,3,6,3,0,27,28,5,5,0,0,28,30,3,8,4,
        0,29,23,1,0,0,0,29,25,1,0,0,0,29,27,1,0,0,0,30,3,1,0,0,0,31,32,5,
        4,0,0,32,40,3,12,6,0,33,34,5,5,0,0,34,40,3,12,6,0,35,36,5,10,0,0,
        36,37,5,2,0,0,37,40,3,4,2,0,38,40,3,10,5,0,39,31,1,0,0,0,39,33,1,
        0,0,0,39,35,1,0,0,0,39,38,1,0,0,0,40,5,1,0,0,0,41,42,5,3,0,0,42,
        50,3,12,6,0,43,44,5,5,0,0,44,50,3,12,6,0,45,46,5,10,0,0,46,47,5,
        2,0,0,47,50,3,6,3,0,48,50,3,10,5,0,49,41,1,0,0,0,49,43,1,0,0,0,49,
        45,1,0,0,0,49,48,1,0,0,0,50,7,1,0,0,0,51,52,5,3,0,0,52,60,3,12,6,
        0,53,54,5,4,0,0,54,60,3,12,6,0,55,56,5,10,0,0,56,57,5,2,0,0,57,60,
        3,8,4,0,58,60,3,10,5,0,59,51,1,0,0,0,59,53,1,0,0,0,59,55,1,0,0,0,
        59,58,1,0,0,0,60,9,1,0,0,0,61,62,5,11,0,0,62,63,5,6,0,0,63,64,3,
        16,8,0,64,65,5,2,0,0,65,66,5,9,0,0,66,11,1,0,0,0,67,68,5,10,0,0,
        68,70,5,2,0,0,69,67,1,0,0,0,70,73,1,0,0,0,71,69,1,0,0,0,71,72,1,
        0,0,0,72,74,1,0,0,0,73,71,1,0,0,0,74,75,5,11,0,0,75,76,5,6,0,0,76,
        77,3,16,8,0,77,78,5,2,0,0,78,79,3,14,7,0,79,13,1,0,0,0,80,81,5,10,
        0,0,81,83,5,2,0,0,82,80,1,0,0,0,83,86,1,0,0,0,84,82,1,0,0,0,84,85,
        1,0,0,0,85,87,1,0,0,0,86,84,1,0,0,0,87,88,5,11,0,0,88,89,5,6,0,0,
        89,90,3,16,8,0,90,91,5,2,0,0,91,92,5,9,0,0,92,15,1,0,0,0,93,99,5,
        7,0,0,94,95,5,12,0,0,95,96,5,13,0,0,96,98,5,7,0,0,97,94,1,0,0,0,
        98,101,1,0,0,0,99,97,1,0,0,0,99,100,1,0,0,0,100,102,1,0,0,0,101,
        99,1,0,0,0,102,103,5,8,0,0,103,17,1,0,0,0,7,29,39,49,59,71,84,99
    ]

class ElevatorParser ( Parser ):

    grammarFileName = "Elevator.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'c'", "'o'", "'s1'", "'s2'", "'s3'", 
                     "'d'", "'m'", "'a'", "'x'", "'b'", "'v'", "'t'", "'z'" ]

    symbolicNames = [ "<INVALID>", "CALL", "OPEN", "FLOOR_1", "FLOOR_2", 
                      "FLOOR_3", "CLOSE", "MOVE", "ARRIVE", "EXIT", "OBSTRUCTION", 
                      "CLEAR", "EMERGENCY", "RESET", "WS" ]

    RULE_trip = 0
    RULE_floorSelection = 1
    RULE_afterFloor1 = 2
    RULE_afterFloor2 = 3
    RULE_afterFloor3 = 4
    RULE_singleDestination = 5
    RULE_twoDestinations = 6
    RULE_secondDestination = 7
    RULE_movement = 8

    ruleNames =  [ "trip", "floorSelection", "afterFloor1", "afterFloor2", 
                   "afterFloor3", "singleDestination", "twoDestinations", 
                   "secondDestination", "movement" ]

    EOF = Token.EOF
    CALL=1
    OPEN=2
    FLOOR_1=3
    FLOOR_2=4
    FLOOR_3=5
    CLOSE=6
    MOVE=7
    ARRIVE=8
    EXIT=9
    OBSTRUCTION=10
    CLEAR=11
    EMERGENCY=12
    RESET=13
    WS=14

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class TripContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CALL(self):
            return self.getToken(ElevatorParser.CALL, 0)

        def OPEN(self):
            return self.getToken(ElevatorParser.OPEN, 0)

        def floorSelection(self):
            return self.getTypedRuleContext(ElevatorParser.FloorSelectionContext,0)


        def EOF(self):
            return self.getToken(ElevatorParser.EOF, 0)

        def getRuleIndex(self):
            return ElevatorParser.RULE_trip

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTrip" ):
                listener.enterTrip(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTrip" ):
                listener.exitTrip(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTrip" ):
                return visitor.visitTrip(self)
            else:
                return visitor.visitChildren(self)




    def trip(self):

        localctx = ElevatorParser.TripContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_trip)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 18
            self.match(ElevatorParser.CALL)
            self.state = 19
            self.match(ElevatorParser.OPEN)
            self.state = 20
            self.floorSelection()
            self.state = 21
            self.match(ElevatorParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FloorSelectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FLOOR_1(self):
            return self.getToken(ElevatorParser.FLOOR_1, 0)

        def afterFloor1(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor1Context,0)


        def FLOOR_2(self):
            return self.getToken(ElevatorParser.FLOOR_2, 0)

        def afterFloor2(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor2Context,0)


        def FLOOR_3(self):
            return self.getToken(ElevatorParser.FLOOR_3, 0)

        def afterFloor3(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor3Context,0)


        def getRuleIndex(self):
            return ElevatorParser.RULE_floorSelection

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFloorSelection" ):
                listener.enterFloorSelection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFloorSelection" ):
                listener.exitFloorSelection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFloorSelection" ):
                return visitor.visitFloorSelection(self)
            else:
                return visitor.visitChildren(self)




    def floorSelection(self):

        localctx = ElevatorParser.FloorSelectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_floorSelection)
        try:
            self.state = 29
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 23
                self.match(ElevatorParser.FLOOR_1)
                self.state = 24
                self.afterFloor1()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 25
                self.match(ElevatorParser.FLOOR_2)
                self.state = 26
                self.afterFloor2()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 27
                self.match(ElevatorParser.FLOOR_3)
                self.state = 28
                self.afterFloor3()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AfterFloor1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FLOOR_2(self):
            return self.getToken(ElevatorParser.FLOOR_2, 0)

        def twoDestinations(self):
            return self.getTypedRuleContext(ElevatorParser.TwoDestinationsContext,0)


        def FLOOR_3(self):
            return self.getToken(ElevatorParser.FLOOR_3, 0)

        def OBSTRUCTION(self):
            return self.getToken(ElevatorParser.OBSTRUCTION, 0)

        def OPEN(self):
            return self.getToken(ElevatorParser.OPEN, 0)

        def afterFloor1(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor1Context,0)


        def singleDestination(self):
            return self.getTypedRuleContext(ElevatorParser.SingleDestinationContext,0)


        def getRuleIndex(self):
            return ElevatorParser.RULE_afterFloor1

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAfterFloor1" ):
                listener.enterAfterFloor1(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAfterFloor1" ):
                listener.exitAfterFloor1(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAfterFloor1" ):
                return visitor.visitAfterFloor1(self)
            else:
                return visitor.visitChildren(self)




    def afterFloor1(self):

        localctx = ElevatorParser.AfterFloor1Context(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_afterFloor1)
        try:
            self.state = 39
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 31
                self.match(ElevatorParser.FLOOR_2)
                self.state = 32
                self.twoDestinations()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 33
                self.match(ElevatorParser.FLOOR_3)
                self.state = 34
                self.twoDestinations()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 3)
                self.state = 35
                self.match(ElevatorParser.OBSTRUCTION)
                self.state = 36
                self.match(ElevatorParser.OPEN)
                self.state = 37
                self.afterFloor1()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 4)
                self.state = 38
                self.singleDestination()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AfterFloor2Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FLOOR_1(self):
            return self.getToken(ElevatorParser.FLOOR_1, 0)

        def twoDestinations(self):
            return self.getTypedRuleContext(ElevatorParser.TwoDestinationsContext,0)


        def FLOOR_3(self):
            return self.getToken(ElevatorParser.FLOOR_3, 0)

        def OBSTRUCTION(self):
            return self.getToken(ElevatorParser.OBSTRUCTION, 0)

        def OPEN(self):
            return self.getToken(ElevatorParser.OPEN, 0)

        def afterFloor2(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor2Context,0)


        def singleDestination(self):
            return self.getTypedRuleContext(ElevatorParser.SingleDestinationContext,0)


        def getRuleIndex(self):
            return ElevatorParser.RULE_afterFloor2

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAfterFloor2" ):
                listener.enterAfterFloor2(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAfterFloor2" ):
                listener.exitAfterFloor2(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAfterFloor2" ):
                return visitor.visitAfterFloor2(self)
            else:
                return visitor.visitChildren(self)




    def afterFloor2(self):

        localctx = ElevatorParser.AfterFloor2Context(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_afterFloor2)
        try:
            self.state = 49
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 41
                self.match(ElevatorParser.FLOOR_1)
                self.state = 42
                self.twoDestinations()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 43
                self.match(ElevatorParser.FLOOR_3)
                self.state = 44
                self.twoDestinations()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 3)
                self.state = 45
                self.match(ElevatorParser.OBSTRUCTION)
                self.state = 46
                self.match(ElevatorParser.OPEN)
                self.state = 47
                self.afterFloor2()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 4)
                self.state = 48
                self.singleDestination()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AfterFloor3Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FLOOR_1(self):
            return self.getToken(ElevatorParser.FLOOR_1, 0)

        def twoDestinations(self):
            return self.getTypedRuleContext(ElevatorParser.TwoDestinationsContext,0)


        def FLOOR_2(self):
            return self.getToken(ElevatorParser.FLOOR_2, 0)

        def OBSTRUCTION(self):
            return self.getToken(ElevatorParser.OBSTRUCTION, 0)

        def OPEN(self):
            return self.getToken(ElevatorParser.OPEN, 0)

        def afterFloor3(self):
            return self.getTypedRuleContext(ElevatorParser.AfterFloor3Context,0)


        def singleDestination(self):
            return self.getTypedRuleContext(ElevatorParser.SingleDestinationContext,0)


        def getRuleIndex(self):
            return ElevatorParser.RULE_afterFloor3

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAfterFloor3" ):
                listener.enterAfterFloor3(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAfterFloor3" ):
                listener.exitAfterFloor3(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAfterFloor3" ):
                return visitor.visitAfterFloor3(self)
            else:
                return visitor.visitChildren(self)




    def afterFloor3(self):

        localctx = ElevatorParser.AfterFloor3Context(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_afterFloor3)
        try:
            self.state = 59
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                self.enterOuterAlt(localctx, 1)
                self.state = 51
                self.match(ElevatorParser.FLOOR_1)
                self.state = 52
                self.twoDestinations()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 53
                self.match(ElevatorParser.FLOOR_2)
                self.state = 54
                self.twoDestinations()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 3)
                self.state = 55
                self.match(ElevatorParser.OBSTRUCTION)
                self.state = 56
                self.match(ElevatorParser.OPEN)
                self.state = 57
                self.afterFloor3()
                pass
            elif token in [11]:
                self.enterOuterAlt(localctx, 4)
                self.state = 58
                self.singleDestination()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SingleDestinationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLEAR(self):
            return self.getToken(ElevatorParser.CLEAR, 0)

        def CLOSE(self):
            return self.getToken(ElevatorParser.CLOSE, 0)

        def movement(self):
            return self.getTypedRuleContext(ElevatorParser.MovementContext,0)


        def OPEN(self):
            return self.getToken(ElevatorParser.OPEN, 0)

        def EXIT(self):
            return self.getToken(ElevatorParser.EXIT, 0)

        def getRuleIndex(self):
            return ElevatorParser.RULE_singleDestination

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSingleDestination" ):
                listener.enterSingleDestination(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSingleDestination" ):
                listener.exitSingleDestination(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSingleDestination" ):
                return visitor.visitSingleDestination(self)
            else:
                return visitor.visitChildren(self)




    def singleDestination(self):

        localctx = ElevatorParser.SingleDestinationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_singleDestination)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self.match(ElevatorParser.CLEAR)
            self.state = 62
            self.match(ElevatorParser.CLOSE)
            self.state = 63
            self.movement()
            self.state = 64
            self.match(ElevatorParser.OPEN)
            self.state = 65
            self.match(ElevatorParser.EXIT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TwoDestinationsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLEAR(self):
            return self.getToken(ElevatorParser.CLEAR, 0)

        def CLOSE(self):
            return self.getToken(ElevatorParser.CLOSE, 0)

        def movement(self):
            return self.getTypedRuleContext(ElevatorParser.MovementContext,0)


        def OPEN(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.OPEN)
            else:
                return self.getToken(ElevatorParser.OPEN, i)

        def secondDestination(self):
            return self.getTypedRuleContext(ElevatorParser.SecondDestinationContext,0)


        def OBSTRUCTION(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.OBSTRUCTION)
            else:
                return self.getToken(ElevatorParser.OBSTRUCTION, i)

        def getRuleIndex(self):
            return ElevatorParser.RULE_twoDestinations

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTwoDestinations" ):
                listener.enterTwoDestinations(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTwoDestinations" ):
                listener.exitTwoDestinations(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTwoDestinations" ):
                return visitor.visitTwoDestinations(self)
            else:
                return visitor.visitChildren(self)




    def twoDestinations(self):

        localctx = ElevatorParser.TwoDestinationsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_twoDestinations)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==10:
                self.state = 67
                self.match(ElevatorParser.OBSTRUCTION)
                self.state = 68
                self.match(ElevatorParser.OPEN)
                self.state = 73
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 74
            self.match(ElevatorParser.CLEAR)
            self.state = 75
            self.match(ElevatorParser.CLOSE)
            self.state = 76
            self.movement()
            self.state = 77
            self.match(ElevatorParser.OPEN)
            self.state = 78
            self.secondDestination()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SecondDestinationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLEAR(self):
            return self.getToken(ElevatorParser.CLEAR, 0)

        def CLOSE(self):
            return self.getToken(ElevatorParser.CLOSE, 0)

        def movement(self):
            return self.getTypedRuleContext(ElevatorParser.MovementContext,0)


        def OPEN(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.OPEN)
            else:
                return self.getToken(ElevatorParser.OPEN, i)

        def EXIT(self):
            return self.getToken(ElevatorParser.EXIT, 0)

        def OBSTRUCTION(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.OBSTRUCTION)
            else:
                return self.getToken(ElevatorParser.OBSTRUCTION, i)

        def getRuleIndex(self):
            return ElevatorParser.RULE_secondDestination

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSecondDestination" ):
                listener.enterSecondDestination(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSecondDestination" ):
                listener.exitSecondDestination(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSecondDestination" ):
                return visitor.visitSecondDestination(self)
            else:
                return visitor.visitChildren(self)




    def secondDestination(self):

        localctx = ElevatorParser.SecondDestinationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_secondDestination)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==10:
                self.state = 80
                self.match(ElevatorParser.OBSTRUCTION)
                self.state = 81
                self.match(ElevatorParser.OPEN)
                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 87
            self.match(ElevatorParser.CLEAR)
            self.state = 88
            self.match(ElevatorParser.CLOSE)
            self.state = 89
            self.movement()
            self.state = 90
            self.match(ElevatorParser.OPEN)
            self.state = 91
            self.match(ElevatorParser.EXIT)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MovementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MOVE(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.MOVE)
            else:
                return self.getToken(ElevatorParser.MOVE, i)

        def ARRIVE(self):
            return self.getToken(ElevatorParser.ARRIVE, 0)

        def EMERGENCY(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.EMERGENCY)
            else:
                return self.getToken(ElevatorParser.EMERGENCY, i)

        def RESET(self, i:int=None):
            if i is None:
                return self.getTokens(ElevatorParser.RESET)
            else:
                return self.getToken(ElevatorParser.RESET, i)

        def getRuleIndex(self):
            return ElevatorParser.RULE_movement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMovement" ):
                listener.enterMovement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMovement" ):
                listener.exitMovement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMovement" ):
                return visitor.visitMovement(self)
            else:
                return visitor.visitChildren(self)




    def movement(self):

        localctx = ElevatorParser.MovementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_movement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 93
            self.match(ElevatorParser.MOVE)
            self.state = 99
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==12:
                self.state = 94
                self.match(ElevatorParser.EMERGENCY)
                self.state = 95
                self.match(ElevatorParser.RESET)
                self.state = 96
                self.match(ElevatorParser.MOVE)
                self.state = 101
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 102
            self.match(ElevatorParser.ARRIVE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





