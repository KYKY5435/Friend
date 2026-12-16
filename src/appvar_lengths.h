
#include <stdint.h>

#pragma once

enum class Sentences: uint8_t
{
    hello_ = 0,
    good_morning_,
	good_night_,
	how_are_you_,
	what_is_your_name_,
	what_are_you_,
	who_made_you_,
	how_old_are_you_,
	where_do_you_live_,
	thanks_,
	sorry_,
	i_love_you_,
	you_are_cute_,
	you_are_stupid_,
	sad_,
	happy_,
	angry_,
	bored_,
	joke_,
	fun_fact_,
	story_,
	crush_,
	homework_,
	trig_,
	ti_84_plus_ce_,
	developer_,
	xbox_,
	spotify_,
	watching_,
	recipe_,
	smoothie_,
	cats_,
	mars_,
	hot_,
	weekend_,
	how_do_i_use_you_,
	yep_,
	no_,
	i_dont_know_,
	how_come_,
	what_is_life_,
	whisper_,
	colour_,
	boss_,
	parents_,
	piskel_,
	this_is_dumb_,
	bad_,
	swimming_,
	city_,
	birthday_party_,
	instagram_,
	curse_,
	am_i_cool_,
	do_you_get_lonely_,
	do_you_see_me_,
	i_have_a_headache_,
	messi_,
	dunk_,
	super_bowl_,
	softball_,
	tennis_,
	summer_games_,
	curling_,
	choreography_,
	kung_fu_,
	snowboard_,
	cycling_,
	chess_,
	card_games_,
	sudoku_,
	hiking_,
	succulent_,
	bread_,
	bubble_tea_,
	apple_,
	cuisine_,
	leftovers_,
	revolution_,
	t_rex_,
	dolphins_,
	bird_,
	butterfly_,
	crocodile_,
	dog_breed_,
	goats_,
	tiger_,
	digestion_,
	vitamins_,
	calm_down_,
	habit_,
	stocks_,
	jobs_,
	sat_test_,
	french_,
	nihongo_,
	novelist_,
	artist_,
	picture_,
	saxophone_,
	jazz_,
	spider_man_,
	toy_story_,
	computer_,
	robots_,
	hackers_,
	telescope_,
	extraterrestrial_,
	science_fiction_,
	physics_,
	molecule_,
	darwin_,
	tsunami_,
	sustainable_,
	flags_,
	zeus_,
	mermaid_,
	moral_,
	scorpio_,
	winter_,
	gerbil_,
	makeup_,
	setup_,
	boat_,
	arcade_,
	present_,
	cheap_,
	lucky_,
	optical_illusion_,
	tesla_,
	einstein_,
	longest_,
	fibonacci_,
	power_outage_,
	matcha_,
	inspiration_,
	left_out_,
	all_nighter_,

};

//index start of new topic in FDINPUT
extern const uint16_t FDINPUT_pointer[];
//index start of new topic in FDOUTPUT
extern const uint16_t FDOUTPUT_pointer[];
//index start of new topic in FDPOOLS
extern const uint16_t FDPOOLS_pointer[];

//count of topics in FDINPUT
extern const uint16_t FDINPUT_count[];
//count of topics in FDOUTPUT
extern const uint16_t FDOUTPUT_count[];
//count of topics in FDPOOLS
extern const uint16_t FDPOOLS_count[];

extern const size_t FDINPUT_pointer_len;
extern const size_t FDOUTPUT_pointer_len;
extern const size_t FDPOOLS_pointer_len;

extern const size_t FDINPUT_count_len;
extern const size_t FDOUTPUT_count_len;
extern const size_t FDPOOLS_count_len;

    extern const size_t longest_word;
    