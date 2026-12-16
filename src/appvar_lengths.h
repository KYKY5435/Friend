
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
	dating_,
	homework_,
	algebra_,
	ti_84_plus_ce_,
	debug_,
	games_,
	song_,
	film_,
	dessert_,
	smoothie_,
	bunny_,
	aliens_,
	thunder_,
	tomorrow_,
	menu_,
	of_course_,
	not_really_,
	dont_know_,
	how_come_,
	purpose_of_life_,
	secret_,
	yellow_,
	dreams_,
	friends_,
	sprite_,
	i_am_bored_of_you_,
	rude_,
	fitness_,
	beach_,
	halloween_,
	discord_,
	crap_,
	am_i_funny_,
	are_you_alone_,
	do_you_see_me_,
	sick_,
	world_cup_,
	lebron_,
	super_bowl_,
	batting_,
	tennis_,
	gold_medal_,
	nhl_,
	cheerleading_,
	aikido_,
	skateboarding_,
	road_bike_,
	pawn_,
	uno_,
	crossword_,
	camping_,
	flower_,
	baking_,
	strawberry_,
	spicy_,
	cereal_,
	castle_,
	dinosaur_,
	dolphin_,
	eagle_,
	bee_,
	chameleon_,
	husky_,
	goat_,
	lion_,
	blood_,
	calm_down_,
	productive_,
	money_,
	grow_up_,
	university_,
	korean_,
	japan_,
	poetry_,
	doodle_,
	camera_,
	flute_,
	pop_music_,
	superheroes_,
	disney_,
	computers_,
	virtual_reality_,
	hackers_,
	apollo_,
	alien_,
	star_wars_,
	speed_of_light_,
	periodic_table_,
	bacteria_,
	nature_,
	country_,
	greek_mythology_,
	dragons_,
	consciousness_,
	psychology_,
	spring_,
	haircut_,
	my_room_,
	trains_,
	mini_golf_,
	present_,
	cheap_,
	lucky_,
	magic_trick_,
	who_invented_,
	da_vinci_,
	biggest_,
	pi_day_,
	battery_,
	espresso_,
	idea_,
	lonely_,
	balloons_,
	sleep_science_,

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
    