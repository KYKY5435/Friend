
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
	girlfriend_,
	school_,
	graphing_,
	calculator_,
	compile_,
	games_,
	lofi_,
	youtuber_,
	burger_,
	coffee_,
	doggo_,
	star_,
	sunny_,
	week_,
	menu_,
	right_,
	negative_,
	dunno_,
	because_,
	what_is_the_meaning_of_life_,
	secret_,
	favorite_color_,
	wish_,
	grandpa_,
	painting_,
	i_am_bored_of_you_,
	mean_,
	yoga_,
	airplane_,
	halloween_,
	tiktok_,
	swear_,
	am_i_good_,
	do_you_get_lonely_,
	can_you_see_me_,
	i_have_a_headache_,
	premier_league_,
	basketball_,
	nfl_,
	world_series_,
	ping_pong_,
	olympics_,
	nhl_,
	dance_,
	aikido_,
	surfing_,
	mountain_bike_,
	grandmaster_,
	catan_,
	crossword_,
	tent_,
	plant_,
	bread_,
	bubble_tea_,
	vegetables_,
	curry_,
	eggs_,
	history_,
	jurassic_,
	shark_,
	parrot_,
	bees_,
	turtles_,
	dog_breed_,
	chicken_,
	monkey_,
	immune_system_,
	health_,
	relax_,
	habit_,
	stocks_,
	jobs_,
	campus_,
	bilingual_,
	japanese_,
	diary_,
	museum_,
	photography_,
	piano_,
	kpop_,
	wonder_woman_,
	pixar_,
	windows_,
	metaverse_,
	phishing_,
	telescope_,
	ufo_,
	sci_fi_,
	quantum_,
	molecule_,
	biology_,
	rainbow_,
	earth_day_,
	africa_,
	zeus_,
	phoenix_,
	socrates_,
	zodiac_,
	season_,
	plans_,
	aquarium_,
	denim_,
	setup_,
	arcade_,
	anniversary_,
	ebay_,
	knock_on_wood_,
	illusion_,
	tesla_,
	katherine_johnson_,
	guinness_,
	fibonacci_,
	solar_panel_,
	latte_,
	ideas_,
	nobody_,
	balloons_,
	alarm_clock_,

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
    