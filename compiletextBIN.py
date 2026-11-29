"""
Used to create appvars and such
"""

import struct

words = {"hello":[[
"HI", "HELLO", "hey", "hiya", "yo", "sup", "hola", "howdy", "heya", "greetings", "hewwo", "henlo"],[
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
    return [s.upper() for s in items]

def pack(items, path):
    print(items)
    data = [s.encode("ascii") + b"\0" for s in items] ##do items in char
    pos = 2 + 2 * len(items)
    offsets = []
    for d in data:
        offsets.append(pos)
        pos += len(d)
    with open(path, "wb") as f:
        f.write(struct.pack("<H", len(items)))
        for o in offsets:
            f.write(struct.pack("<H", o))
        f.write(b"".join(data))

    ## at the end it will be the {positions of strings, strings}
    ## WILL NEED TO BE UPDATED FOR OUTPUT FOR OBVIOUS REASONS

pack(capitlize(words["hello"][0]),"FDINPUT.bin")
pack(words["hello"][1],"FDOUTPUT.bin")