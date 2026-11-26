grammar Elevator;

// Lexer rules
CALL        : 'c';
OPEN        : 'o';
FLOOR_1     : 's1';
FLOOR_2     : 's2';
FLOOR_3     : 's3';
CLOSE       : 'd';
MOVE        : 'm';
ARRIVE      : 'a';
EXIT        : 'x';
OBSTRUCTION : 'b';
CLEAR       : 'v';
EMERGENCY   : 't';
RESET       : 'z';

// Ignore whitespace
WS : [ \t\r\n]+ -> skip;