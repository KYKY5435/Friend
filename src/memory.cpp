#include <debug.h>
#include <tice.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <ctype.h>
#include <sys/util.h>

#include <string>

#include <stdbool.h>

#include "appvar.h"

#include "basis/array.cpp"

#include "TINYSTL/string.h"
#include "TINYSTL/unordered_set.h"
#include "TINYSTL/unordered_map.h"

const uint16_t closing_punct[] = {
    '!',
    '?',
    ')',
    ',',
    '.',
};

const uint16_t opening_punct[] = {
    '(',
};

// from appvars
typedef struct
{
    const uint8_t *base;
    uint16_t count;
    uint16_t size;
} table_t;

//-- memory pointers to memeory
// not needee? const uint16_t *D = {};
bool restored = false, booted = false;

struct Date
{
    uint8_t day = 0;
    uint8_t month = 0;
    uint8_t year = 0;
    tinystl::string string;
};

struct Mood
{
    uint8_t sad = 128;   // negative
    uint8_t happy = 128; // positivr
    uint8_t meh = 128;   // middle
};

// can be used for dates?? or if they like??
enum class Event : uint8_t
{
    none = 0,
    test,
    exam,
    quiz,
    game,
    match,
    interview,
    presentation,
    recital,
    appointment,
    party,
    trip,
    meeting,
    deadline,
    practice,
    concert,
    performance,
    competition,
    tournament,
    finals,
    essay,
    project
};

static constexpr const char *Event_string[] = {
    "",
    "test",
    "exam",
    "quiz",
    "game",
    "match",
    "interview",
    "presentation",
    "recital",
    "appointment",
    "party",
    "trip",
    "meeting",
    "deadline",
    "practice",
    "concert",
    "performance",
    "competition",
    "tournament",
    "finals",
    "essay",
    "project"};

enum class Job : uint8_t
{
    none = 0,
    student,
    teacher,
    nurse,
    gamer,
    artist,
    developer,
    programmer,
    engineer,
    designer,
    writer,
    musician,
    chef,
    doctor,
    driver,
    barista,
    cashier
};
static constexpr const char *Job_string[] = {
    "",
    "student",
    "teacher",
    "nurse",
    "gamer",
    "artist",
    "developer",
    "programmer",
    "engineer",
    "designer",
    "writer",
    "musician",
    "chef",
    "doctor",
    "driver",
    "barista",
    "cashier"};

enum class Pet : uint8_t
{
    none = 0,
    dog,
    cat,
    fish,
    bird,
    hamster,
    rabbit,
    bunny,
    turtle,
    snake,
    lizard,
    parrot,
    horse,
    frog,
    gerbil,
    ferret,
    puppy,
    kitten
};

static constexpr const char *Pet_string[] =
    {
        "",
        "dog",
        "cat",
        "fish",
        "bird",
        "hamster",
        "rabbit",
        "bunny",
        "turtle",
        "snake",
        "lizard",
        "parrot",
        "horse",
        "frog",
        "gerbil",
        "ferret",
        "puppy",
        "kitten"};

enum class Relative : uint8_t
{
    none = 0,
    Friend, // note not friend
    best_friend,
    bestie,
    bff,
    brother,
    sister,
    mom,
    dad,
    mother,
    father,
    girlfriend,
    boyfriend,
    partner,
    crush,
    cousin,
    teacher,
    grandma,
    grandpa,
    roommate,
    wife,
    husband
};

static constexpr const char *Relative_string[] =
    {
        "",
        "friend", // note IS friend
        "best friend",
        "bestie",
        "bff",
        "brother",
        "sister",
        "mom",
        "dad",
        "mother",
        "father",
        "girlfriend",
        "boyfriend",
        "partner",
        "crush",
        "cousin",
        "teacher",
        "grandma",
        "grandpa",
        "roommate",
        "wife",
        "husband"};

enum class Memory_Types : uint8_t
{
    notes,
    list,
    goals,
    reminders,
    words_def,
    moments,
    topics,
    learnt,
    taught_replies,
    Memory_Types_len
};

using Name = tinystl::string;
using List = tinystl::unordered_set<tinystl::string>;
using List2D = tinystl::unordered_map<tinystl::string, tinystl::string>;

struct Played
{
    Name name;
};

struct Notes
{
};

struct Future_Event
{
    Event event;
    Date date;
};

struct Has
{
    Job job;
    tinystl::string event;
    Future_Event future_event;
    tinystl::string mood;
    //<type of pet, name of pet>
    tinystl::unordered_map<Pet, tinystl::string> pets;
    //<type of relative, name of relative>
    tinystl::unordered_map<Relative, tinystl::string> relative;
    List likes;
    List dislikes;
    //<activity, detail (favorite part of activity etc idk how to explain this.)>
    List2D favorites;
    Name location = "";
    Date birthday;
    List played;
    List watched;
    Played wishlist;

    List goals;
    List notes;
    List list;
    List reminders;
    List words_def, moments, topics, learnt, taught_replies;
};

struct Chat
{
    tinystl::string last_input;
    tinystl::string last_output;
    // tinystl::string this_input;
    // tinystl::string this_output;

    tinystl::string age = "";

    tinystl::string last_topic;
    // tinystl::string this_topic;

    Has has;

    Name palname = "";
    Name username = "";

    List memory[(uint8_t)Memory_Types::Memory_Types_len] = {};
    /*
        void *hist;
        void *topics;
        int turn, soft, rep;
        void *cb;
        void *expect;
        const char *lastBot, *lastUser, *lastS;
        void *lastRule;
        const char *topicName, *topicWord;
        void *riddle;
        int tries;
        void *petkind;
        void *rdeck;
        void *x, *m, *focus, *redo, *intent;
        long t0;
    */
};

static Chat C;

// functions
const char *find_text(const tinystl::string &input, const char *const *find_array, const size_t size);
const char *find_text_single(const tinystl::string &input, const char *find);
tinystl::string topicOf(const tinystl::string &input);
tinystl::string norm(const tinystl::string &s);
tinystl::string forgetWhat(tinystl::string topic);
tinystl::string recall(tinystl::string topic, tinystl::string norm /*normalized data?*/);
tinystl::string pick(const char *const *option_array, const size_t size);
// return summary of memory (up to 7 memories returned)
tinystl::string summary();
tinystl::string andJoin(const List &table);

// hooks filled in by the knowledge module
// const char *EXT = {}, *KBX = {};
// wont be used → in C
/*
bool isalnum(unsigned char c)
{
    return (c >= '0' && c <= '9') ||
           (c >= 'A' && c <= 'Z') ||
           (c >= 'a' && c <= 'z');
}
*/
// remove "white space"
tinystl::string trim(const tinystl::string &s)
{
    const char *str = s.c_str();
    size_t len = s.size();

    size_t start = 0;
    while (start < len && str[start] == ' ')
    {
        start++;
    }

    size_t end = len;
    while (end > start && str[end - 1] == ' ')
    {
        end--;
    }

    return tinystl::string(str + start, end - start);
}

tinystl::string trim_big(const tinystl::string &s)
{
    const char *str = s.c_str();
    size_t start = 0;
    size_t end = s.size();

    while (start < end && (unsigned char)str[start] == ' ')
    {
        start++;
    }

    while (end > start)
    {
        unsigned char c = (unsigned char)(str[end - 1]);
        if (c == ' ' || c == '.' || c == '!' || c == '?' || c == ',')
        {
            end--;
        }
        else
        {
            break;
        }
    }

    tinystl::string out;
    out.reserve(end - start);

    for (size_t i = start; i < end; ++i)
    {
        unsigned char c = (unsigned char)str[i];
        if (c == '\'')
        {
            continue;
        }
        char lower_c = (char)tolower(c);
        out.append(&lower_c, &lower_c + 1);
    }

    return out;
}

tinystl::string slug(const tinystl::string &s)
{
    tinystl::string out;
    out.reserve(s.size());

    const char *str = s.c_str();
    bool prev_underscore = true; // skip leading _

    for (size_t i = 0; i < s.size(); ++i)
    {
        unsigned char c = static_cast<unsigned char>(str[i]);
        if (isalnum(c))
        {
            char lower_c = (char)(tolower(c));
            out.append(&lower_c, &lower_c + 1);
            prev_underscore = false;
        }
        else if (!prev_underscore)
        {
            out.append("_", &"_"[1]);
            prev_underscore = true;
        }
    }

    // remove trailing underscore if one was added
    if (out.size() && out.c_str()[out.size() - 1] == '_')
    {
        return tinystl::string(out.c_str(), out.size() - 1);
    }

    return out;
}

tinystl::string norm(const tinystl::string &s)
{
    tinystl::string out;
    out.reserve(s.size() + 2);

    // helper
    auto append_char = [&](char c)
    {
        out.append(&c, &c + 1);
    };

    // " " .. s
    append_char(' ');

    // strips leading spaces
    // gsub("^%s+", "")
    bool last_was_space = true;

    for (size_t i = 0; i < s.size(); ++i)
    {
        unsigned char c = static_cast<unsigned char>(s.c_str()[i]);

        if (c == '\'')
        {
            // gsub("'", "")
            continue;
        }
        else if (isalnum(c))
        {
            // s:lower() and %w
            append_char(static_cast<char>(tolower(c)));
            last_was_space = false;
        }
        else
        {
            // anything after is either whitespace (%s) or punctuation ([^%w%s])
            // → both become a single space (gsub("[^%w%s]", " "):gsub("%s+", " "))
            if (!last_was_space)
            {
                append_char(' ');
                last_was_space = true;
            }
        }
    }

    //" " .. s .. " "
    if (!last_was_space || out.size() == 1)
    {
        // String ended with a word; add the trailing padding space
        // String was empty or contained only stripped characters: returns two spaces
        append_char(' ');
    }
    // if out.size() > 1 and last_was_space is true, a trailing space was already added when removing whitespace, → no need for extra space
    return out;
}

void memory()
{
}

void add_memory()
{
}

void delete_memory()
{
}

tinystl::string brain(tinystl::string input)
{
    /*
    want to do:
    1. memory stuff
    2. jokes/riddles
    4. favorite stuff
    5. pull from appvars (FDOUT)
    6. dictionary if nothing else
    */
    dbg_printf("input %s", input.c_str());

    // set vars
    input = trim_big(input);
    tinystl::string s = norm(input);

    // tinystl::string subject = ;
    dbg_printf("input %s", input.c_str());
    tinystl::string topic = topicOf(input);
    // forget
    if (tinystl::string m = forgetWhat(input); m.size())
    {
        return m;
    }

    {
        if (find_text_single(input, "stop being"))
        {
            const char *filter[] = {
                "clingy",
                "possessive",
                "jealous",
            };
            if (find_text(input, filter, 3))
            {
                const char *options[] = {"okay okay, i'll dial it down. i just like you, that's all.", "got it. i'll chill. (still your biggest fan, though.)", "message received. less clingy. more cool. watch me."};
                return pick(options, 3);
            }
        }
    }

    {
        const char *filter[] = {
            "be more clingy",
            "be more possessive",
            "be clingier",
        };
        if (find_text(input, filter, 3))
        {
            const char *options[] = {"more clingy? you asked for it. :3", "okay! i'll be extra. you're mine. (joking. mostly.)"};
            return pick(options, 2);
        }
    }

    // recall

    if (tinystl::string m = recall(input, s); m.size())
    {
        return m;
    }

    return "";
    //
}

tinystl::string pick(const char *const *option_array, const size_t size)
{
    size_t randSelect = randInt(0, size - 1);
    return option_array[randSelect];
}

const char *find_text(const tinystl::string &input, const char *const *find_array, const size_t size)
{
    if (!find_array)
    {
        return nullptr;
    }
    for (size_t indexat = 0; indexat < size; indexat++)
    {
        const char *str = find_array[indexat];
        if (!str)
            continue;
        const char *found = strstr(input.c_str(), str);
        if (found)
        {
            return found;
        }
    }
    return nullptr;
}

const char *find_text_single(const tinystl::string &input, const char *find)
{
    if (!find)
    {
        return nullptr;
    }

    const char *found = strstr(input.c_str(), find);
    if (found)
    {
        return found + strlen(find);
    }
    return nullptr;
}

// stopWords, size_t stopCount
//  from appvar
// isStopWord
//  is in appvar.h/
// ADD isStopWord :done:
tinystl::string topicOf(const tinystl::string &input)
{
    tinystl::string best;
    const char *str = input.c_str();
    size_t len = input.size();

    size_t i = 0;
    while (i < len)
    {
        // skip start non alphabets
        // for w in s:gmatch("%a+") do
        while (i < len && !isalpha((unsigned char)str[i]))
        {
            i++;
        }
        // end of word
        size_t start = i;
        while (i < len && isalpha((unsigned char)str[i]))
        {
            i++;
        }

        size_t wordLen = i - start;
        //      if not best or #w >= #best then best = w end
        // revrtsed so thay skip malloc
        if (wordLen >= 4 && wordLen >= best.size())
        {
            tinystl::string candidate(str + start, wordLen);
            // if #w >= 4 (aboveh and not P.STOP[w] then
            if (!(isStopWord(candidate)))
            {
                best = candidate;
            }
        }
    }

    return best; // empty if no topic
}

tinystl::string forgetWhat(tinystl::string topic)
{
    const char *topic_c_str = topic.c_str();
    const char *what = nullptr;
    {
        if (const char *m = find_text_single(topic, "forget my "); m == topic_c_str + 10 && *m != '\0')
        {
            what = m;
        }
        else if (const char *m = find_text_single(topic, "forget "); m == topic_c_str + 7 && *m != '\0')
        {
            what = m;
        }
    }
    if (!what)
        return "";
    {
        if (const char *m = find_text_single(topic, "the "); m == topic_c_str + strlen(m) && *m != '\0')
        {
            what = m;
        }
        else if (const char *m = find_text_single(topic, "about "); m == topic_c_str + strlen(m) && *m != '\0')
        {
            what = m;
        }
    }

    // should return pointers later

    // what:find("everything") or what == "all" or what:find("memory") or what:find("memories") then
    if (find_text_single(what, "everything") || strcmp(what, "all") == 0 || find_text_single(what, "memory") || find_text_single(what, "memories"))
        return "@confirm@are you sure? that wipes everything i know about you. type yes to wipe it, or no to keep it.";
    // if what:find("name") and what:find("your")
    if (find_text_single(what, "name") && find_text_single(what, "your"))
    {
        C.palname = "";
        return "okay, i'm just Companion again.";
    }
    if (find_text_single(what, "name"))
    {
        C.username = "";
        return "poof. i forgot your name. you can tell me again whenever.";
    }
    if (find_text_single(what, "age") || find_text_single(what, "old"))
    {
        C.age = 0;
        return "forgotten. i don't know how old you are anymore.";
    }
    if (find_text_single(what, "like"))
    {
        C.has.likes.clear();
        return "okay, i forgot what you like.";
    }
    if (find_text_single(what, "hate") || find_text_single(what, "dislike"))
    {
        C.has.dislikes.clear();
        return "okay, i forgot what you dislike.";
    }
    if (find_text_single(what, "pet"))
    {
        C.has.pets.clear();
        return "forgotten. i don't know about your pets anymore.";
    }
    {
        const char *filter[] = {
            "friend",
            "people",
            "family",
        };
        if (find_text(what, filter, 3))
        {
            C.has.relative.clear();;
            return "okay, i forgot the people you told me about.";
        }
    }

    //("favorite") no british people
    if (find_text_single(what, "favorite"))
    {
        C.has.favorites.clear();
        return "gone. i forgot your favorites.";
    }

    {
        const char *filter[] = {
            "city",
            "home",
            "live",
            "location"};
        if (find_text(what, filter, 4))
        {
            C.has.location.clear();
            return "forgotten. i don't know where you live.";
        }
    }
    {
        const char *filter[] = {
            "work",
            "school",
            "job",
        };
        if (find_text(what, filter, 3))
        {
            C.has.job = {};
            return "forgotten. i don't know what you do.";
        }
    }
    // what:find("mood") or what:find("feeling")

    {
        const char *filter[] = {
            "mood",
            "feeling",
        };
        if (find_text(what, filter, 2))
        {
            C.has.mood.clear();
            return "okay, i forgot how you were feeling.";
        }
    }

    if (find_text_single(what, "birthday"))
    {
        C.has.favorites.clear();
        return "forgotten. i don't have your birthday anymore.";
    }
    // note list goals
    // note
    if (find_text_single(what, "note"))
    {
        C.has.notes.clear();
        return "okay, i tore up all your notes.";
    }
    // list
    {
        const char *filter[] = {
            "list",
            "todo",
            "remainder",
            "task",
        };
        if (find_text(what, filter, 4))
        {
            C.has.list.clear();
            return "your list is cleared.";
        }
    }
    // goal
    if (find_text_single(what, "goal"))
    {
        C.has.goals.clear();
        return "okay, i forgot your goals.";
    }

    {
        const char *filter[] = {
            "game",
            "show",
            "movie",
            "watch",
            "play",
            "wishlist",
        };
        if (find_text(what, filter, 6))
        {
            C.has.played.clear();
            C.has.watched.clear();
            return "forgotten. i don't know what you play or watch anymore.";
        }
    }
    // word
    if (find_text_single(what, "word"))
    {
        C.has.words_def.clear();
        return "okay, i forgot the words you taught me";
    }
    {
        const char *filter[] = {
            "moment",
            "last time",
            "what i did",
        };
        if (find_text(what, filter, 3))
        {
            C.has.moments.clear();
            return "okay, i forgot those moments.";
        }
    }
    // word
    if (find_text_single(what, "topic"))
    {
        C.has.topics.clear();
        return "forgotten. i don't track what we talk about anymore.";
    }

    {
        const char *filter[] = {
            "learnt",
            "learn",
        };
        if (find_text(what, filter, 2))
        {
            C.has.learnt.clear();
            return "okay, i wiped everything i learned from your messages. fresh brain!";
        }
    }

    {
        const char *filter[] = {
            "taught",
            "teach",
        };
        if (find_text(what, filter, 2))
        {
            C.has.taught_replies.clear();
            return "forgotten all the replies you taught me.";
        }
    }

    return "hmm, i'm not sure what that is. try forget my name, forget my likes, forget my notes, or forget everything.";
}

tinystl::string recall(tinystl::string topic, tinystl::string norm)
{
    {
        const char *filter[] = {
            "what do you know",
            "what do you remember",
            "tell me what you know",
            "what have i told you",
        };
        if (find_text(norm, filter, 4))
        {

            return "";
        }
    }

    return "";
}

tinystl::string summary()
{
    List p;
    if (C.username.size())
    {
        tinystl::string msg = "your name is ";
        msg.append(C.username.c_str(), C.username.c_str() + C.username.size());
        p.insert(msg);
    }

    if (C.age.size())
    {
        tinystl::string msg = "you're ";
        msg.append(C.age.c_str(), C.age.c_str() + C.age.size());
        p.insert(msg);
    }

    if (C.has.location.size())
    {
        tinystl::string msg = "you're in ";
        msg.append(C.has.location.c_str(), C.has.location.c_str() + C.has.location.size());
        p.insert(msg);
    }

    if ((uint8_t)C.has.job)
    {
        tinystl::string msg = "you're a ";
        const char *msg2 = Job_string[(uint8_t)C.has.job];
        msg.append(msg2, msg2 + strlen(msg2));
        p.insert(msg);
    }

    if (C.has.likes.size())
    {
        tinystl::string msg = "you like ";
        const tinystl::string temp = andJoin(C.has.likes);
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        p.insert(msg);
    }

    if (C.has.dislikes.size())
    {
        tinystl::string msg = "you're not into ";
        const tinystl::string temp = andJoin(C.has.dislikes);
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        p.insert(msg);
    }

    if (C.has.favorites.size())
    {
        for (const auto &entry : C.has.favorites)
        {
            tinystl::string msg = "your favorite ";
            msg.append(entry.first.c_str(), entry.first.c_str() + entry.first.size());
            const char *ismsg = " is ";
            msg.append(ismsg, ismsg + 4);
            msg.append(entry.second.c_str(), entry.second.c_str() + entry.second.size());
            p.insert(msg);
        }
    }

    if (C.has.pets.size())
    {
        for (const auto &entry : C.has.pets)
        {
            tinystl::string msg = "you have a ";
            const char *pet_type = Pet_string[(uint8_t)entry.first];
            msg.append(pet_type, pet_type + strlen(pet_type));

            if (entry.second.size())
            {
                const char *ismsg = " named ";
                msg.append(ismsg, ismsg + 7);
                msg.append(entry.second.c_str(), entry.second.c_str() + entry.second.size());
            }
            p.insert(msg);
        }
    }

    if (C.has.relative.size())
    {
        for (const auto &entry : C.has.relative)
        {
            tinystl::string msg = "your ";
            const char *relative_type = Relative_string[(uint8_t)entry.first];
            msg.append(relative_type, relative_type + strlen(relative_type));

            if (entry.second.size())
            {
                const char *ismsg = " is ";
                msg.append(ismsg, ismsg + 4);
                msg.append(entry.second.c_str(), entry.second.c_str() + entry.second.size());
            }
            p.insert(msg);
        }
    }

    if (C.has.played.size())
    {
        tinystl::string msg = "you're playing ";
        const tinystl::string temp = andJoin(C.has.played);
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        p.insert(msg);
    }

    if (C.has.watched.size())
    {
        tinystl::string msg = "you're into ";
        const tinystl::string temp = andJoin(C.has.watched);
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        p.insert(msg);
    }

    if (C.has.goals.size())
    {
        tinystl::string msg = "you're goal is ";
        const tinystl::string temp = andJoin(C.has.goals);
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        p.insert(msg);
    }

    if (C.has.list.size())
    {
        tinystl::string msg = "you're have ";
        const char* temp2 = " thing(s) on your list";
        const tinystl::string temp = std::to_string(C.has.list.size()).c_str();
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        msg.append(temp2, temp2 + 22);
        p.insert(msg);
    }

    if (C.has.notes.size())
    {
        tinystl::string msg = "i'm keeping ";
        const char* temp2 = " note(s) for you";
        const tinystl::string temp = std::to_string(C.has.notes.size()).c_str();
        msg.append(temp.c_str(), temp.c_str() + temp.size());
        msg.append(temp2, temp2 + 16);
        p.insert(msg);
    }

    if (C.has.event.size())
    {
        tinystl::string msg = "you mentioned a ";
        msg.append(C.has.event.c_str(), C.has.event.c_str() + C.has.event.size());
        p.insert(msg);
    }
    /*
  if D.event then p[#p + 1] = "you mentioned a " .. D.event end
  if D.mood then p[#p + 1] = "you were feeling " .. D.mood .. " last time" end
  if #p == 0 then
    return "not much yet! tell me about you: my name is..., i like..., my favorite color is..."
  end
    */
    return "";
}

tinystl::string andJoin(const List &table)
{
    size_t count = table.size();
    size_t index = 0;
    tinystl::string output;

    for (const auto &item : table)
    {
        if (index > 0)
        {
            if (index + 1 == count)
            {
                const char *sep = " and ";
                output.append(sep, sep + 5);
            }
            else
            {
                const char *sep = ", ";
                output.append(sep, sep + 2);
            }
        }
        output.append(item.c_str(), item.c_str() + item.size());
        ++index;
    }
    return output;
}