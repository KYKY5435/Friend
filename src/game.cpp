#include <graphx.h>
#include <keypadc.h>
#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <fileioc.h>

#include "TINYSTL/string.h"

#include "gfx/gfx.h"

#include "appvar.h"
#include "random.h"
#include "appvar_lengths.h"

#include "memory.h"

static const char map[] = {
    [sk_Clear] = '\e',
    [sk_Del] = '\b',
    [sk_Math] = 'A',
    [sk_Apps] = 'B',
    [sk_Prgm] = 'C',
    [sk_Recip] = 'D',
    [sk_Sin] = 'E',
    [sk_Cos] = 'F',
    [sk_Tan] = 'G',
    [sk_Power] = 'H',
    [sk_Square] = 'I',
    [sk_Comma] = 'J',
    [sk_LParen] = 'K',
    [sk_RParen] = 'L',
    [sk_Div] = 'M',
    [sk_Log] = 'N',
    [sk_7] = 'O',
    [sk_8] = 'P',
    [sk_9] = 'Q',
    [sk_Mul] = 'R',
    [sk_Ln] = 'S',
    [sk_4] = 'T',
    [sk_5] = 'U',
    [sk_6] = 'V',
    [sk_Sub] = 'W',
    [sk_Store] = 'X',
    [sk_1] = 'Y',
    [sk_2] = 'Z',
    [sk_Add] = '"',
    [sk_0] = ' ',
    [sk_DecPnt] = ':',
    [sk_Chs] = '?',
    [sk_Enter] = '\n',
};

// functions

void chat();
void brain();
tinystl::string getInput();
void drawInput(tinystl::string buffer, uint8_t index);
void drawOutput(tinystl::string output);

void init()
{
    kb_SetMode(MODE_3_CONTINUOUS);
    // needed soooo much
    gfx_SetMonospaceFont(8);

    gfx_ZeroScreen();
    gfx_SetDrawBuffer();
    gfx_ZeroScreen();
    gfx_SetTransparentColor(0xff);

    gfx_SetTextTransparentColor(0xff);
    gfx_SetTextFGColor(0xf3);
    gfx_SetTextBGColor(0x0);

    init_randSeed();

    if (appvar_check())
    {
        gfx_SetDrawScreen();
        gfx_PrintStringXY("MISSING APPVARS",100,112);
        gfx_PrintStringXY("NEED FDINPUT AND FDOUTPUT",60,120);
        while (!kb_IsDown(kb_KeyClear)) {}
        return;
    }

    chat();

    return;
}

void chat()
{
    gfx_SetDrawScreen();
    while (true)
    {
        tinystl::string input = getInput();
        if (!strcmp(input.c_str(), "\e"))
        {
            break;
        }
        tinystl::string output = brain(input);// (get_reply(input.c_str()));
        dbg_printf("input %s", input.c_str());
        dbg_printf("output %s", output.c_str());
        drawOutput(output);
    }
}

void brain()
{
    // thinking stuff
}

void responses()
{
}

tinystl::string getInput()
{
    uint8_t index = 0;
    char input = '\0';
    tinystl::string buffer = "";
    sk_key_t key = 0;

    drawInput(buffer, index);

    while (
        input != '\e' &&
        input != '\n')
    {
        key = os_GetCSC();
        if (key != 0)
        {
            if (key == sk_Left || key == sk_Right)
            {
                if (key == sk_Left)
                {
                    if (index != 0)
                        index--;
                }
                else
                {
                    if (index != buffer.size())
                        index++;
                }
                drawInput(buffer, index);
                continue;
            }

            input = key < sizeof(map) / sizeof(*map) ? map[key] : '\0';

            if (input == '\b') // backspace
            {
                if (index == 0)
                    continue;

                tinystl::string result(buffer.c_str(), index - 1);
                result.append(buffer.c_str() + index, buffer.c_str() + buffer.size());
                buffer = result;
                index--;

                drawInput(buffer, index);
                continue;
            }

            if (input == '\0' || buffer.size() > 39 /*Change limit later?*/)
            {
                continue;
            }

            if (input == '\n')
            {
                dbg_printf("enter pressed\n");
                break;
            }

            index++;
            buffer.append(&input, &input + 1);

            drawInput(buffer, index);
        }
    }
    if (input == '\e')
    {
        tinystl::string temp = "";
        temp.append(&input, &input + 1);
        return temp;
    }
    return buffer;
}

void drawInput(tinystl::string buffer, uint8_t index)
{
    gfx_SetColor(0x00);
    gfx_FillRectangle(0, 0, 320, 8);
    gfx_PrintStringXY(buffer.c_str(), 0, 0);
    gfx_SetColor(0xf3);
    (index != 40) ? gfx_Rectangle_NoClip(index * 8, 0, 2, 8) : gfx_Rectangle_NoClip(312, 0, 8, 8);
}

void drawOutput(tinystl::string output) {
    size_t len = strlen(output.c_str());
    char chunk[41];

    for (size_t i = 0; i < len; i += 40) {
        size_t n = len - i < 40 ? len - i : 40;
        memcpy(chunk, output.c_str() + i, n);
        chunk[n] = '\0';

        gfx_PrintStringXY(chunk, 0, 36+i/5);
    }

    return;
}