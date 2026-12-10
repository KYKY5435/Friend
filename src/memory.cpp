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

bool isalnum(unsigned char c) {
    uint8_t int_c = (uint8_t)c;
    if (0x8 <= int_c && int_c <= 0x9) {
        return true;
    }
    return false;
}

tinystl::string trim(const tinystl::string& s) {
    const char* str = s.c_str();
    size_t len = s.size();
    
    size_t start = 0;
    while (start < len && str[start]==' ') {
        start++;
    }
    
    size_t end = len;
    while (end > start && str[end-1]==' ') {
        end--;
    }
    
    return tinystl::string(str + start, end - start);
}

tinystl::string slug(const tinystl::string& s) {
    tinystl::string out;
    out.reserve(s.size());
    
    const char* str = s.c_str();
    bool prev_underscore = true; //skip leading _
    
    for (size_t i = 0; i < s.size(); ++i) {
        unsigned char c = static_cast<unsigned char>(str[i]);
        if (/*is c, A-Z, a-z, 0-9*/ true) {
            char lower_c = static_cast<char>(/*lowercase (c)*/);
            out.append(&lower_c, 1);
            prev_underscore = false;
        } else if (!prev_underscore) {
            out.append("_", 1);
            prev_underscore = true;
        }
    }
    
    //remove trailing underscore if one was added
    if (!out.empty() && out.c_str()[out.size() - 1] == '_') {
        return tinystl::string(out.c_str(), out.size() - 1);
    }
    
    return out;
}