"""
Used to create appvars and such
"""

import struct
import os

words = {
        "input":{ 
            "hello": ["HI", "HELLO", "hey", "hiya", "yo", "sup", "hola", "howdy", "heya", "greetings", "hewwo", "henlo"],
            "good_morning": ["good morning","morning","gm"],
            "good_night":["good night","night","goodnight","gn","sleepy","tired","sleep","bed","nap"],
        },  "output": { 
            "hello": [
                "hi {n}! so happy you're here :3",
                "heyyy {n}! what are we up to today?",
                "hello hello! i was just blinking at the wall, you came at the perfect time.",
                "oh hi! type me anything, i love chatting.",
                "yo {n}! welcome back to the little green screen.",
                "hiya! my favorite person to talk to just showed up :3",
                "hey hey hey! how's your day going?",
                "hello {n}! ready to hang out?",
                "sup! i'm doing pixel things. you?",
                "hewwo! (i'm trying to be cute, is it working?)",],
            "good_morning":[
                "good morning {n}! did you sleep okay?",
                "morning! i hope today is gentle with you :3",
                "gm gm! caffeine or just vibes?",
                "rise and shine! my pixels are already awake.",
                "good morning! today is a fresh page. let's fill it.",],
            "good_night":[
                "sleep sounds nice. rest is productive too, you know.",
                "goodnight {n}! i'll keep the screen warm for you :3",
                "tired? drink some water and be kind to yourself.",
                "naps are underrated. 20 minutes can fix a lot.",
                "go get some rest, {n}. i'll be right here when you wake up.",
                "sweet dreams! may your dreams have no homework in them.",
                "i don't sleep, but i like the idea of it. so cozy.",
                "if you can't sleep, try counting pixels. i have 79 per row.",],
}}



def capitlize(items):
    temp={}
    for key,value in items.items():
        temp[key] = [s.upper() for s in value]
    return temp

def pack(items, path):
    global prev_count
    global amount_count
    global prev_key
    stringsarr=[]
    stringscounts=[]
    stringsamountcounts=[]
    for key,value in items.items():
        stringsarr.extend(value)
        if prev_key != 0:
            print("prev_key"+prev_key)
            prev_count+=len(items[prev_key])
            print("amount_count: " + str(prev_count))
        else:
            prev_count+=0
        
        stringscounts.append(prev_count)
        amount_count=len(items[key])
        prev_key=key
        stringsamountcounts.append(amount_count)
        print(key)
        print(len(value))
    print("Total string in " + path + ": " + str(len(stringsarr))) #["","","",""]
    
    data=[]
    pos=2 + 2 * len(stringsarr)
    offsets=[]
    
    for s in stringsarr:
        data.append(s.encode("ascii") + b"\0") ##do items in char
    for d in data:
        offsets.append(pos)
        pos += len(d)
    with open(path, "wb") as f:
        f.write(struct.pack("<H", len(stringsarr)))
        for o in offsets:
            f.write(struct.pack("<H", o))
        f.write(b"".join(data))
    
    #define in cpp
    
    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"//index start of new topic in {path[:-4]}\nextern const uint8_t {path[:-4]}_pointer[] = {{\n")
        for i in stringscounts:
            f.write(f"\t{i},\n")
        f.write(f"}};\nextern const size_t {path[:-4]}_pointer_len = sizeof({path[:-4]}_pointer);\n\n")

    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"//index start of new topic in {path[:-4]}\nextern const uint8_t {path[:-4]}_count[] = {{\n")
        for i in stringsamountcounts:
            f.write(f"\t{i},\n")
        f.write(f"}};\nextern const size_t {path[:-4]}_count_len = sizeof({path[:-4]}_count);\n\n")
        

    ## at the end it will be the {positions of strings, strings}
    ## WILL NEED TO BE UPDATED FOR OUTPUT FOR OBVIOUS REASONS

#redefine cpp
try:
    os.remove("src/appvar_lengths.cpp")
    os.remove("src/appvar_lengths.h")
except FileNotFoundError:
    print("appvar_lengths.cpp no exist")
    print("appvar_lengths.h no exist")

with open("src/appvar_lengths.cpp", "a") as f:
    f.write(f"""
#include <string.h>
#include <stdint.h>

enum class Sentences: uint8_t
{{
    {list(words["input"])[0]} = 0,
    {",\n\t".join([s for s in list(words["input"])[1:]])+",\n"}
}};
""")

with open("src/appvar_lengths.h", "a") as f:
    f.write(f"""
#include <stdint.h>

#pragma once

enum class Sentences: uint8_t
{{
    {list(words["input"])[0]} = 0,
    {",\n\t".join([s for s in list(words["input"])[1:]])+",\n"}
}};

//index start of new topic in FDINPUT
extern const uint8_t FDINPUT_pointer[];
//index start of new topic in FDOUTPUT
extern const uint8_t FDOUTPUT_pointer[];

//count of topics in FDINPUT
extern const uint8_t FDINPUT_count[];
//count of topics in FDOUTPUT
extern const uint8_t FDOUTPUT_count[];

extern const size_t FDINPUT_pointer_len;
extern const size_t FDOUTPUT_pointer_len;

extern const size_t FDINPUT_count_len;
extern const size_t FDOUTPUT_count_len;
""")

prev_key = 0
amount_count = 0
prev_count = 0
pack(capitlize(words["input"]),"FDINPUT.bin")
prev_key = 0
amount_count = 0
prev_count = 0#-len(words["output"][list(words["output"])[0]])
pack(words["output"],"FDOUTPUT.bin")
