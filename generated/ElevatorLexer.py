# Generated from C:/Users/jawah/PycharmProjects/Elevator_Control_System/ElevatorLexer.g4 by ANTLR 4.13.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,14,65,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,
        6,7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,
        7,13,1,0,1,0,1,1,1,1,1,2,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,4,1,5,1,5,
        1,6,1,6,1,7,1,7,1,8,1,8,1,9,1,9,1,10,1,10,1,11,1,11,1,12,1,12,1,
        13,4,13,60,8,13,11,13,12,13,61,1,13,1,13,0,0,14,1,1,3,2,5,3,7,4,
        9,5,11,6,13,7,15,8,17,9,19,10,21,11,23,12,25,13,27,14,1,0,1,3,0,
        9,10,13,13,32,32,65,0,1,1,0,0,0,0,3,1,0,0,0,0,5,1,0,0,0,0,7,1,0,
        0,0,0,9,1,0,0,0,0,11,1,0,0,0,0,13,1,0,0,0,0,15,1,0,0,0,0,17,1,0,
        0,0,0,19,1,0,0,0,0,21,1,0,0,0,0,23,1,0,0,0,0,25,1,0,0,0,0,27,1,0,
        0,0,1,29,1,0,0,0,3,31,1,0,0,0,5,33,1,0,0,0,7,36,1,0,0,0,9,39,1,0,
        0,0,11,42,1,0,0,0,13,44,1,0,0,0,15,46,1,0,0,0,17,48,1,0,0,0,19,50,
        1,0,0,0,21,52,1,0,0,0,23,54,1,0,0,0,25,56,1,0,0,0,27,59,1,0,0,0,
        29,30,5,99,0,0,30,2,1,0,0,0,31,32,5,111,0,0,32,4,1,0,0,0,33,34,5,
        115,0,0,34,35,5,49,0,0,35,6,1,0,0,0,36,37,5,115,0,0,37,38,5,50,0,
        0,38,8,1,0,0,0,39,40,5,115,0,0,40,41,5,51,0,0,41,10,1,0,0,0,42,43,
        5,100,0,0,43,12,1,0,0,0,44,45,5,109,0,0,45,14,1,0,0,0,46,47,5,97,
        0,0,47,16,1,0,0,0,48,49,5,120,0,0,49,18,1,0,0,0,50,51,5,98,0,0,51,
        20,1,0,0,0,52,53,5,118,0,0,53,22,1,0,0,0,54,55,5,116,0,0,55,24,1,
        0,0,0,56,57,5,122,0,0,57,26,1,0,0,0,58,60,7,0,0,0,59,58,1,0,0,0,
        60,61,1,0,0,0,61,59,1,0,0,0,61,62,1,0,0,0,62,63,1,0,0,0,63,64,6,
        13,0,0,64,28,1,0,0,0,2,0,61,1,6,0,0
    ]

class ElevatorLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    CALL = 1
    OPEN = 2
    FLOOR_1 = 3
    FLOOR_2 = 4
    FLOOR_3 = 5
    CLOSE = 6
    MOVE = 7
    ARRIVE = 8
    EXIT = 9
    OBSTRUCTION = 10
    CLEAR = 11
    EMERGENCY = 12
    RESET = 13
    WS = 14

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'c'", "'o'", "'s1'", "'s2'", "'s3'", "'d'", "'m'", "'a'", "'x'", 
            "'b'", "'v'", "'t'", "'z'" ]

    symbolicNames = [ "<INVALID>",
            "CALL", "OPEN", "FLOOR_1", "FLOOR_2", "FLOOR_3", "CLOSE", "MOVE", 
            "ARRIVE", "EXIT", "OBSTRUCTION", "CLEAR", "EMERGENCY", "RESET", 
            "WS" ]

    ruleNames = [ "CALL", "OPEN", "FLOOR_1", "FLOOR_2", "FLOOR_3", "CLOSE", 
                  "MOVE", "ARRIVE", "EXIT", "OBSTRUCTION", "CLEAR", "EMERGENCY", 
                  "RESET", "WS" ]

    grammarFileName = "ElevatorLexer.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


