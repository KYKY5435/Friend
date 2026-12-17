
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
	tale_,
	romance_,
	university_,
	geometry_,
	ti_84_,
	computer_,
	gaming_,
	singer_,
	series_,
	breakfast_,
	smoothie_,
	bird_,
	stars_,
	temperature_,
	day_,
	options_,
	okay_,
	never_,
	dont_know_,
	why_,
	meaning_of_life_,
	secrets_,
	yellow_,
	future_,
	buddy_,
	paint_,
	this_is_dumb_,
	mean_,
	basketball_,
	paris_,
	presents_,
	chat_,
	swear_,
	am_i_cool_,
	do_you_get_lonely_,
	are_you_there_,
	i_have_a_headache_,
	messi_,
	dunk_,
	tailgate_,
	pitcher_,
	serena_,
	olympic_,
	ice_skating_,
	choreography_,
	aikido_,
	scooter_,
	bicycle_,
	grandmaster_,
	jenga_,
	wordle_,
	fishing_,
	seeds_,
	cook_,
	donut_,
	mango_,
	dumplings_,
	history_,
	extinct_,
	dolphins_,
	insects_,
	turtle_,
	husky_,
	horses_,
	gorilla_,
	immune_system_,
	posture_,
	meditation_,
	routine_,
	stocks_,
	future_job_,
	bilingual_,
	sayonara_,
	journal_,
	draw_,
	pictures_,
	ukulele_,
	kpop_,
	batman_,
	frozen_,
	influencer_,
	machine_learning_,
	phishing_,
	mars_,
	area_51_,
	star_trek_,
	physics_,
	molecule_,
	dna_,
	thunder_,
	recycling_,
	flags_,
	norse_,
	vampire_,
	trolley_problem_,
	zodiac_,
	spring_break_,
	friday_,
	rabbit_,
	haircut_,
	decor_,
	roller_coaster_,
	movie_theater_,
	coupon_,
	friday_the_13th_,
	card_trick_,
	microwave_,
	alan_turing_,
	biggest_,
	number_42_,
	electric_,
	milkshake_,
	idea_,
	left_out_,
	balloons_,
	cant_sleep_,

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
    