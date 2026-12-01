grammar Elevator;
// ============================================================

// A complete elevator trip must start with a call and door opening.
// EOF prevents extra operations after the passenger exits.
trip
    : CALL OPEN floorSelection EOF
    ;

// The first selected destination determines which second floor
// selections are allowed (the same floor cannot be selected twice).
floorSelection
    : FLOOR_1 afterFloor1
    | FLOOR_2 afterFloor2
    | FLOOR_3 afterFloor3
    ;

// Before moving, an obstruction may reopen the door repeatedly.
// A different second destination may be selected even after an
// obstruction/reopening cycle, as permitted by the Part 2 DFA.
afterFloor1
    : FLOOR_2 twoDestinations
    | FLOOR_3 twoDestinations
    | OBSTRUCTION OPEN afterFloor1
    | singleDestination
    ;

afterFloor2
    : FLOOR_1 twoDestinations
    | FLOOR_3 twoDestinations
    | OBSTRUCTION OPEN afterFloor2
    | singleDestination
    ;

afterFloor3
    : FLOOR_1 twoDestinations
    | FLOOR_2 twoDestinations
    | OBSTRUCTION OPEN afterFloor3
    | singleDestination
    ;

// One selected floor: check doorway, close, travel, arrive, open, exit.
singleDestination
    : CLEAR CLOSE movement OPEN EXIT
    ;

// Two different selected floors: complete the first stop, then
// finish a second stop; exiting after the first is not allowed.
twoDestinations
    : (OBSTRUCTION OPEN)* CLEAR CLOSE movement OPEN secondDestination
    ;

secondDestination
    : (OBSTRUCTION OPEN)* CLEAR CLOSE movement OPEN EXIT
    ;

// Emergency stops can repeat during movement, but each one must
// be followed by RESET and MOVE before the elevator can arrive.
movement
    : MOVE (EMERGENCY RESET MOVE)* ARRIVE
    ;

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