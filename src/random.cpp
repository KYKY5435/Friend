#include <graphx.h>
#include <keypadc.h>
#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

uint24_t create_randSeed()
{
    uint8_t d = 0, m = 0;
    uint16_t y = 0;
    boot_GetDate(&d, &m, &y);

    uint8_t h = 0, min = 0, s = 0;
    boot_GetTime(&h, &min, &s);

    return 0x119911 ^ (y << 8) ^ (m << 20) ^ (d << 14) ^ (h << 9) ^ (min << 3) ^ s;
}

void init_randSeed() {
    srand(create_randSeed());
}