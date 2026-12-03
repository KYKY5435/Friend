
#include <string.h>
#include <stdint.h>

enum class Sentences: uint8_t
{
    hello = 0,
    good_morning,
	good_night,
	how_are_you,
	what_is_your_name,
	what_are_you,
	who_made_you,
	how_old_are_you,
	where_do_you_live,
	thanks,
	sorry,
	i_love_you,
	you_are_cute,
	you_are_stupid,
	sad,
	happy,
	angry,
	bored,
	joke,
	fun_fact,

};
//index start of new topic in FDINPUT
extern const uint8_t FDINPUT_pointer[] = {
	0,
	12,
	15,
	24,
	36,
	43,
	53,
	61,
	67,
	71,
	78,
	84,
	94,
	117,
	132,
	151,
	164,
	172,
	177,
	187,
};
extern const size_t FDINPUT_pointer_len = sizeof(FDINPUT_pointer);

//index amount of topics in FDINPUT
extern const uint8_t FDINPUT_count[] = {
	12,
	3,
	9,
	12,
	7,
	10,
	8,
	6,
	4,
	7,
	6,
	10,
	23,
	15,
	19,
	13,
	8,
	5,
	10,
	9,
};
extern const size_t FDINPUT_count_len = sizeof(FDINPUT_count);

//index start of new topic in FDOUTPUT
extern const uint8_t FDOUTPUT_pointer[] = {
	0,
	10,
	15,
	24,
	34,
	41,
	49,
	53,
	58,
	62,
	69,
	75,
	83,
	92,
	100,
	110,
	118,
	124,
	133,
	153,
};
extern const size_t FDOUTPUT_pointer_len = sizeof(FDOUTPUT_pointer);

//index amount of topics in FDOUTPUT
extern const uint8_t FDOUTPUT_count[] = {
	10,
	5,
	9,
	10,
	7,
	8,
	4,
	5,
	4,
	7,
	6,
	8,
	9,
	8,
	10,
	8,
	6,
	9,
	20,
	25,
};
extern const size_t FDOUTPUT_count_len = sizeof(FDOUTPUT_count);

