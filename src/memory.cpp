#include <graphx.h>
#include <keypadc.h>
#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <fileioc.h>
#include <ctype.h>

#include <stdbool.h>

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

//from appvars
typedef struct
{
    const uint8_t *base;
    uint16_t count;
    uint16_t size;
} table_t;

//-- memory pointers to memeory
const uint16_t *D = {};
bool restored = false, booted = false;

typedef struct {
tinystl::string last_input;
tinystl::string last_output;
tinystl::string this_input;
tinystl::string this_output;

uint8_t age;

/*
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
*/
} Chat;

typedef struct {
uint8_t day = 0;
uint8_t month = 0;
uint8_t year = 0;
} Date;

typedef struct {
    uint8_t sad = 128; //negative
    uint8_t happy = 128;  //positivr
    uint8_t meh = 128; //middle
} Mood;

//can be used for dates?? or if they like??
enum class Events : uint8_t { 
none = 0,
test,
exam,
quiz,
game,
match,
interview,
presentation,
recital,
appointment,
party,
trip,
meeting,
deadline,
practice,
concert,
performance,
competition,
tournament,
finals,
essay,
project
};

enum class Job : uint8_t  {
none = 0,
student,
teacher,
nurse,
gamer,
artist,
developer,
programmer,
engineer,
designer,
writer,
musician,
chef,
doctor,
driver,
barista,
cashier
};

enum class Pet : uint8_t {
none=0,
dog,
cat,
fish,
bird,
hamster,
rabbit,
bunny,
turtle,
snake,
lizard,
parrot,
horse,
frog,
gerbil,
ferret,
puppy,
kitten
}

typedef struct {
Event event = 0;
Date date;
} Future_Event

typdef struct {
Pet favorite = 0;
uint24_t amount = 0;
//uint24_t amount_dead = 0; 
tinystl::string favorite_name;
} Pets;

typedef struct {
Job job = 0;
Event event = 0;
Future_Event future_event;
Mood mood; 
Pets pets;

} Has;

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
    return (c >= '0' && c <= '9') ||
           (c >= 'A' && c <= 'Z') ||
           (c >= 'a' && c <= 'z');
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
        if (isalnum(c)) {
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

void memory() {
}

void add_memory() {
}

void delete_memory() {
}

void brain(tinystl::string input) {
    /*
    want to do:
    1. commands 
    2. jokes
    3. riddles
    4. favorite stuff
    5. pull from appvars (FDOUT)
    6. dictionary if nothing else 
    */
    input = trim(input);
    
    
}