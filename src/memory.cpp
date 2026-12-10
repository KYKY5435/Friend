#include <graphx.h>
#include <keypadc.h>
#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <fileioc.h>
#include <ctype.h>

#include "appvar_lengths.h"

#include "basis/array.cpp"

#include "TINYSTL/string.h"

const uint16_t closing_punct[] = {
    '!',
    '?',
    ')',
    ',',
    '.',
};

const uint16_t opening_punct[] = {
    '(',
};

// used for counting strings
typedef struct
{
    const uint8_t *base;
    uint16_t count; // sadly uint16_t but its not a game so who cares
    uint16_t size;
} table_t;
//-- persistent memory: flat string -> string map
const char *D = {};
bool restored = false, booted = false;

typedef struct {
    void *hist;
    void *topics;
    int turn, soft, rep;
    void *cb;
    void *expect;
    const char *lastBot, *lastUser, *lastS;
    void *lastRule;
    const char *topicName, *topicWord;
    void *riddle;
    int tries;
    void *petkind;
    void *rdeck;
    void *x, *m, *focus, *redo, *intent;
    long t0;
} Chat;

Chat C = {
    .hist = NULL, .topics = NULL,
    .turn = 0, .soft = 0, .rep = 0,
    .cb = NULL, .expect = NULL,
    .lastBot = "", .lastUser = "", .lastS = "",
    .lastRule = NULL, .topicName = NULL, .topicWord = NULL,
    .riddle = NULL, .tries = 0, .petkind = NULL, .rdeck = NULL,
    .x = NULL, .m = NULL, .focus = NULL, .redo = NULL, .intent = NULL,
    .t0 = 0
};

//hooks filled in by the knowledge module
 const char *EXT = {}, *KBX = {};