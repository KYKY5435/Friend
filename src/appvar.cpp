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

static table_t input_table, output_table, dict_table, pools_table /*note no count*/;

// define functions

static bool table_load(const char *name, table_t *table);
static tinystl::string table_get(const table_t *t, uint16_t i);
static const char *table_get_dict(uint16_t i);
const tinystl::string get_reply(const char *input);
tinystl::string to_lowercase(const char *str);

/*
CALL THIS EVERYTIME BEFORE
READING POINTERS TO TEXT IN APPVARS

returns if error

APPVAR FILES:
- FDINPUT
- FDOUTPUT
*/
bool appvar_check()
{
    uint8_t input = ti_Open("FDINPUT", "r");
    uint8_t output = ti_Open("FDOUTPUT", "r");
    uint8_t dict = ti_Open("FDDICT", "r");
    uint8_t pools = ti_Open("FDPOOLS", "r");
    if (input == 0 || output == 0 || dict == 0 || pools == 0)
    {
        ti_Close(input);
        ti_Close(output);
        ti_Close(dict);
        ti_Close(pools);
        return true;
    }
    // init
    table_load("FDINPUT", &input_table);
    table_load("FDOUTPUT", &output_table);
    table_load("FDDICT", &dict_table);
    table_load("FDPOOLS", &pools_table);
    ti_Close(input);
    ti_Close(output);
    ti_Close(dict);
    ti_Close(pools);
    return false;
}

/*
Load string appvar table
*/
static bool table_load(const char *name, table_t *table)
{
    uint8_t file = ti_Open(name, "r");
    if (!file)
        return false;
    table->base = (const uint8_t *)ti_GetDataPtr(file);
    if (strcmp(name, "FDDICT") != 0)
        table->count = *(const uint16_t *)table->base;
    table->size = ti_GetSize(file);

    ti_Close(file);
    return true;
}

/*
Get string from table
*/
static tinystl::string table_get(const table_t *t, uint16_t i)
{
    tinystl::string buffer;
    uint16_t count = t->count;
    if (i >= count)
        return buffer;

    const uint16_t *offsets = (const uint16_t *)(t->base + 2); // gets offset value
    const uint16_t *startoffset = (const uint16_t *)(t->base + offsets[i]);
    const uint16_t *endoffset = (const uint16_t *)((i + 1 < count) ? t->base + offsets[i + 1]
                                                                   : t->base + t->size);

    size_t len = static_cast<size_t>(endoffset - startoffset);
    buffer.reserve(len * 4);

    bool no_space = true; // since true: no space at start

    for (const uint16_t *p = startoffset; p < endoffset; p++)
    {
        uint16_t token;
        memcpy(&token, p, sizeof(token)); // sentence data = uint16_t tokens
        dbg_printf("token: %u\n", token);

        if (contains(closing_punct, (sizeof(closing_punct) / sizeof(closing_punct[0])), token))
        {
            char c = static_cast<char>(token);
            buffer.append(&c, &c + 1); // no leading space
            no_space = false;
            continue;
        }

        if (contains(opening_punct, (sizeof(opening_punct) / sizeof(opening_punct[0])), token))
        {
            if (!no_space)
                buffer.append(" ", &" "[1]); // space before opening_punct
            char c = static_cast<char>(token);
            buffer.append(&c, &c + 1);
            no_space = true; // no space after opening_punct
            continue;
        }

        if (!no_space)
            buffer.append(" ", &" "[1]);

        const char *w = table_get_dict(token);
        buffer.append(w, w + strlen(w));

        no_space = false;
    }
    dbg_printf("table_get text: %s\n", buffer.c_str());
    return buffer; // returns string at offset
}

static const char *table_get_dict(uint16_t i)
{
    dbg_printf("table_get_dict index: %u\n", i);
    dbg_printf("table_get_dict text: %s\n", (const char *)(dict_table.base + i));
    return (const char *)(dict_table.base + i); // returns string at offset
}

static uint16_t get_out_index(uint16_t string_found_index)
{
    Sentences index = {};
    for (uint16_t a = 0; a < FDINPUT_pointer_len; a++)
    {
        if (a == FDINPUT_pointer_len - 1 || string_found_index < FDINPUT_pointer[a + 1])
        {
            dbg_printf("\nindex2: %u\n", a);
            index = (Sentences)a;
            break;
        }
    }

    return (uint16_t)index;
}
/*
Replay
*/
const tinystl::string get_reply(const char *input)
{
    tinystl::string buffer = to_lowercase(input);
    for (uint16_t i = 0; i < input_table.count; i++)
    {
        if (strcmp(buffer.c_str(), table_get(&input_table, i).c_str()) == 0)
        {
            /*add ability to difficiate i for response back*/
            dbg_printf("\nindex1: %u\n", i);
            uint16_t j = get_out_index(i);
            dbg_printf("\nindex3: %u\n", j);
            dbg_printf("\nFDOUTPUT_pointer: %u\n", FDOUTPUT_pointer[j]);
            return table_get(&output_table, FDOUTPUT_pointer[j] + rand() /*cause random*/ % FDOUTPUT_count[j]);
        }
    }
    return NULL;
}

tinystl::string to_lowercase(const char *str)
{
    tinystl::string result;
    if (str == nullptr)
        return result;

    size_t len = strlen(str);
    result.reserve(len);
    for (; *str; ++str)
    {
        char c = (char)tolower((unsigned char)*str);
        result.append(&c, &c + 1);
    }
    return result;
}

bool isStopWord(tinystl::string &input) {
    //already lowercase //tinystl::string buffer = to_lowercase(input.c_str());
    for (uint16_t i = 0; i < pools_table.count; i++)
    {
        if (i < FDPOOLS_count[0] && (input.c_str(), table_get(&pools_table, i).c_str()) == 0)
            return true;
    }
    return false;
}