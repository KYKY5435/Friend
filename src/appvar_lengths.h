
#include <stdint.h>

#pragma once

enum class Sentences: uint8_t
{
    hello = 0,
    good_morning,
	good_night,

};

//index start of new topic in FDINPUT
extern const uint8_t FDINPUT_pointer[];
//index start of new topic in FDOUTPUT
extern const uint8_t FDOUTPUT_pointer[];

//count of topics in FDINPUT
extern const uint8_t FDINPUT_count[];
//count of topics in FDOUTPUT
extern const uint8_t FDOUTPUT_count[];

extern const size_t FDINPUT_pointer_len;
extern const size_t FDOUTPUT_pointer_len;

extern const size_t FDINPUT_count_len;
extern const size_t FDOUTPUT_count_len;
