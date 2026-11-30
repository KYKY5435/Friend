"""
Used to create appvars and such
"""

import struct
import os

words = {
        "input":[ 
            "hello": [
"HI", "HELLO", "hey", "hiya", "yo", "sup", "hola", "howdy", "heya", "greetings", "hewwo", "henlo"]
    ],  "output": [ 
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
    "hewwo! (i'm trying to be cute, is it working?)",
]]}

def capitlize(items):
    temp=[]
    for i in items:
        temp.append([s.upper() for s in i])
    return temp

def pack(items, path):
    stringsarr=[]
    stringscounts=[]
    for key,value in items.items():
        stringsarr.extend(value)
        stringscounts.append(value)
        print(key)
        print(len(value))
    print(len(stringsarr)) #["","","",""]
    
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
        f.write(f"const uint8_t {path[:-4]}[] = {{\n")
        for item in my_list:
            f.write(f"  {item},\n")
        f.write("};\n\n")
        

    ## at the end it will be the {positions of strings, strings}
    ## WILL NEED TO BE UPDATED FOR OUTPUT FOR OBVIOUS REASONS

#redefine cpp
try:
    os.remove("src/appvar_lengths.cpp")
except FileNotFoundError:
    print("appvar_lengths.cpp no exist")

with open("src/appvar_lengths.cpp", "a") as f:
    f.write(f"""
#include <string.h>
#include <stdint.h>

enum class Sentences: uint8_t
{{
    {list(words["input"])[1]} = 0,
    {s+",\n" for s in list(words["input"])[2:]}
}};
""")

pack(capitlize(words["input"]),"FDINPUT.bin")
pack(words["output"],"FDOUTPUT.bin")