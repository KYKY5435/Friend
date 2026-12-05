
#include <stdint.h>

#pragma once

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
	once_upon_a_time,
	dating,
	studying,
	geometry,
	texas_instruments,
	coding,
	game,
	sing,
	videos,
	breakfast,
	juice,
	doggo,
	rocket,
	weather,
	yesterday,
	what_can_you_do,
	yep,
	no_way,
	idk,
	reason,
	what_is_life,
	secrets,
	colour,
	hope,
	parents,
	pixels,
	i_am_bored_of_you,
	mean,
	football,
	airplane,
	thanksgiving,
	instagram,
	ass,
	am_i_good,
	are_you_lonely,
	can_you_hear_me,
	i_am_sick,

};

//index start of new topic in FDINPUT
extern const uint16_t FDINPUT_pointer[];
//index start of new topic in FDOUTPUT
extern const uint16_t FDOUTPUT_pointer[];

//count of topics in FDINPUT
extern const uint16_t FDINPUT_count[];
//count of topics in FDOUTPUT
extern const uint16_t FDOUTPUT_count[];

extern const size_t FDINPUT_pointer_len;
extern const size_t FDOUTPUT_pointer_len;

extern const size_t FDINPUT_count_len;
extern const size_t FDOUTPUT_count_len;

extern const size_t longest_word;
