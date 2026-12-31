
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
	kiss_,
	study_,
	graphing_,
	texas_instruments_,
	developers_,
	zelda_,
	guitar_,
	cartoon_,
	pizza_,
	boba_,
	dogs_,
	telescope_,
	forecast_,
	day_,
	help_,
	correct_,
	not_really_,
	not_sure_,
	why_,
	what_is_life_,
	secrets_,
	yellow_,
	rich_,
	bestie_,
	smile_,
	repeat_,
	die_,
	swim_,
	holiday_,
	secret_santa_,
	text_,
	bitch_,
	do_you_love_me_,
	are_you_alone_,
	do_you_see_me_,
	ill_,
	messi_,
	wnba_,
	touchdown_,
	home_run_,
	badminton_,
	paralympics_,
	curling_,
	dancing_,
	mma_,
	skateboarding_,
	biking_,
	magnus_carlsen_,
	poker_,
	crossword_,
	hiking_,
	flower_,
	bake_,
	ice_cream_,
	salad_,
	sushi_,
	eggs_,
	medieval_,
	dinosaur_,
	octopus_,
	birds_,
	butterfly_,
	frogs_,
	corgi_,
	pigs_,
	wolf_,
	human_body_,
	health_,
	panic_,
	motivation_,
	budget_,
	resume_,
	sat_test_,
	languages_,
	japanese_,
	author_,
	museum_,
	pictures_,
	trumpet_,
	jazz_,
	superman_,
	frozen_,
	twitch_,
	software_,
	metaverse_,
	online_safety_,
	fermi_paradox_,
	time_machine_,
	magnets_,
	chemical_reaction_,
	darwin_,
	tornado_,
	recycling_,
	europe_,
	loki_,
	werewolf_,
	simulation_theory_,
	horoscope_,
	winter_,
	plans_,
	pet_fish_,
	glasses_,
	bedroom_,
	traffic_,
	carnival_,
	party_,
	sale_,
	good_luck_,
	misdirection_,
	printing_press_,
	alan_turing_,
	deepest_,
	infinity_,
	solar_panel_,
	smoothie_,
	idea_,
	invisible_,
	candles_,
	snore_,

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
    