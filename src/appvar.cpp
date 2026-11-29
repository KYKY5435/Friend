#include <graphx.h>
#include <keypadc.h>
#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <fileioc.h>

// used for counting strings
typedef struct
{
    const uint8_t *base;
    uint16_t count; // sadly uint16_t but its not a game so who cares
} table_t;

static table_t input_table, output_table;

// define functions

static bool table_load(const char *name, table_t *table);
static const char *table_get(const table_t *t, uint16_t i);
const char *get_reply(const char *input);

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
    if (input == 0 || output == 0)
    {
        ti_Close(input);
        ti_Close(output);
        return true;
    }
    // init
    table_load("FDINPUT", &input_table);
    table_load("FDOUTPUT", &output_table);
    ti_Close(input);
    ti_Close(output);
    return false;
}

/*
Load string appvar table
*/
static bool table_load(const char *name, table_t *table)
{
    uint8_t file = ti_Open(name, "r");
    if (!file) return false;
    table->base = (const uint8_t *)ti_GetDataPtr(file);
    table->count = *(const uint16_t *)table->base;

    ti_Close(file);
    return true;
}

/*
Get string from table
*/
static const char *table_get(const table_t *t, uint16_t i)
{
    const uint16_t *offsets = (const uint16_t *)(t->base + 2); // gets offset value
    return (const char *)(t->base + offsets[i]);               // returns string at offset
}

/*
Replay
*/
const char *get_reply(const char *input)
{
    for (uint16_t i = 0; i < input_table.count; i++)
    {
        if (strcmp(input, table_get(&input_table, i)) == 0)
            /*add ability to difficiate i for response back*/
            return table_get(&output_table, rand() /*cause random*/ % output_table.count);
    }
    return NULL;
}