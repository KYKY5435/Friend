
#include <string.h>
#include <stdint.h>

enum class Sentences: uint8_t
{
    hello = 0,
    good_morning,
	good_night,

};
//index start of new topic in FDINPUT
extern const uint8_t FDINPUT_pointer[] = {
	0,
	12,
	15,
};
extern const size_t FDINPUT_pointer_len = sizeof(FDINPUT_pointer);

//index start of new topic in FDINPUT
extern const uint8_t FDINPUT_count[] = {
	12,
	3,
	9,
};
extern const size_t FDINPUT_count_len = sizeof(FDINPUT_count);

//index start of new topic in FDOUTPUT
extern const uint8_t FDOUTPUT_pointer[] = {
	0,
	10,
	15,
};
extern const size_t FDOUTPUT_pointer_len = sizeof(FDOUTPUT_pointer);

//index start of new topic in FDOUTPUT
extern const uint8_t FDOUTPUT_count[] = {
	10,
	5,
	8,
};
extern const size_t FDOUTPUT_count_len = sizeof(FDOUTPUT_count);

