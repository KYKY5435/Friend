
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
	bedtime_story_,
	girlfriend_,
	teacher_,
	derivative_,
	ti_84_,
	python_,
	play_,
	pop_,
	youtuber_,
	cake_,
	soda_,
	turtle_,
	astronaut_,
	wind_,
	tomorrow_,
	what_can_you_do_,
	yup_,
	nah_,
	not_sure_,
	how_come_,
	meaning_of_life_,
	secrets_,
	green_,
	goals_,
	grandpa_,
	wink_,
	this_is_dumb_,
	hell_,
	swimming_,
	mountains_,
	easter_,
	tiktok_,
	shit_,
	am_i_pretty_,
	are_you_lonely_,
	hello_are_you_there_,
	i_am_hot_,
	messi_,
	three_pointer_,
	super_bowl_,
	pitcher_,
	table_tennis_,
	olympic_,
	puck_,
	cheerleading_,
	mma_,
	skateboard_,
	road_bike_,
	grandmaster_,
	uno_,
	rubik_,
	hiking_,
	plants_,
	ice_cream_,
	fruit_,
	noodles_,
	snacks_,
	medieval_,
	jurassic_,
	shark_,
	eagle_,
	butterfly_,
	puppy_,
	horses_,
	monkey_,
	immune_system_,
	healthy_,
	relax_,
	compound_interest_,
	grow_up_,
	dorm_,
	german_,
	nihongo_,
	journal_,
	artist_,
	photo_,
	ukulele_,
	classical_,
	superman_,
	frozen_,
	gpu_,
	drones_,
	vpn_,
	rocket_,
	ufo_,
	time_machine_,
	physics_,
	science_experiment_,
	bacteria_,
	volcano_,
	sustainable_,
	antarctica_,
	mythology_,
	monster_,
	socrates_,
	gemini_,
	winter_,
	schedule_,
	goldfish_,
	fashion_,
	my_room_,
	airport_,
	movie_theater_,
	graduation_,
	sale_,
	black_cat_,
	optical_illusion_,
	edison_,
	hawking_,
	fastest_,
	zero_,
	electric_car_,
	smoothie_,
	ideas_,
	alone_,
	balloons_,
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
    