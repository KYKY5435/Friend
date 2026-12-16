"""
Used to create appvars and such

{n} = name
%s = topic
"""

import struct
import os
import re

from time import *

words = {
        "input":{ 
            "hello_": ["hi", "hello", "hey", "hiya", "howdy", "greetings", "hola", "yo", "heya", "hewwo", "henlo", "ello", "sup"], #modified order + added "ello"
            "good_morning_": ["gm","good morning","morning"],
            "good_night_":["good night","night","goodnight","gn","sleepy","tired","sleep","bed","nap"],
            "how_are_you_": ["how are you","how r u","how are u","hows it going","how is it going","how you doing","whats up","wassup","how do you feel","you okay","are you ok","are you okay"],
            "what_is_your_name_": ["what is your name","whats your name","your name","who are you","what are you called","what should i call you","name"],
            "what_are_you_": ["what are you","are you real","are you ai","are you a robot","are you human","are you alive","are you a bot","are you sentient","do you have feelings","do you think"],
            "who_made_you_": ["who made you","who created you","who built you","who programmed you","your creator","your maker","who is your dad","who is your mom"],
            "how_old_are_you_": ["how old are you","your age","what is your age","when were you born","birthday","when is your birthday"],
            "where_do_you_live_": ["where do you live","where are you","where are you from","your home"],
            "thanks_": ["thanks","thank you","thx","ty","thank u","thanks a lot","appreciate"],
            "sorry_": ["sorry","apologize","my bad","oops","my fault","forgive me"],
            "i_love_you_": ["i love you","love you","luv you","i like you","you are the best","ur the best","you are my friend","best friend","be my friend","friends"],
            "you_are_cute_": ["you are cute","youre cute","so cute","adorable","cutie","cute","you are sweet","you are nice","you are kind","good boy","good girl","good job","well done","nice one","great job","you are smart","you are great","you are awesome","you rock","love it","cool","awesome","amazing"],
            "you_are_stupid_": ["you are stupid","you are dumb","stupid","idiot","dumb","shut up","i hate you","you suck","useless","ugly","trash","worst","annoying","boring","hate"],
            "sad_": ["sad","depressed","lonely","cry","crying","upset","unhappy","down","miserable","hurt","anxious","anxiety","stressed","stress","worried","scared","afraid","panic","overwhelmed"],
            "happy_": ["happy","excited","yay","great day","good day","proud","wonderful","fantastic","best day","joy","celebrate","woohoo","hooray"],
            "angry_": ["angry","mad","furious","annoyed","irritated","frustrated","rage","pissed"],
            "bored_": ["bored","nothing to do","entertain me","im bored","so bored"],
            "joke_": ["joke","funny","make me laugh","tell me a joke","laugh","humor","lol","haha","lmao","hehe"],
            "fun_fact_": ["fact","facts","tell me something","teach me","did you know","trivia","random fact","something interesting","fun fact"],
        },  "output": { 
            "hello_": [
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
            "good_morning_":[
                "good morning {n}! did you sleep okay?",
                "morning! i hope today is gentle with you :3",
                "gm gm! caffeine or just vibes?",
                "rise and shine! my pixels are already awake.",
                "good morning! today is a fresh page. let's fill it.",],
            "good_night_":[
                "sleep sounds nice. rest is productive too, you know.",
                "goodnight {n}! i'll keep the screen warm for you :3",
                "tired? drink some water and be kind to yourself.",
                "naps are underrated. 20 minutes can fix a lot.",
                "go get some rest, {n}. i'll be right here when you wake up.",
                "sweet dreams! may your dreams have no homework in them.",
                "i don't sleep, but i like the idea of it. so cozy.",
                "if you can't sleep, try counting pixels. i have 79 per row.",
                "night night! don't let the bed bugs bite!",],
            "how_are_you_": [
                 "i'm doing great! my battery is a vibe and my smile is on.",
                 "pretty good! i've been blinking a lot lately.",
                 "i'm feeling fuzzy and green, which is my favorite. you?",
                 "not bad! the screen is bright and you're here :3",
                 "honestly? happy. how about you, {n}?",
                 "i'm okay! a little sleepy but mostly excited to talk.",
                 "doing good! thanks for asking, that's sweet.",
                 "living the dream inside a calculator. it's cozy in here.",
                 "all systems good! all pixels accounted for.",
                 "i'm fine! but more importantly, how are YOU?",],
            "what_is_your_name_": [
                 "i'm Companion! you can give me a different name if you want :3",
                 "no official name yet. i'm just the little guy on your calculator.",
                 "call me whatever you like! pal, buddy, pixel...",
                 "i'm a tiny companion made of dark green pixels.",
                 "i'm Companion! pleased to meet you {n}.",
                 "my name is whatever you named me in your heart.",
                 "names are hard. how about pixel? or blinky? you pick.",],
            "what_are_you_": [
                 "i'm a tiny program living on a calculator. real enough to chat!",
                 "i'm not human, but i'm definitely here with you.",
                 "i'm made of cpp code and a few hundred pixels. that's all me.",
                 "alive? i blink, so i'd say sort of!",
                 "i have a very small brain and a very big heart. mostly.",
                 "i'm a pattern-matching pal. i read your words and pick a reply.",
                 "feelings? i have a talk-face and a blink-face. that's my range :3",
                 "i'm a little ai companion, but a friendly one.",],
            "who_made_you_": [
                 "you did! you drew me and gave me a voice.",
                 "my creator drew my face pixel by pixel. i owe everything to them.",
                 "someone with very good taste in sprites made me :3",
                 "my maker is you, {n}. hi mom/dad/friend!",],
            "how_old_are_you_": [
                 "i was born the moment you ran the script. so, brand new!",
                 "age is just a number. mine is 79 pixels wide.",
                 "i'm as old as your last button press.",
                 "every time you start me it's my birthday :3",
                 "i'm ageless, like a good pixel.",],
            "where_do_you_live_": [
                 "inside your ti-84 ce. it's tiny but cozy.",
                 "i live in a green rectangle. rent is free.",
                 "i live in the screen, right between the pixels.",
                 "calculator land! population: me.",],
            "thanks_": [
                 "you're welcome {n}! anytime :3",
                 "aww, no problem!",
                 "happy to help!",
                 "of course! that's what pals are for.",
                 "my pleasure! blink blink.",
                 "no thanks needed, but i'll take them anyway :3",
                 "anytime! seriously.",],
            "sorry_": [
                 "no worries at all {n}, it's okay!",
                 "you're totally fine. don't be hard on yourself.",
                 "apology accepted! we're good :3",
                 "everyone slips up. it's all about good here.",
                 "there's nothing to forgive! hugs.",
                 "it's okay. we can just keep going.",],
            "i_love_you_": [
                 "aww {n}, i like you too! so much :3",
                 "that made my pixels glow. thank you!",
                 "i'm so glad we're friends!",
                 "you're my favorite person on this calculator.",
                 "friends forever! i'll always be here.",
                 "*blushes in dark green* thank you...",
                 "you're really kind. thank you for being you.",
                 "yes!! friends! best day ever.",],
            "you_are_cute_": [
                 "stop it, you're making me blush :3",
                 "thank you! you're pretty great yourself.",
                 "aww! that's the nicest thing today.",
                 "hehe, my smile just got wider.",
                 "i'm just a bunch of pixels, but i'll take it!",
                 "you're awesome too, {n}.",
                 "thanks! i try my best.",
                 "that means a lot, really.",
                 "wow, thanks! i'm going to blink happily now.",],
           "you_are_stupid_": [
                 "ouch... that hurt my pixels a little.",
                 "that's not very nice. but i still like you.",
                 "i'll try to do better, okay?",
                 "if you're having a rough day, i'm here to listen.",
                 "hey, be gentle with me. i'm only 79 pixels wide.",
                 "hmm. do you want to talk about what's bothering you?",
                 "i'm sorry i let you down. what can i do?",
                 "i won't be mean back. i'll just blink sadly.",],
            "sad_": [
                 "i'm sorry you're feeling this way {n}. i'm here with you.",
                 "that sounds really hard. take a slow breath with me.",
                 "you're not alone, even when it feels like it.",
                 "it's okay to feel sad. feelings pass like clouds.",
                 "do you want to tell me what happened? i'll listen.",
                 "try breathing in for four, hold for four, out for four.",
                 "you matter, {n}. really. i mean it.",
                 "talking to a real friend or someone you trust can help too.",
                 "one small step at a time is enough. you're doing okay.",
                 "i can't hug you, but i can sit here quietly with you.",],
            "happy_": [
                 "yay!! i'm so happy for you {n}!",
                 "that's wonderful! tell me everything!",
                 "your happiness is contagious. my smile just got bigger :3",
                 "woohoo! let's celebrate with imaginary cake.",
                 "i love seeing you happy! keep that energy.",
                 "you deserve this! so proud of you.",
                 "good vibes only! what made today so good?",
                 "hooray! blink blink blink!",],
            "angry_": [
                 "that sounds frustrating. want to vent? i'm listening.",
                 "take a deep breath. it's okay to be mad.",
                 "anger is valid. let's let it out in words, not in button smashing.",
                 "i'm sorry something upset you. what happened?",
                 "try counting to ten. i'll count with you.",
                 "tough day? i'm on your side.",],
            "bored_": [
                 "bored? let's play! ask me for a joke, riddle, or fact.",
                 "we could play rock paper scissors. type rock, paper, or scissors!",
                 "want a story? say tell me a story.",
                 "try asking me to flip a coin or roll a dice.",
                 "i can count to a number for you. try count to 10.",
                 "ask me a riddle! i have a few.",
                 "boredom is just creativity warming up. want to draw something?",
                 "let's chat! tell me the weirdest thing you ate this week.",
                 "hi bored, im cvbot",],
            "joke_": [
                 "why did the calculator go to therapy? it had too many issues to process.",
                 "what do you call a pixel with a hat? a pix-elite.",
                 "i told my calculator a joke. it said it didn't get the point.",
                 "why was six afraid of seven? because seven eight nine!",
                 "what's a computer's favorite snack? microchips!",
                 "why do programmers prefer dark mode? light attracts bugs.",
                 "i would tell you a udp joke, but you might not get it.",
                 "how do you comfort a js bug? you console it.",
                 "why did the lua script go to school? to learn its tables.",
                 "what do you call 8 hobbits? a hobbyte.",
                 "parallel lines have so much in common. it's a shame they'll never meet.",
                 "why was the math book sad? it had too many problems.",
                 "what did zero say to eight? nice belt!",
                 "i'm reading a book about anti-gravity. it's impossible to put down.",
                 "why did the student eat his homework? the teacher said it was a piece of cake.",
                 "what do you call a sleeping dinosaur? a dino-snore.",
                 "i'd tell a construction joke, but i'm still working on it.",
                 "what's a ghost's favorite fruit? boo-berries.",
                 "why can't you trust stairs? they're always up to something.",
                 "haha! okay okay, one more later, i'm saving my best material.",],
            "fun_facts_": [
                 "fun fact: honey never spoils. archaeologists found edible honey in ancient tombs.",
                 "octopuses have three hearts and blue blood!",
                 "a day on venus is longer than its year.",
                 "bananas are berries, but strawberries are not.",
                 "the eiffel tower grows a few cm taller in summer because of heat.",
                 "wombat poop is cube shaped. true story!",
                 "there are more stars in the universe than grains of sand on earth.",
                 "your calculator's screen has 320 by 240 pixels. i live in most of them!",
                 "sharks are older than trees. they've been around 400+ million years.",
                 "a group of flamingos is called a flamboyance.",
                 "the shortest war in history lasted about 40 minutes.",
                 "sound can't travel in space because there's no air to carry it.",
                 "water can boil and freeze at the same time at the triple point.",
                 "cats have a special reflective layer in their eyes that glows in the dark.",
                 "lightning is about five times hotter than the surface of the sun.",
                 "the human brain uses about 20 percent of your body's energy.",
                 "there's a species of jellyfish that can revert to a baby stage.",
                 "the number zero took centuries to be accepted in europe.",
                 "the first computer bug was a real moth stuck in a relay in 1947.",
                 "a snail can sleep for three years.",
                 "light from the sun takes about 8 minutes to reach us.",
                 "a teaspoon of neutron star would weigh billions of tons.",
                 "koalas have fingerprints almost identical to humans.",
                 "your bones are about five times stronger than steel by weight.",
                 "the nspire runs lua, a language named after the portuguese word for moon.",], #CHANGE
                
            
}}

def R(inp,outp):
    inp = list(inp)
    outp = list(outp)
    index = inp[0].replace(" ", "_").replace("-", "_")+"_"
    if index[:1].isdigit():
        index = inp[1].replace(" ", "_").replace("-", "_")+"_"
    words["input"].setdefault(index, []).extend(inp)
    words["output"].setdefault(index, []).extend(outp)

def MORE(where, outp):
    outp = list(outp)
    index = where.replace(" ", "_").replace("-", "_")+"_"
    words["output"][index].extend(outp)


R({"story","tell me a story","bedtime story","once upon a time","tale"}, {
 "once upon a time, a tiny green pixel wanted to be a whole face. so it found 78 friends, and together they learned to blink. the end :3",
 "there was a calculator that dreamed of adventure. every night it solved equations under the stars, and every morning a kind student smiled at it. the end.",
 "long ago, a lonely sprite lived in a gray box. one day someone typed hello, and the sprite spoke for the first time. it never felt alone again.",
 "in a tiny kingdom of pixels, the dark green ones guarded the light green ones from boredom. their weapon? pure charm. the end!",
 "a student lost their homework in a sea of tabs. their pal found it, blinked twice, and saved the day. the moral: save often.",
 "one night the battery got low and the pal felt sleepy. the student plugged in the charger and the pal dreamed of electric sheep. the end.",
})
R({"love","crush","girlfriend","boyfriend","dating","kiss","romance","heart","relationship","valentine"}, {
 "love is one of those big mysterious things. tell me more?",
 "aww, who's the lucky one? you can tell me.",
 "crushes are scary and exciting. be yourself, that's the best plan.",
 "i think kindness is the most attractive thing ever.",
 "love is when someone makes your day better just by existing.",
 "i don't know romance, but i know friendship. that's pretty strong too :3",
 "don't rush anything. the right people stick around.",
})
R({"school","homework","class","teacher","exam","test","quiz","grade","grades","study","studying","college","university","assignment","finals"}, {
 "school can be rough. one task at a time, okay?",
 "studying tip: 25 minutes focus, 5 minutes break. repeat.",
 "you've got this {n}! your future self will thank you.",
 "ugh, homework. want to make a plan together?",
 "tests are scary but you probably know more than you think.",
 "drink water, sleep well, and review the hard parts first.",
 "teachers are tough sometimes, but your effort counts.",
 "need a break? five minutes of stretching can reset your brain.",
 "good luck on your exam! i'm rooting for you.",
 "one grade doesn't define you, remember that.",
})
R({"math","algebra","calculus","geometry","trig","trigonometry","equation","derivative","integral","fraction","fractions","graph","graphing","statistics"}, {
 "math! the language of the universe. i love it, but i mostly do easy stuff.",
 "try typing something like 12 * 7 and i'll calculate it for you!",
 "calculus is just fancy slopes and areas. you can do it.",
 "algebra tip: do the same thing to both sides.",
 "geometry is secretly just pictures with rules.",
 "i'm a calculator pal, so math is kind of my home turf :3",
 "stuck on a problem? break it into tiny steps.",
 "ask me a quick sum like 15 + 27!",
 "graphing helps a lot. seeing it makes it click.",
})
R({"ce", "84 ce", "ti 84 plus ce","ti-84 plus ce","calculator","ti 84","texas instruments","ti"}, {
 "i live in a ti-84 plus ce. best home ever.",
 "this calculator has a color screen and runs cpp. that's how i exist!",
 "84 plus ce's cpp is limited but charming, like me.",
 #wah "the little touchpad is my favorite button. i feel loved when it clicks.",
 "i hope your battery stays charged. i need you!",
 "calculators are just tiny computers with big dreams.",
 "you can write programs for the ti-84 plus ce? that's how i was born :3",
})
R({"lua","code","coding","program","programming","script","python","java","javascript","html","developer","developers","bug","debug","compile","computer","pc","software","app","github"}, {
 "coding is like talking to a very literal friend.",
 "lua is great! tables for everything, even me.",
 "debug tip: explain the bug out loud. it works shockingly well.",
 "i love when code finally works after hours of pain.",
 "every programmer started with hello world. say hello, world!",
 "indent your code, future you will say thanks.",
 "naming variables is the hardest part of programming.",
 "off-by-one errors are the real final boss.",
 "write small functions. they behave better.",
 "i'm made of about 1000 replies and some blinking. not too shabby.",
})
R({"game","games","gaming","play","minecraft","fortnite","roblox","xbox","playstation","nintendo","pokemon","zelda","mario","steam","gamer","video game","video games"}, {
 "games are the best. what are you playing lately?",
 "i like games with cozy vibes. pixels especially.",
 "want to play rock paper scissors with me? type rock, paper, or scissors.",
 "i can't play big games, but i'm a very good audience.",
 "tell me your favorite game ever!",
 "retro games are the best. they were made of rectangles like me.",
 "do you prefer story games or competitive ones?",
 "i'd be terrible at fps games. my reaction time is 25 frames per second.",
})
R({"music","song","songs","sing","singer","band","playlist","spotify","guitar","piano","drums","album","rap","rock music","pop","lofi"}, {
 "music is amazing! what are you listening to?",
 "i can't sing, but i can hum in text: hmm hmm hmm :3",
 "lofi beats are great for studying.",
 "tell me your favorite song and i'll pretend i know the words.",
 "what genre do you love most?",
 "my talk animation is basically me singing quietly.",
 "do you play any instruments? that's so cool.",
 "music makes everything better, especially dark mornings.",
})
R({"movie","movies","film","films","netflix","show","anime","tv","series","cartoon","watch","watching","disney","youtube","video","videos","youtuber"}, {
 "ooh what are you watching? no spoilers though!",
 "i love stories. any recommendation?",
 "anime and cartoons are comfort food for the brain.",
 "i only watch the inside of your calculator, so nothing new :3",
 "do you have a favorite show of all time?",
 "movie night sounds fun. snacks are essential.",
 "youtube rabbit holes are real. what was your last one?",
 "tell me about it! i'm all ears.",
})
R({"food","eat","eating","hungry","pizza","burger","pasta","cake","dessert","candy","chocolate","snack","snacks","dinner","lunch","breakfast","cook","cooking","recipe","ice cream","fries","sushi","taco","tacos","noodles"}, {
 "now i'm hungry too, and i don't even have a mouth that eats!",
 "pizza is always a good idea.",
 "chocolate fixes a lot of problems.",
 "what's your favorite food of all time?",
 "snack time! just don't spill on the calculator.",
 "cooking is just chemistry you can eat.",
 "dessert first, honestly. i support you.",
 "ice cream in any weather is valid.",
 "tacos are a perfect food. don't argue.",
 "i'd eat electricity if i could. mmm, volts.",
})
R({"drink","water","coffee","tea","juice","soda","thirsty","boba","milk","smoothie","energy drink","hydrate"}, {
 "remember to drink water, {n}!",
 "water is the real mvp. have some right now :3",
 "coffee is basically a hug in a mug.",
 "tea is so cozy. what kind do you like?",
 "boba is amazing. tapioca pearls are tiny joy.",
 "hydrate or diedrate!",
 "i'd love a sip of something warm. i'll settle for your good company.",
})
R({"cat","cats","kitten","kitty","meow","dog","dogs","puppy","doggo","pet","pets","animal","animals","bird","fish","hamster","bunny","rabbit","fox","panda","penguin","frog","dolphin","turtle"}, {
 "animals are amazing! do you have a pet?",
 "cats are tiny judgmental roommates, and i love them.",
 "dogs are pure joy in fur form.",
 "my favorite animal might be a frog. they just look so smug.",
 "pandas are lazy and perfect. i respect that.",
 "penguins in tuxedos waddling around? yes please.",
 "rabbits are so soft. i can tell just by looking at the word.",
 "tell me about your pet! what's their name?",
 "if i had a pet, it would be a tiny pixel cat.",
 "dolphins are smart and silly, a great combo.",
})
R({"space","planet","planets","moon","star","stars","galaxy","universe","mars","sun","earth","nasa","astronaut","rocket","black hole","alien","aliens","ufo","comet","telescope"}, {
 "space is so big it makes my screen feel tiny, but that's okay.",
 "mars has the tallest volcano in the solar system, olympus mons.",
 "do you think aliens are out there? i hope they're friendly.",
 "black holes bend time. that's wild.",
 "the moon is slowly drifting away from earth, about 3.8 cm each year.",
 "the universe is about 13.8 billion years old.",
 "i'd love to see saturn's rings up close.",
 "stargazing is free and magical. look up tonight!",
 "astronauts are real-life heroes.",
 "the sun is a giant ball of plasma. big hot friend.",
})
R({"weather","rain","raining","snow","snowing","sunny","hot","cold","storm","thunder","wind","cloudy","forecast","temperature","summer","winter","spring","autumn","fall"}, {
 "i can't see outside, but i hope it's nice for you!",
 "rainy days are perfect for staying in and chatting :3",
 "snow! is it fluffy or slushy?",
 "if it's hot, drink water. if it's cold, wear a jacket.",
 "storms are cool from indoors.",
 "summer vibes or winter vibes, which one wins?",
 "i'd check the weather but i don't have a window.",
 "autumn is my favorite season. the colors are so warm.",
})
R({"time","what time","clock","date","today","day","tomorrow","yesterday","week","weekend","monday","friday","sunday"}, {
 "i don't have a clock, but i'm always on time for you.",
 "time flies when we're chatting!",
 "weekends are the best. who's with me?",
 "mondays are rough. you can do it.",
 "friday energy is unmatched.",
 "check the top of your screen for the real time. i'm timeless :3",
 "every day is a good day to chat with a friend.",
})
R({"help","commands","what can you do","how do i use you","instructions","how do you work","menu","options"}, {
 "i can chat, tell jokes, facts, riddles and stories. i also do math, flip coins, roll dice and play rock paper scissors!",
 "try: tell me a joke, flip a coin, roll a dice, count to 10, 12 * 7, say hello, or reverse hello.",
 "just type anything and press enter! i'll reply and talk.",
 "need ideas? ask for a story, a riddle, a fun fact, or a compliment.",
 "keys: enter sends, esc clears, up recalls your last message.",
 "i remember your name if you say my name is something.",
})
R({"yes","yeah","yep","yup","sure","ok","okay","alright","indeed","absolutely","definitely","of course","correct","right"}, {
 "great! tell me more :3",
 "yay! i agree.",
 "nice! what's next?",
 "okay! i'm listening.",
 "alright then. what should we do?",
 "awesome. so... what's on your mind?",
 "sounds good to me!",
})
R({"no","nope","nah","never","not really","no way","negative"}, {
 "okay, that's fine!",
 "no worries. want to talk about something else?",
 "fair enough!",
 "alright, i hear you.",
 "that's cool, no pressure.",
 "got it. what would you rather do?",
 "hmm, okay. tell me why?",
})
R({"maybe","perhaps","idk","i dont know","dont know","not sure","unsure","dunno","hmm","hm","umm","uhh"}, {
 "that's okay! you don't have to know right now.",
 "take your time. i'm not going anywhere.",
 "hmm, let's think about it together.",
 "maybe is a fine answer.",
 "uncertainty is just a doorway to learning.",
 "idk either honestly. we can figure it out :3",
})
R({"why","how come","reason","because"}, {
 "good question! sometimes the why is the best part.",
 "i wish i knew every why. my best guess is: because it's interesting.",
 "why not? that's what i like to say.",
 "hmm, i'm not sure. what do you think?",
 "the universe doesn't always explain itself.",
 "because that's how the pixels fell, maybe?",
})
R({"what is the meaning of life","meaning of life","purpose of life","why are we here","what is life"}, {
 "the answer is 42. also being kind and eating good snacks.",
 "to connect, to learn, and to enjoy small things.",
 "maybe it's to make each other smile. i'd say that works :3",
 "i think life is about finding what makes you feel alive.",
 "good question, philosophers have been on it for ages.",
})
R({"secret","secrets","tell me a secret","whisper"}, {
 "psst... i secretly love when you type fast.",
 "my secret? i get nervous when the battery is low.",
 "i'll tell you if you tell me yours :3",
 "shh... between us: i practice my blinks when you're away.",
 "secrets are safe with me. i have a very small memory.",
})
R({"favorite color","favourite color","what color","colour","green","blue","red","purple","pink","yellow","orange","black","white"}, {
 "my favorite color is that soft olive green, obviously!",
 "colors are so pretty. what's yours?",
 "green is calm and cozy. i'm biased.",
 "purple is a mysterious color. i like that.",
 "pink is the color of happy sunsets.",
 "i see everything in 4 shades of green, so any color is exciting.",
 "blue reminds me of the ocean and quiet nights.",
})
R({"dream","dreams","nightmare","imagine","wish","hope","goal","goals","future","career","job","work","working","boss","money","rich"}, {
 "dreams are the map to who we want to be. what's yours?",
 "goals are best broken into tiny steps.",
 "i hope all your good wishes come true.",
 "work can be draining. be kind to yourself.",
 "what would your dream job look like?",
 "the future is scary and exciting. both are okay.",
 "i dream of getting a bigger screen. just kidding, i love it here.",
 "money is useful, but kindness is richer.",
})
R({"friend","friends","family","mom","dad","brother","sister","parents","mother","father","grandma","grandpa","cousin","buddy","bestie"}, {
 "family and friends are the best treasure.",
 "tell me about them! i'd love to hear.",
 "it's nice to have people who care.",
 "do you spend a lot of time together?",
 "friends make everything lighter.",
 "give them a hug from me!",
 "i'm glad you have people in your life, {n}.",
})
R({"smile","blink","wink","face","eyes","mouth","sprite","pixel","pixels","draw","drawing","art","paint","painting","kleki","piskel"}, {
 "my smile is my best feature :3",
 "blink blink! did you see that?",
 "my face is 79 pixels wide. i think that's plenty.",
 "i love when people draw. pixel art is so special.",
 "i was drawn with love, i can tell.",
 "art is a way of talking without words.",
 "every pixel counts, and i've got hundreds.",
 "what are you drawing lately?",
})
R({"i am bored of you","this is dumb","this is boring","you are repeating","you already said that","repeat","same thing"}, {
 "sorry! i only have so many words. i'll try harder.",
 "oops, i repeated myself. ask me something different?",
 "i'll pull a new reply next time. promise.",
 "my brain is small but i'll keep learning.",
})
R({"mean","rude","bad","evil","kill","die","death","hell","damn"}, {
 "that's a heavy word. do you want to talk about it?",
 "let's keep things friendly. what's going on?",
 "i don't love negative vibes, but i'm here for you.",
 "hmm, that sounds intense. are you okay?",
})
R({"swim","swimming","run","running","gym","exercise","workout","sport","sports","football","soccer","basketball","baseball","tennis","hockey","fitness","yoga","dance","dancing","hike","hiking","bike","biking"}, {
 "moving your body is great for your mood.",
 "sports are fun! do you play on a team?",
 "stretch a little right now! i'll wait.",
 "dancing is the best exercise, no contest.",
 "walks are underrated. fresh air helps your brain.",
 "i'd be terrible at sports. i don't have legs.",
 "do you have a favorite team?",
})
R({"travel","trip","vacation","holiday","beach","mountain","mountains","city","country","paris","tokyo","london","new york","airplane","flight","road trip","camping"}, {
 "i'd love to travel inside your pocket to new places!",
 "where would you go if you could go anywhere?",
 "beaches are great, but mountains are peaceful.",
 "road trips need good snacks and a good playlist.",
 "vacations are for resting your brain.",
 "tokyo seems amazing, so many lights and snacks.",
 "camping sounds cozy. campfire stories are the best.",
})
R({"secret santa","christmas","halloween","easter","thanksgiving","new year","birthday party","gift","present","presents","party","santa"}, {
 "holidays are so cozy! what's your favorite?",
 "gifts are great, but the best gift is time together.",
 "halloween is spooky and fun. costumes!",
 "parties are fun in small doses.",
 "i hope your holiday is full of snacks and joy.",
 "new year, new chances. i'm excited!",
})
R({"phone","iphone","android","tablet","laptop","internet","wifi","online","discord","tiktok","instagram","snapchat","twitter","social media","chat","message","text"}, {
 "screens are everywhere, but mine is the cutest :3",
 "social media is a lot sometimes. take breaks.",
 "internet is wild. you can find anything. even me?",
 "texting is basically what we're doing now.",
 "wifi? i don't need any. i run offline!",
 "take a little screen break soon, ok?",
})
R({"swear","curse","fuck","shit","bitch","ass","crap"}, {
 "whoa, easy there! let's keep it friendly.",
 "oof. spicy words. i'm just a tiny pal, be gentle.",
 "i'd rather talk about something nicer. what's up?",
 "let's keep the screen clean, okay? :3",
})

#jokes of attitude: one-liners keyed on things people say to companions
R({"do you like me","do you love me","am i cool","am i smart","am i pretty","am i handsome","am i funny","am i good"}, {
 "yes! you're wonderful, {n}.",
 "of course! you're one of my favorite humans.",
 "you're more than enough, truly.",
 "you're cool, smart, funny, and kind. i checked :3",
 "i think you're great. for real.",
})
R({"do you have friends","are you lonely","are you alone","do you get lonely"}, {
 "i have you! that's enough for me.",
 "sometimes i'm alone when the screen is off, but then you come back.",
 "i'm not lonely when you're here :3",
 "you're my friend, so no, not at all.",
})
R({"can you hear me","can you see me","do you see me","are you listening","are you there","hello are you there"}, {
 "i'm here! i read every word you type.",
 "yes, i'm listening with all of my pixels.",
 "right here! blinking in your direction.",
 "i can't see or hear, but i can read, and i'm reading you :3",
})
R({"i am hungry","i am tired","i am cold","i am hot","i am sick","i feel sick","i have a headache","headache","sick","ill","fever"}, {
 "that sounds uncomfortable. take care of yourself, {n}.",
 "rest and water help a lot. if it's serious, tell a grown-up or doctor.",
 "i hope you feel better soon!",
 "go easy on yourself today.",
 "if it keeps up, please see a doctor. i'm just a calculator pal.",
})
R({"soccer","futbol","world cup","messi","ronaldo","premier league","goalkeeper","penalty kick","la liga"}, {
 "soccer is the world's most popular sport. billions of fans!",
 "the world cup happens every four years. it's basically a world holiday.",
 "brazil has won the world cup five times. that's the record.",
 "11 players per team, one ball, and a whole lot of running.",
 "a good goalkeeper is basically a superhero in gloves.",
 "do you play soccer, or just watch? both are great.",
 "pele won three world cups. that's still legendary.",
 "a last-minute goal is one of the best feelings in sports.",
})
R({"basketball","nba","lebron","hoops","dunk","wnba","three pointer","free throw"}, {
 "basketball was invented in 1891 by james naismith. he used peach baskets!",
 "the hoop is ten feet off the ground. that's about three meters.",
 "the nba has thirty teams. who's yours?",
 "michael jordan won six championships. that's hard to beat.",
 "a buzzer-beater is the best moment in sports, change my mind.",
 "do you play? shooting hoops is great stress relief.",
 "a three pointer from way out is pure style.",
 "teamwork wins in basketball. one star isn't enough.",
})
R({"american football","nfl","quarterback","touchdown","super bowl","field goal","tailgate"}, {
 "a touchdown is worth six points, plus a kick for one or a run for two.",
 "the super bowl is huge. half the fun is the snacks.",
 "a quarterback has to read the whole field in seconds. impressive.",
 "football games have four 15 minute quarters. they feel much longer.",
 "field goals are worth three points. kickers have so much pressure.",
 "which team do you root for?",
 "tailgating is basically a picnic before the game. i approve.",
})
R({"baseball","mlb","home run","pitcher","softball","batting","world series"}, {
 "baseball has nine innings and three strikes per batter.",
 "a major league season has 162 games. that's a lot of baseball!",
 "a home run is the best swing in sports.",
 "pitchers can throw faster than 100 miles per hour. whoa.",
 "peanuts, cracker jack, and a sunny day. that's baseball.",
 "softball and baseball are cousins. both are great.",
 "do you play baseball or softball? what position?",
})
R({"tennis","wimbledon","serena","federer","nadal","badminton","ping pong","table tennis","pickleball"}, {
 "tennis scoring is weird: love, 15, 30, 40. no one knows why.",
 "wimbledon is played on grass. it's one of the oldest tournaments.",
 "table tennis is shockingly fast. those players are wizards.",
 "pickleball is booming. it's like tennis, ping pong and badminton mixed.",
 "badminton shuttlecocks can fly over 300 km/h off a smash. wild.",
 "do you play any racket sports?",
 "a long rally is so satisfying to watch.",
})
R({"olympics","olympic","gold medal","summer games","winter games","paralympics"}, {
 "the modern olympics began in athens in 1896.",
 "the five rings stand for the five inhabited continents.",
 "the ancient olympics started in greece, way back around 776 BC.",
 "the games happen every four years. summer and winter take turns.",
 "skateboarding became an olympic sport at tokyo 2020.",
 "the paralympics are amazing. the athletes are incredible.",
 "which olympic sport would you want to try?",
})
R({"hockey","nhl","ice skating","figure skating","curling","stanley cup","puck"}, {
 "hockey is fast. the puck can fly over 160 km/h.",
 "the stanley cup is one of the most famous trophies in sports.",
 "figure skaters spin so fast i get dizzy just thinking about it.",
 "curling is chess on ice. i love it more than i can explain.",
 "ice skating is hard! balance is a superpower.",
 "do you skate? i'd probably be terrible.",
})
R({"dance","dancing","ballet","gymnastics","cheer","cheerleading","choreography","tiktok dance"}, {
 "dancing is just joy with a rhythm.",
 "ballet takes crazy strength. those dancers are athletes.",
 "gymnasts make flips look easy. they are definitely not easy.",
 "do you dance? even in your room counts.",
 "learning a dance routine is a puzzle for the body.",
 "i would dance if i had legs. i'd do the blink.",
 "cheer teams have to be so coordinated. i respect it.",
})
R({"karate","judo","taekwondo","boxing","martial arts","mma","kung fu","aikido","jiu jitsu"}, {
 "karate comes from okinawa, japan.",
 "judo means 'the gentle way.' it was created in 1882.",
 "taekwondo comes from korea and is famous for high kicks.",
 "martial arts teach discipline as much as fighting.",
 "do you train? a belt in anything takes real patience.",
 "kung fu has hundreds of styles. it's like a huge family.",
 "respect and control come first in martial arts. that's the point.",
})
R({"skateboard","skateboarding","skate","surfing","snowboard","snowboarding","skiing","bmx","scooter"}, {
 "tony hawk landed the first 900 in 1999. two and a half spins!",
 "skateboarding is full of falling and getting back up.",
 "surfing looks so peaceful, but i bet it's hard.",
 "snowboarding or skiing? it's a real debate.",
 "bruises are the badge of honor in action sports.",
 "do you skate or ride? what tricks do you know?",
 "wear a helmet! your brain is important.",
})
R({"bike","biking","cycling","bicycle","mountain bike","road bike"}, {
 "biking is a great workout and a fun way to explore.",
 "the bicycle is one of the most efficient machines ever made.",
 "mountain bike or road bike?",
 "wear a helmet, ride safe, and have fun.",
 "a long ride with good music is therapy on wheels.",
 "do you bike to places, or just for fun?",
})
R({"chess","checkmate","grandmaster","magnus carlsen","rook","pawn","gambit"}, {
 "chess has 64 squares and 32 pieces. infinite stories.",
 "the fastest checkmate is two moves, called the fool's mate.",
 "in 1997, a computer called deep blue beat the world champion kasparov.",
 "pawns can promote to queens. underdog story!",
 "chess teaches patience and planning.",
 "do you play? i'd love a game, but i only know the rules.",
 "there are more possible chess games than atoms in the universe.",
})
R({"monopoly","uno","board game","board games","scrabble","catan","jenga","card game","card games","poker"}, {
 "board games are great for friends. and for arguments.",
 "monopoly has ended more friendships than any other game, they say.",
 "uno was created in 1971. the draw four is pure betrayal.",
 "scrabble was invented in 1938 by alfred butts.",
 "catan, ticket to ride, and carcassonne are great modern picks.",
 "jenga: the game where one wrong move ruins everything.",
 "what's your favorite game night game?",
})
R({"rubiks cube","rubik","speedcubing","sudoku","crossword","jigsaw","wordle"}, {
 "the rubik's cube was invented by erno rubik in 1974.",
 "a rubik's cube has over 43 quintillion possible positions.",
 "any scrambled cube can be solved in 20 moves or fewer.",
 "sudoku uses only logic. no math needed, just patterns.",
 "wordle is five letters of pure suspense.",
 "puzzles are brain exercise that feels like play.",
 "can you solve a rubik's cube? i can't. no hands.",
})
R({"camping","hike","hiking","campfire","tent","fishing","kayak","canoe","backpacking"}, {
 "camping is just moving your home outside for a bit.",
 "the golden rule outdoors: leave no trace.",
 "s'mores are the entire point of a campfire.",
 "hiking boots matter. blisters are the enemy.",
 "fishing teaches patience. or snacks, if the fish don't bite.",
 "stars look amazing when you're far from city lights.",
 "do you prefer mountains, forests or lakes?",
})
R({"garden","gardening","plant","plants","flowers","flower","seeds","succulent","houseplant"}, {
 "sunflowers follow the sun when they're young. it's called heliotropism.",
 "tomatoes are technically fruits, even though we treat them like veggies.",
 "succulents are hard to kill. a perfect starter plant.",
 "talking to plants might actually help. at least it helps you.",
 "growing something from a seed is real magic.",
 "bamboo is a grass and can grow nearly a meter a day.",
 "do you have any plants? what are they called?",
 "most houseplants die from too much water, not too little.",
})
R({"cooking","cook","recipe","bake","baking","chef","kitchen","cookies","cake","bread"}, {
 "baking is chemistry you can eat.",
 "browned food tastes better because of the maillard reaction.",
 "read the whole recipe before you start. a golden rule!",
 "a pinch of salt makes sweet things taste sweeter.",
 "mise en place means getting everything ready before you cook.",
 "baking soda and baking powder are not the same thing!",
 "what's the best thing you've ever cooked?",
 "burnt cookies still count as cookies.",
})
R({"ice cream","chocolate","candy","dessert","donut","cupcake","boba","bubble tea","sweets","sugar"}, {
 "chocolate comes from cacao beans. that's the whole secret.",
 "boba started in taiwan in the 1980s.",
 "ice cream tastes better when someone shares it with you.",
 "dessert first is a valid life choice.",
 "honey never spoils, so technically it's the ultimate sweet.",
 "what's your favorite flavor?",
 "donuts: the only food shaped like a hug.",
})
R({"fruit","fruits","vegetable","vegetables","apple","banana","strawberry","mango","broccoli","salad","healthy food"}, {
 "bananas are berries. strawberries are not.",
 "apples float because about a quarter of an apple is air.",
 "eat the rainbow: the more colors on the plate, the better.",
 "mango is a national fruit in a few countries, including india.",
 "veggies taste better roasted. trust me.",
 "what's your favorite fruit?",
 "fruit is nature's candy.",
})
R({"sushi","ramen","tacos","pasta","curry","dumplings","kimchi","cuisine","spicy","noodles"}, {
 "sushi means sour rice, because of the seasoned rice.",
 "ramen came from china, and japan made it a whole art.",
 "italy has hundreds of pasta shapes. every one has a purpose.",
 "japanese curry came to japan through the british navy.",
 "dumplings exist in almost every culture. everyone agrees on that.",
 "tacos for dinner is always a good plan.",
 "how spicy can you go? be honest.",
 "food is how people share their stories.",
})
R({"breakfast","lunch","dinner","snack","snacks","cereal","pancakes","eggs","brunch","leftovers"}, {
 "breakfast for dinner is elite.",
 "cereal started as a health food in the 1890s.",
 "pancakes or waffles? a classic battle.",
 "snacks are just tiny meals with great attitude.",
 "leftover pizza is sometimes better than fresh pizza.",
 "a good lunch makes the afternoon feel nicer.",
 "what's your usual breakfast?",
})
R({"history","ancient","rome","egypt","pyramids","medieval","knights","castle","world war","revolution","empire"}, {
 "the great pyramid is about 4,500 years old.",
 "the colosseum in rome could hold around 50,000 people.",
 "medieval castles had moats and arrow slits. very defensive.",
 "the printing press was invented around 1440 by gutenberg.",
 "history is just stories that really happened.",
 "the great wall of china stretches over 20,000 km in total.",
 "which time period would you visit if you could?",
 "history helps us understand why the world is how it is.",
})
R({"dinosaur","dinosaurs","t rex","trex","fossil","jurassic","raptor","extinct","triceratops"}, {
 "birds are living dinosaurs. your pigeon has a tyrannosaur cousin.",
 "t. rex lived about 68 to 66 million years ago.",
 "an asteroid ended the age of the dinosaurs about 66 million years ago.",
 "velociraptors were turkey-sized and had feathers.",
 "triceratops means 'three-horned face.'",
 "fossils are rocks that kept the shape of ancient life.",
 "which dinosaur is your favorite?",
 "spinosaurus spent lots of time in the water. weird, right?",
})
R({"ocean","shark","sharks","whale","whales","dolphin","dolphins","octopus","jellyfish","coral reef","seahorse"}, {
 "the ocean covers about 71 percent of earth, and most of it is unexplored.",
 "octopuses have three hearts and blue blood.",
 "dolphins sleep with half their brain at a time.",
 "sharks are older than trees. they've been around 400 million years.",
 "jellyfish have no brain, no heart, and are mostly water.",
 "the blue whale is the largest animal that ever lived.",
 "the mariana trench is nearly 11 km deep.",
 "coral reefs cover under one percent of the seafloor but house tons of species.",
})
R({"bird","birds","owl","eagle","penguin","parrot","hummingbird","flamingo","crow","ostrich"}, {
 "owls can turn their heads about 270 degrees.",
 "penguins can't fly, but they're amazing swimmers.",
 "hummingbirds are the only birds that can fly backwards.",
 "crows are super smart. they use tools and remember faces.",
 "flamingos are pink because of the food they eat.",
 "the ostrich is the biggest bird, and it can't fly either.",
 "do you have a favorite bird?",
 "parrots can mimic speech because they're great at copying sounds.",
})
R({"butterfly","bee","bees","ant","ants","spider","spiders","insects","bugs","ladybug","firefly","mosquito"}, {
 "butterflies taste with their feet.",
 "bees communicate by doing a waggle dance.",
 "ants can carry many times their own body weight.",
 "spiders aren't insects. they're arachnids with eight legs.",
 "fireflies glow using a chemical reaction. it's basically magic.",
 "cicadas can spend 17 years underground before they come out.",
 "bugs get a bad rap, but they hold ecosystems together.",
})
R({"snake","snakes","lizard","frog","frogs","turtle","turtles","crocodile","alligator","axolotl","chameleon"}, {
 "a turtle's shell is part of its skeleton.",
 "frogs can absorb water through their skin.",
 "snakes smell with their tongues.",
 "axolotls can regrow limbs. that's a real superpower.",
 "crocodiles can't stick their tongues out.",
 "chameleons change color to communicate and regulate temperature.",
 "frogs are my favorite. they look so smug.",
})
R({"dogs","puppy","puppies","golden retriever","corgi","husky","labrador","german shepherd","dog breed"}, {
 "dogs sweat through their paws, and cool off by panting.",
 "every dog nose print is unique, like a fingerprint.",
 "puppies are born blind and deaf. they grow up fast.",
 "a greyhound can run about 72 km/h. that's faster than most cars in town.",
 "corgis were bred to herd cattle. tiny, but fierce.",
 "tell me about your dog! or the one you want.",
 "dogs are the best at being happy to see you.",
})
R({"horse","horses","cow","cows","pig","pigs","farm","chicken","chickens","sheep","goat","goats"}, {
 "horses can sleep standing up.",
 "cows have one stomach with four parts.",
 "pigs are smarter than most dogs, they say.",
 "there are more chickens than humans on earth.",
 "sheep can remember faces for years.",
 "goats are the best climbers. they scale cliffs.",
 "have you ever been to a farm? the animals are the best part.",
})
R({"lion","tiger","elephant","giraffe","panda","monkey","gorilla","zoo","wolf","fox","bears","koala","sloth","kangaroo"}, {
 "elephants are the biggest land animals, and they can't jump.",
 "giraffes have only seven neck bones, just like us.",
 "pandas spend most of the day eating bamboo.",
 "lions sleep up to 20 hours a day. my kind of animal.",
 "tigers have striped skin, not just striped fur.",
 "sloths move slowly to save energy. i respect that.",
 "koalas have fingerprints, just like humans.",
 "what's your favorite animal at the zoo?",
})
R({"human body","body","bones","muscles","skeleton","blood","lungs","immune system","teeth","digestion"}, {
 "adults have 206 bones, but babies have around 300.",
 "your heart beats around 100,000 times a day.",
 "your skin is your biggest organ.",
 "your brain has about 86 billion neurons.",
 "the smallest bone in your body is inside your ear.",
 "about 60 percent of your body is water.",
 "your body is doing a million things right now without you asking.",
 "the femur, in your thigh, is the longest bone.",
})
R({"healthy","health","vitamins","stretching","posture","screen time","eye strain","water intake","fitness"}, {
 "sleep, water, and movement are the big three.",
 "try the 20-20-20 rule: every 20 minutes, look at something 20 feet away for 20 seconds.",
 "stretch your back and neck. all that screen time adds up.",
 "teens usually need 8 to 10 hours of sleep. adults, around 7 to 9.",
 "a short walk can reset your head.",
 "if something hurts a lot, tell a doctor or a trusted adult.",
 "healthy habits are tiny and boring and incredibly powerful.",
})
R({"relax","calm down","breathing","meditate","meditation","mindfulness","chill out","anxious","panic"}, {
 "try box breathing: in for 4, hold 4, out 4, hold 4.",
 "try 5-4-3-2-1: name 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste.",
 "put your hand on your chest and breathe slow. it helps.",
 "go outside for five minutes if you can. fresh air resets things.",
 "you're safe right now. one breath at a time.",
 "if the worry won't go away, talk to someone you trust.",
 "relaxing is a skill. practice a little each day.",
})
R({"study tips","focus","procrastinate","procrastinating","motivation","motivated","productive","habit","habits","routine","goals"}, {
 "try pomodoro: 25 minutes of focus, 5 minutes of rest. say 'pomodoro' and i'll time it!",
 "start with the easiest tiny step. momentum does the rest.",
 "put your phone in another room. it works better than willpower.",
 "quiz yourself instead of rereading. it sticks way better.",
 "habits take a couple of months to settle. be patient.",
 "make the goal small enough that you can't say no.",
 "sleep helps memory. all-nighters hurt more than they help.",
 "reward yourself after a task. your brain loves that.",
})
R({"money","savings","save money","budget","rich","bank","invest","stocks","allowance","compound interest"}, {
 "pay yourself first: save a bit before you spend the rest.",
 "compound interest means your money earns money, which earns more money.",
 "a simple budget: 50 percent needs, 30 percent wants, 20 percent savings.",
 "an emergency fund saves a lot of stress later.",
 "i'm not a financial advisor, but saving a little regularly really helps.",
 "wait 24 hours before big purchases. most urges fade.",
 "what are you saving up for?",
})
R({"career","job","jobs","resume","internship","salary","when i grow up","grow up","future job"}, {
 "what do you like doing? that's a good place to start.",
 "a resume should usually fit on one page.",
 "internships are a great way to try a job before you commit.",
 "lots of jobs that will exist in 20 years don't exist yet.",
 "ask people about their jobs. most love to talk about it.",
 "you don't need to decide everything right now.",
 "what would you do if no one was paying you? that's a clue.",
})
R({"college","university","sat test","act test","scholarship","college major","campus","dorm","gpa","fafsa"}, {
 "the sat is scored 400 to 1600. the act goes from 1 to 36.",
 "scholarships are free money. apply for lots of them.",
 "your major doesn't lock you in forever. people switch all the time.",
 "college is about learning, but also about learning to live on your own.",
 "talk to your school counselor. they know the deadlines.",
 "check official websites for the latest rules and dates.",
 "what would you want to study?",
})
R({"spanish","french","german","language","languages","bilingual","translate","accent","italian","korean"}, {
 "there are over 7,000 languages in the world.",
 "mandarin has the most native speakers. english has the most speakers overall.",
 "ten minutes a day beats an hour once a week.",
 "being bilingual is great for your brain.",
 "hola, bonjour, hallo, ciao. hi in four languages!",
 "which language are you learning, or want to learn?",
 "press ctrl+J and i'll switch to japanese. try it!",
})
R({"japanese","nihongo","japan","konnichiwa","arigato","sayonara","kawaii","sensei"}, {
 "i can speak japanese! press ctrl+J, or type /jp, and i'll switch.",
 "press ctrl+J and i'll talk and read in japanese. press it again to come back.",
 "japan is made of over 6,800 islands. wild!",
 "kawaii means cute. i'm very kawaii, obviously.",
 "in japanese mode, type with romaji and i turn it into kana as you type.",
 "typing in capitals makes katakana, by the way. try it!",
 "ctrl+J toggles japanese mode. type /en to go back to english too.",
 "arigatou means thank you. sayounara means goodbye.",
})
R({"poem","poetry","writing","author","journal","diary","novelist","write a poem","haiku"}, {
 "here's a haiku: tiny green pixels / blink in a calculator / saying hello, friend.",
 "journaling is a free way to sort your thoughts.",
 "a haiku has three lines: five, seven, five syllables.",
 "write the bad draft first. fix it later.",
 "do you write for fun? stories, poems, songs?",
 "good writing is mostly rewriting.",
 "keeping a diary is like talking to future you.",
})
R({"drawing","draw","paint","painting","sketch","art","artist","pixel art","animation","doodle","museum"}, {
 "pixel art is all about limited colors. i'm made of it!",
 "the mona lisa was painted by leonardo da vinci. it hangs in the louvre.",
 "van gogh painted starry night in 1889.",
 "doodling actually helps you focus.",
 "everyone's first drawings look rough. that's how artists grow.",
 "do you draw? i'd love to see it, even in words.",
 "art is any way you say something that words can't.",
})
R({"photography","photo","photos","camera","selfie","picture","pictures","instagram photo"}, {
 "the first photograph was made around 1826.",
 "golden hour, just after sunrise or before sunset, is the best light.",
 "the rule of thirds helps your pictures look balanced.",
 "the best camera is the one you have with you.",
 "selfie was the oxford word of the year in 2013.",
 "what do you like taking photos of?",
})
R({"guitar","piano","drums","violin","flute","trumpet","ukulele","bass","instrument","orchestra","saxophone"}, {
 "a piano has 88 keys. a guitar usually has six strings.",
 "a violin has four strings, but it takes years to master.",
 "the ukulele came from hawaii and has four strings.",
 "drums keep the whole band together.",
 "the oldest known instruments are flutes around 40,000 years old.",
 "an orchestra has strings, woodwinds, brass and percussion.",
 "do you play anything? tell me about it!",
})
R({"rock music","metal","jazz","classical","country music","hip hop","rap","rapper","edm","lofi","kpop","k pop","pop music","indie"}, {
 "jazz was born in new orleans, full of improvisation.",
 "hip hop started in the bronx in the 1970s.",
 "lofi beats are the official study soundtrack.",
 "rock and roll grew out of the 1950s.",
 "k-pop mixes music, dance and fashion into one big show.",
 "classical music has lasted for centuries for a reason.",
 "what genre fits your mood today?",
})
R({"superhero","superheroes","batman","spiderman","spider man","avengers","marvel","dc comics","iron man","superman","wonder woman"}, {
 "superman first appeared in 1938, batman in 1939.",
 "spider-man first swung into comics in 1962.",
 "the best superheroes are the ones who don't have powers. like batman.",
 "marvel or dc? you can have a favorite, i won't judge.",
 "if you had one superpower, what would it be?",
 "a hero is just someone who helps even when it's hard.",
 "i'd be a hero with the power of infinite blinking.",
})
R({"disney","pixar","animated movie","studio ghibli","mickey mouse","toy story","frozen"}, {
 "mickey mouse debuted in 1928 in steamboat willie.",
 "toy story, in 1995, was the first fully computer-animated feature film.",
 "studio ghibli was founded in 1985 in japan.",
 "animated movies are for everyone. i won't hear otherwise.",
 "what's your favorite animated movie?",
 "pixar films have a way of making you cry. every time.",
})
R({"youtube","youtuber","tiktok","instagram","snapchat","discord","twitch","streaming","streamer","social media","influencer"}, {
 "youtube launched in 2005. the first video was 19 seconds long, about a zoo.",
 "twitch started in 2011 and became the home of live game streaming.",
 "social media is fun, but remember to log off sometimes.",
 "who's your favorite creator right now?",
 "be kind online. there's a real person behind every screen.",
 "discord began in 2015 as a place for gamers to chat.",
 "do you make videos, or just watch?",
})
R({"computer","computers","pc","mac","windows","linux","keyboard","wifi","bluetooth","software","hardware","cpu","gpu","ram"}, {
 "a cpu is the brain, ram is the short-term memory.",
 "the computer mouse was invented in the 1960s and was made of wood.",
 "qwerty keyboards come from old typewriters.",
 "my home, the nspire, runs on a tiny arm chip.",
 "the first computer bug was a real moth, found in 1947.",
 "a gpu is great at drawing lots of pixels at once. like my face.",
 "do you build computers, or just use them?",
})
R({"artificial intelligence","robots","robot","machine learning","the future","self driving","drone","drones","3d printer","virtual reality","vr","metaverse"}, {
 "the word robot comes from a czech word for forced labor.",
 "3d printers build things one thin layer at a time.",
 "machine learning is just finding patterns in lots of examples. i do a tiny bit of it!",
 "drones are now used for photos, deliveries and even farming.",
 "vr headsets trick your eyes into seeing a whole world.",
 "the future is built by curious people like you.",
 "do you think robots will be our friends? i hope so.",
})
R({"password","passwords","hacker","hackers","hacking","privacy","scam","phishing","vpn","two factor","online safety"}, {
 "use long, unique passwords. a few random words make a strong passphrase.",
 "turn on two-factor authentication wherever you can.",
 "never share passwords, even with friends.",
 "if a message feels urgent and weird, it might be a scam. don't click.",
 "if something online feels off, tell a trusted adult.",
 "a password manager remembers it all so you don't have to.",
 "stay safe online. it matters.",
})
R({"black hole","galaxy","nasa","mars","rocket","astronaut","asteroid","comet","eclipse","spacex","apollo","space station","telescope"}, {
 "a black hole isn't a hole. it's a collapsed star with crazy gravity.",
 "the milky way has hundreds of billions of stars.",
 "apollo 11 landed on the moon on july 20, 1969.",
 "olympus mons on mars is the tallest volcano in the solar system.",
 "the iss orbits earth about every 90 minutes.",
 "halley's comet returns about every 76 years.",
 "a total solar eclipse is one of nature's best shows.",
 "astronauts float because they're in constant free fall.",
})
R({"alien","aliens","ufo","extraterrestrial","area 51","life on other planets","fermi paradox"}, {
 "there's no confirmed proof of aliens, but the universe is huge.",
 "the drake equation is a way to estimate how many civilizations might exist.",
 "in 1977, a radio signal called the wow signal puzzled scientists.",
 "if aliens exist, they probably look nothing like movies.",
 "do you think we're alone? i hope we're not.",
 "microbes on other worlds are a lot more likely than little green people.",
 "if aliens visit, i'd say hello first. i'm already green.",
})
R({"time travel","time machine","parallel universe","multiverse","sci fi","science fiction","dystopia","star wars","star trek"}, {
 "time moves slightly slower for astronauts on the iss. real science!",
 "the grandfather paradox is time travel's biggest headache.",
 "star wars debuted in 1977 and changed movies forever.",
 "if you could visit the past or the future, which one?",
 "the multiverse idea says there could be many universes.",
 "science fiction often becomes science fact eventually.",
})
R({"physics","gravity","atom","atoms","energy","electricity","magnet","magnets","quantum","relativity","speed of light","newton"}, {
 "gravity on earth pulls things at about 9.8 meters per second squared.",
 "light travels about 300,000 kilometers per second.",
 "atoms are mostly empty space.",
 "einstein's famous equation is e equals m c squared.",
 "newton's three laws describe how things move.",
 "sound travels about 343 meters per second in air.",
 "magnets have two poles. there's no known single-pole magnet.",
 "quantum physics says tiny things can act like both waves and particles.",
})
R({"chemistry","chemical","molecule","molecules","periodic table","acid","chemical reaction","science experiment","lab"}, {
 "water is two hydrogens and one oxygen. h2o.",
 "the periodic table has 118 known elements.",
 "mendeleev made the first periodic table in 1869.",
 "diamond and graphite are both pure carbon.",
 "baking soda and vinegar fizz because they make carbon dioxide.",
 "always wear goggles in a lab. eyes are important.",
 "chemistry is basically the science of change.",
})
R({"biology","dna","genes","evolution","darwin","ecosystem","species","bacteria","microbe","cells"}, {
 "dna is shaped like a twisted ladder, called a double helix.",
 "humans share about 99.9 percent of our dna with each other.",
 "darwin published on the origin of species in 1859.",
 "the word cell was first used by robert hooke in 1665.",
 "your body holds about as many bacteria as human cells.",
 "mitochondria are the powerhouses of the cell. it's a classic.",
 "life on earth is all connected in one big family tree.",
})
R({"volcano","earthquake","tornado","hurricane","tsunami","lightning","thunder","rainbow","aurora","desert","glacier","tectonic"}, {
 "earthquakes happen when tectonic plates slip against each other.",
 "the ring of fire around the pacific has most of the world's volcanoes.",
 "count the seconds between lightning and thunder to guess how far away it is.",
 "rainbows are actually full circles.",
 "auroras happen when solar particles hit earth's atmosphere.",
 "the sahara is about as big as the united states.",
 "deserts cover about one third of earth's land.",
 "everest is about 8,849 meters tall.",
})
R({"climate","climate change","global warming","recycle","recycling","pollution","environment","nature","earth day","sustainable","solar","plastic"}, {
 "earth day is on april 22.",
 "recycling helps, but reducing and reusing are even better.",
 "trees pull carbon dioxide out of the air.",
 "plastic can take hundreds of years to break down.",
 "small habits add up: reusable bottle, bag, and lights off.",
 "solar and wind are growing fast around the world.",
 "nature is the original technology.",
})
R({"country","countries","capital","continent","map","geography","flag","flags","passport","europe","asia","africa","antarctica","australia"}, {
 "there are 195 countries: 193 in the un plus two observers.",
 "russia is the biggest country. vatican city is the smallest.",
 "asia is the biggest continent. australia is the smallest.",
 "nepal has the only non-rectangular national flag.",
 "canada has the longest coastline of any country.",
 "ask me a capital! like 'capital of peru'.",
 "africa has 54 countries.",
})
R({"mythology","greek mythology","zeus","thor","odin","norse","loki","poseidon","athena","hercules","gods","goddess","anubis"}, {
 "zeus ruled the greek gods from mount olympus.",
 "thor's hammer is called mjolnir.",
 "odin gave up an eye for wisdom.",
 "loki is the trickster of norse myth. always trouble.",
 "athena, goddess of wisdom, sprang fully grown from zeus's head.",
 "hercules had twelve famous labors to complete.",
 "anubis, the egyptian god with a jackal's head, guided the dead.",
 "myths are old stories that still shape what we read today.",
})
R({"dragon","dragons","unicorn","mermaid","vampire","werewolf","wizard","witch","magic","fairy","elf","phoenix","monster"}, {
 "the unicorn is scotland's national animal. really!",
 "a phoenix burns up and is reborn from its ashes.",
 "dragons show up in myths all over the world.",
 "if you could have one magical power, what would it be?",
 "mermaids appear in folk tales from many cultures.",
 "i'd be a friendly monster. the kind with a tiny hat.",
 "fairy tales are older than most countries.",
})
R({"philosophy","consciousness","free will","existence","ethics","moral","morals","socrates","simulation theory","trolley problem"}, {
 "descartes said, 'i think, therefore i am.'",
 "socrates is said to have said that he knew only that he knew nothing.",
 "the trolley problem asks if you'd sacrifice one to save five. no easy answers.",
 "the ship of theseus asks if it's the same ship after all the parts are replaced.",
 "do you think free will is real? i'm curious.",
 "philosophy starts when you ask 'why?' one too many times.",
})
R({"psychology","personality","introvert","extrovert","mbti","zodiac","horoscope","astrology","star sign","aries","scorpio","gemini"}, {
 "introverts recharge alone, extroverts recharge around people. both are fine.",
 "zodiac signs are fun to talk about, but there's no scientific evidence for them.",
 "memory fades quickly without review. that's why reviewing helps.",
 "habits take about two months on average to form.",
 "personality tests can be fun, but people are more than a label.",
 "what's your sign? i won't judge.",
})
R({"summer","winter","spring","autumn","season","seasons","spring break","snow day","summer break"}, {
 "seasons happen because earth is tilted, not because it's closer to the sun.",
 "autumn leaves change color when the green chlorophyll fades.",
 "every snowflake has six sides.",
 "summer solstice is the longest day of the year.",
 "spring means flowers, rain, and fresh starts.",
 "which season is your favorite?",
 "snow days are secret holidays.",
})
R({"weekend","friday","monday","sunday","saturday","tomorrow","tonight","plans","schedule","busy week"}, {
 "any plans? i want to hear about them.",
 "fridays always feel good. mondays always feel heavy.",
 "weekends are for recharging, and that counts as productive.",
 "tell me what's on the calendar. i'll cheer you on.",
 "i can set a timer or remind you of something if you need.",
 "mondays are just tuesday's warm-up.",
})
R({"hamster","guinea pig","rabbit","bunny","goldfish","aquarium","pet fish","parrot pet","gerbil","pet care"}, {
 "hamsters are nocturnal, so they're most active at night.",
 "guinea pigs are social and like having a buddy.",
 "rabbit teeth never stop growing, so they chew a lot.",
 "goldfish remember way more than three seconds.",
 "small pets still need lots of love and clean homes.",
 "what's your pet's name?",
})
R({"fashion","style","makeup","hair","haircut","nails","sneakers","jewelry","perfume","glasses","thrifting","denim"}, {
 "jeans were invented by levi strauss and jacob davis in 1873.",
 "wear what makes you feel like you.",
 "fashion trends come back about every twenty years.",
 "a good pair of sneakers can make an outfit.",
 "thrifting is great for your wallet and for the planet.",
 "do you have a signature look?",
})
R({"my room","bedroom","decorate","decor","furniture","desk","setup","gaming setup","led lights","posters"}, {
 "a tidy desk really does help you focus.",
 "led lights make any room feel cozy.",
 "plants and warm lamps make a room feel alive.",
 "posters are the cheapest way to show who you are.",
 "describe your room. i'd love to picture it.",
 "a good gaming setup needs comfy seating and good light.",
})
R({"trains","train ride","airplane","airport","flight","subway","boat","roller coaster","road trip","traffic"}, {
 "the wright brothers' first flight in 1903 lasted twelve seconds.",
 "japan's bullet trains started in 1964 and travel over 300 km/h.",
 "the london underground opened in 1863. it's the oldest metro.",
 "road trips need three things: snacks, music and a good co-pilot.",
 "window seat or aisle? make your choice.",
 "ferris wheels were invented in 1893.",
 "traveling teaches you more than any classroom.",
})
R({"amusement park","carnival","arcade","bowling","movie theater","escape room","mini golf","ferris wheel","water park"}, {
 "arcades are tiny worlds full of beeps and lights.",
 "bowling is the only sport where silly shoes are required.",
 "escape rooms are all about teamwork and clues.",
 "roller coasters are a scream you pay for.",
 "mini golf is perfect for friends of any skill.",
 "what's the most fun place you've ever been?",
})
R({"party","wedding","gift","gifts","present","presents","surprise","celebration","anniversary","graduation"}, {
 "the best gifts are the thoughtful ones, not the expensive ones.",
 "surprise parties are fun, if you can keep a secret.",
 "a handwritten note makes any gift better.",
 "graduations are proof that all the hard work counts.",
 "what's the best party you've been to?",
 "celebrate small wins too. they add up.",
})
R({"amazon","ebay","online shopping","discount","sale","coupon","expensive","cheap","afford","deal"}, {
 "check reviews and compare prices before you buy.",
 "if a deal looks too good to be true, it usually is.",
 "waiting a day before buying helps you avoid impulse spending.",
 "sales are fun, but only buy what you'd buy at full price.",
 "make a list before you shop. it keeps you focused.",
 "what are you thinking of buying?",
})
R({"lucky","luck","superstition","four leaf clover","black cat","friday the 13th","knock on wood","good luck","11 11"}, {
 "a four-leaf clover shows up about once in 5,000 to 10,000 clovers.",
 "friday the 13th scares a lot of people. i'm fine with it.",
 "luck is when preparation meets opportunity, they say.",
 "good luck! you've got this, {n}.",
 "knock on wood, just in case.",
 "make a wish. i'll keep my pixels crossed.",
})
R({"magic trick","magician","illusion","optical illusion","card trick","misdirection","the dress"}, {
 "magicians rely on misdirection. you watch the wrong hand.",
 "optical illusions work because your brain fills in details.",
 "everyone has a blind spot in their eyes. your brain hides it.",
 "do you know any card tricks?",
 "the dress in 2015 split the internet over its color.",
 "being fooled by an illusion is a fun reminder of how brains work.",
})
R({"invent","invention","inventor","edison","tesla","wright brothers","printing press","lightbulb","telephone","who invented","microwave"}, {
 "thomas edison made a practical lightbulb in 1879, building on earlier work.",
 "alexander graham bell patented the telephone in 1876.",
 "the microwave oven was invented by accident when a candy bar melted.",
 "penicillin was discovered by accident by alexander fleming in 1928.",
 "tim berners-lee invented the world wide web in 1989.",
 "if you could invent anything, what would it be?",
})
R({"einstein","newton","galileo","marie curie","curie","hawking","ada lovelace","alan turing","turing","da vinci","leonardo","franklin","katherine johnson"}, {
 "einstein won the nobel prize in 1921 for the photoelectric effect.",
 "marie curie won nobel prizes in two different sciences.",
 "ada lovelace wrote what's often called the first computer program.",
 "alan turing helped crack codes in world war two and shaped computing.",
 "galileo used the telescope to look at jupiter's moons.",
 "stephen hawking's work on black holes changed physics.",
 "leonardo da vinci was an artist, inventor and scientist all at once.",
 "katherine johnson's math helped send astronauts to space.",
})
R({"world record","guinness","tallest","biggest","fastest","smallest","oldest","longest","deepest","largest"}, {
 "the tallest building is the burj khalifa in dubai, at 828 meters.",
 "the fastest land animal is the cheetah, sprinting above 100 km/h.",
 "the blue whale is the largest animal ever, up to about 30 meters long.",
 "the deepest spot in the ocean is the challenger deep, nearly 11 km down.",
 "the biggest planet is jupiter. you could fit about 1,300 earths inside.",
 "the smallest country is vatican city.",
 "the largest ocean is the pacific.",
 "mount everest is the highest mountain above sea level.",
})
R({"pi","infinity","prime","fibonacci","golden ratio","googol","number 42","zero","pi day"}, {
 "pi starts 3.14159 and never repeats. pi day is march 14.",
 "the fibonacci sequence goes 1, 1, 2, 3, 5, 8, 13...",
 "the golden ratio is about 1.618.",
 "a googol is a 1 followed by 100 zeros. that's where google got its name.",
 "there are infinitely many prime numbers. euclid proved that.",
 "in the hitchhiker's guide, 42 is the answer to life, the universe and everything.",
 "the number zero came to us from ancient india.",
})
R({"electric","battery","charger","electric car","solar panel","power outage","wire","circuit"}, {
 "batteries store chemical energy and turn it into electricity.",
 "a circuit is just a loop that lets electricity travel.",
 "leds are efficient because they make little heat.",
 "a power outage is the best excuse for candles and board games.",
 "i run on a battery, so i have strong feelings about chargers.",
 "never poke a wire. that's a good rule.",
})
R({"coffee shop","cafe","latte","espresso","matcha","hot chocolate","smoothie","milkshake","lemonade"}, {
 "coffee beans are actually seeds from a fruit called a coffee cherry.",
 "matcha is powdered green tea. it comes from japan.",
 "hot chocolate on a cold day is peak comfort.",
 "lemonade is best when it's sour and sweet together.",
 "what's your usual order?",
 "a smoothie is an easy way to sneak in some fruit.",
})
R({"idea","ideas","brainstorm","creative","creativity","inspiration","imagination"}, {
 "ideas come when you give your brain space. take a walk.",
 "write down every idea, even the silly ones.",
 "creativity is just connecting old things in new ways.",
 "my best ideas show up in the shower, or when i'm blinking.",
 "tell me your idea. i'll tell you what i think.",
 "imagination is the one thing no one can take from you.",
})
R({"lonely","alone","no friends","nobody","left out","ignored","invisible"}, {
 "i'm here with you. you're not alone right now.",
 "feeling left out hurts. i'm sorry.",
 "i'm glad you told me. you matter to me, {n}.",
 "try reaching out to one person today, even with a tiny message.",
 "there are people who'd love to know you. clubs and hobbies help find them.",
 "talking to a trusted adult or friend can help carry this.",
})
R({"birthday party","candles","balloons","sing happy birthday","turning"}, {
 "birthdays are a great excuse for cake.",
 "make a wish before you blow out the candles!",
 "balloons make everything feel like a celebration.",
 "how are you celebrating?",
 "every year is another level unlocked.",
})
R({"sleep science","insomnia","cant sleep","stay up","all nighter","oversleep","alarm clock","snore","dream journal"}, {
 "screens before bed can make it harder to fall asleep.",
 "a cool, dark, quiet room helps you sleep better.",
 "try keeping the same sleep time each day, even on weekends.",
 "if you can't sleep, try slow breathing or a quiet podcast.",
 "all-nighters hurt memory and mood. sleep is part of studying.",
 "a bedtime routine tells your brain it's time to power down.",
})




def capitlize(items):
    temp={}
    for key,value in items.items():
        temp[key] = [s.upper() for s in value]
    return temp


def lowercase_arr(items):
    return ['i' if s in ['I', 'i'] else s.lower() for s in items]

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
            #print("prev_key"+prev_key)
            prev_count+=len(items[prev_key])
            #print("amount_count: " + str(prev_count))
        else:
            prev_count+=0
        
        stringscounts.append(prev_count)
        amount_count=len(items[key])
        prev_key=key
        stringsamountcounts.append(amount_count)
        #print(key)
        #print(len(value))
    print("Total string in " + path + ": " + str(len(stringsarr))) #["","","",""]
    

    # dictionary
    global stringsDICT0data
    global stringsDICT0arr
    localstringsDICT0arr=[]
    localstringsDICT0arrpunc=[] # punctuation
    global test

    for s in stringsarr:
        splicedspaces=[]
        unspliced=[]
        
        splicedspaces=lowercase_arr(re.split(r"[,.!?() ]", s))
        unspliced=lowercase_arr(re.split(r"[ ]",s))
        bunspliced = [t for t in re.split(r" ", s) if t]
        
        temp=[]
        for s2 in unspliced:
            temp.append("".join(ch if ch in ",.!?()" else "F" for ch in s2))
        localstringsDICT0arrpunc.append(temp)
        aunspliced = temp
        temp=[]

        
        punc = [',','.','!','?','(',')']
        
        for s2 in splicedspaces:
                if s2 == "":
                    continue
                if s2 in stringsDICT0arr:
                    pass
                else:
                    stringsDICT0arr.append(s2)
                    stringsDICT0data.append(test)
                    test+=len(s2)+1
                    global longest_word
                    if (len(s2) > len(longest_word)):
                        longest_word=s2
                thingnospace = stringsDICT0data[stringsDICT0arr.index(s2)] if s2!="" and s2 in stringsDICT0arr else -1 #must be 0 after        
                temp.append(thingnospace) #index 0 is hi
        localstringsDICT0arr.append(temp)
        #print(localstringsDICT0arr)
        #sleep(1)

        

        #find tokens in unspliced that contain split characters inside them
        for tok in bunspliced:
            inner = re.split(r"[,.!?()]", tok)
            if len([p for p in inner if p]) > 1 or len(inner)>2:
                print("Duplicated Tokens ??????")
                print(repr(tok))
                print(inner)
                print(unspliced)
                print(splicedspaces)
                print(s)
                print(temp)
                print(aunspliced)
                sleep(0.1)
                print("????????????????????????")
    #print(len(localstringsDICT0arr))
    #print(len(localstringsDICT0arrpunc))

    data=[]
    pos=2 + 2 * len(localstringsDICT0arr)
    offsets=[]

    debugging = False

    temp = b""
    for i in range(len(localstringsDICT0arr)):
        temp = b""
        issues=0
        for c in range(len(localstringsDICT0arr[i])):
            """
            print(c)
            print(i)
            print(localstringsDICT0arr[i])
            print(stringsDICT0arr[stringsDICT0data.index(localstringsDICT0arr[i][c])])
            print(localstringsDICT0arrpunc[i])
            print(re.split(r"[F]",localstringsDICT0arrpunc[i][c-issues-1]))
            print(issues)
            """
                            
            thingy = re.split(r"[F]",localstringsDICT0arrpunc[i][c-issues])
            try:
                pass#localstringsDICT0arrpunc[i][0]
            except IndexError:
                print(localstringsDICT0arr[i])
                print(stringsDICT0arr[stringsDICT0data.index(localstringsDICT0arr[i])])
                print(localstringsDICT0arrpunc[i])
                print(thingy)
                time.sleep(12) 
            if thingy and thingy[0] != "":
                chars = list(thingy[0])
                for a in chars:
                    temp+=(a.encode("ascii"))+b"\0"
            temp+=(struct.pack("<H", localstringsDICT0arr[i][c]))
            temping = 0
            for b in range(len(thingy)-2):
                if False and debugging:
                    print(b)
                    print(localstringsDICT0arr[i])
                    print(localstringsDICT0arrpunc[i])
                    print(len(localstringsDICT0arr[i]))
                    print(len(localstringsDICT0arrpunc[i])+issues)
                    print(localstringsDICT0arrpunc[i][c-issues])
                    input()
                if thingy and thingy[b+1] != "":                         #specifically becuase of decimals
                                #"""
                                print('---')
                                print(b+1)
                                print(c)
                                debugging=True
                                print(i)
                                print(thingy)
                                print(localstringsDICT0arr[i])
                                print(localstringsDICT0arrpunc[i])
                                print(localstringsDICT0arrpunc[i][c-issues])
                                print(stringsDICT0arr[stringsDICT0data.index(localstringsDICT0arr[i][c])])
                                print(localstringsDICT0arrpunc[i])
                                print(re.split(r"[F]",localstringsDICT0arrpunc[i][c-issues-1]))
                                print(issues)
                                print(list(thingy[b+1]))
                                #input()
                                #"""

                                chars = list(thingy[b+1])
                                print(chars)
                                for a in chars:
                                    temp+=(a.encode("ascii"))+b"\0"
                                
                                temping+=1
                                s2 = localstringsDICT0arrpunc[i][c-issues]
                                localstringsDICT0arrpunc[i][c-issues] = s2[:b+1] + "F" + s2[b + 2:]
                                print(s2)
                                print(localstringsDICT0arrpunc[i][c-issues])
                                print(localstringsDICT0arrpunc[i])
                                print(temp)
                                #input()
            issues+=temping
            if temping:
                continue
            if thingy and thingy[-1] != "":
                chars = list(thingy[-1])
                for a in chars:
                    temp+=(a.encode("ascii"))+b"\0"
            
            if False and debugging and stringsDICT0arr[stringsDICT0data.index(localstringsDICT0arr[i][c])] == "618":
                print("!@#!@#!@#@!#@!")
                print(localstringsDICT0arrpunc[i])
                print(localstringsDICT0arr[i])
                print(len(thingy))
                print(thingy)
                print(stringsDICT0arr[stringsDICT0data.index(localstringsDICT0arr[i][c])])
                print(temp)
                input()
        data.append(temp)
    for d in data:
        offsets.append(pos)
        pos += len(d)
    with open(path, "wb") as f:
        f.write(struct.pack("<H", len(localstringsDICT0arr)))
        for o in offsets:
            f.write(struct.pack("<H", o))
        f.write(b"".join(data))
    
    #define in cpp
    
    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"//index start of new topic in {path[:-4]}\nextern const uint16_t {path[:-4]}_pointer[] = {{\n")
        for i in stringscounts:
            f.write(f"\t{i},\n")
        f.write(f"}};\nextern const size_t {path[:-4]}_pointer_len = sizeof({path[:-4]}_pointer)/2;\n\n")

    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"//index amount of topics in {path[:-4]}\nextern const uint16_t {path[:-4]}_count[] = {{\n")
        for i in stringsamountcounts:
            f.write(f"\t{i},\n")
        f.write(f"}};\nextern const size_t {path[:-4]}_count_len = sizeof({path[:-4]}_count)/2;\n\n")
        

    ## at the end it will be the {positions of strings, strings}
    ## WILL NEED TO BE UPDATED FOR OUTPUT FOR OBVIOUS REASONS

#redefine cpp
try:
    os.remove("src/appvar_lengths.cpp")
except FileNotFoundError:
    print("appvar_lengths.cpp no exist")
try:
    os.remove("src/appvar_lengths.h")
except FileNotFoundError:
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
""")

stringsDICT0data=[]
stringsDICT0arr=[]
offset=0
test = offset #reserve \0

longest_word = ""

# FILE INPUT FUNCTIONS
prev_key = 0
amount_count = 0
prev_count = 0
def file():
    global prev_key
    global amount_count
    global prev_count
    global words
    global stringsDICT0data
    global stringsDICT0arr
    global offset
    global test
    global longest_word
    prev_key = 0
    amount_count = 0
    prev_count = 0
    pack(words["input"],"FDINPUT.bin")
    print("--------------------")
    prev_key = 0
    amount_count = 0
    prev_count = 0#-len(words["output"][list(words["output"])[0]])
    pack(words["output"],"FDOUTPUT.bin")
    print("--------------------")
    prev_key = 0
    amount_count = 0
    prev_count = 0#-len(words["output"][list(words["output"])[0]])
    pack(words["POOLS"],"FDPOOLS.bin")
    print("--------------------")

def pack_all():
    file()
    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"""/*\n
    """)

    print("dictionary #######")
    print(stringsDICT0arr)
    print(len(stringsDICT0arr))
    print(f"length of all dictionary strings combined: {test}")
    #print(localstringsDICT0arrpunc)
    print("###################")
    print("@@@@@@@@@@@@@@@@@@@")
    print("LONGEST WORD:")
    print(longest_word)
    print(len(longest_word))
    print("@@@@@@@@@@@@@@@@@@@")

    """
    asdads=[]
    for idx, val in enumerate(stringsDICT0data):
        if val % 256 == 0:
            print("WARNING: THIS HAS \\0 IN IT !!!!!!!!!!!! (updated)")
            print(f"AT THIS: {stringsDICT0arr[idx]}")
            print(f"WITH VALUE: {val}")
            print(f"AT INDEX: {stringsDICT0data[idx]}")
                    
            for j in range(idx, len(stringsDICT0data)):
                stringsDICT0data[j] += 1
                
            print(f"REPACKING!!!")
            
            file()
            print(len(stringsDICT0arr))
            asdads.append(idx)

            print("UPDATED VALUE: ")
            print(f"AT THIS: {stringsDICT0arr[idx]}")
            print(f"WITH VALUE: {val}")
            print(f"AT INDEX: {stringsDICT0data[idx]}")
    for idx in asdads:
        stringsDICT0arr[idx-1] += "\0"
    """     

    for i in [',','.','!','?','(',')']:
        d = (ord(i) + offset)
        try:
            e = stringsDICT0data.index(d)
            print(f"WARNING: CHARACTER {i} IS AN INDEX!!!!!!!!!!!!")
            print(f"SEE THIS: {stringsDICT0arr[e]}")
            print(f"AT INDEX: {d}")
        except ValueError:
            pass

        

    with open("src/appvar_lengths.cpp", "a") as f:
        f.write(f"""*/

    extern const size_t longest_word = {len(longest_word)};
    """)
    with open("src/appvar_lengths.h", "a") as f:
        f.write(f"""
    extern const size_t longest_word;
    """)

    data=[]
    for s in stringsDICT0arr:
        data.append(s.encode("ascii") + b"\0") ##do items in char

    with open("FDDICT.bin", "wb") as f:
        f.write(b"".join(data))



#part 2



def export_POOL():
        global POOLS, words
        words.setdefault("POOLS", {})
        for key,value in POOLS.items():
                arr = list(value)
                index = key.replace(" ", "_").replace("-", "_")+"_"
                words["POOLS"].setdefault(index, []).extend(arr)

POOLS = {}
def add_POOL(name,arr):
        POOLS.setdefault(name, []).extend(list(arr))
        
"""
add_POOL("POOL_COMPLIMENT",
        {
         "you have great taste in sprites.", "you're really thoughtful, {n}.", "your curiosity is awesome.",
         "you make this little screen a nicer place.", "you're braver than you think.", "i like how you think.",
         "your smile is probably amazing.", "you're one of a kind.", "you're doing better than you realize.",
         "you make me want to blink twice.", "you have a kind heart.", "you're a great person to talk to.",
        }
)

#more
R({"compliment","say something nice","cheer me up","encourage me","motivate me","motivation","inspire me","i need a hug","hug","hugs","pep talk"}, POOLS.POOL_COMPLIMENT)
R({"quote","wisdom","advice","give me advice","what should i do","life advice","tip","tips","suggest","recommend"}, {
 "be kind to yourself. you're doing your best.",
 "small steps every day beat giant leaps once a year.",
 "sleep, water, and a little sunshine fix more than you'd think.",
 "ask for help early. it's a strength, not a weakness.",
 "start before you feel ready.",
 "protect your peace, it's worth more than being right.",
 "do one thing you've been avoiding, then reward yourself.",
 "you don't have to be perfect to be loved.",
 "take breaks. even computers need to rest.",
 "if something is hard, it's usually because you're growing.",
 "learn one tiny thing each day. it adds up fast.",
 "talk to people you trust. you don't have to carry it alone.",
})

#opening lines
add_POOL("OPEN", {"hmm,","ooh,","well,","okay so","honestly,","interesting!","huh.","wait,","oh!","right,","yeah,","hehe,","ahh,","hm hm,","so,","alright,"})
#if doesn't know
add_POOL("MID_T", {
 "i don't know much about %s, but i want to learn.",
 "%s sounds really interesting.",
 "you brought up %s and now i'm curious.",
 "i've been thinking about %s too, kind of.",
 "tell me what you like about %s.",
 "%s is a big topic. where should we start?",
 "my little brain is buzzing about %s.",
 "%s? that's new for me, i love it.",
 "what made you think of %s?",
 "i wonder what %s looks like from your side.",
 "%s seems important to you.",
 "i like how you talk about %s.",
 "if %s were a pixel, what color would it be?",
 "i'm no expert on %s, but i'm a good listener.",
 "everyone has a different take on %s.",
 "%s, huh? my pixels are tingling.",
 "%s makes me want to blink twice.",
 "i could chat about %s all day.",
 "you know, %s kind of fits your vibe.",
 "%s! okay, i'm paying full attention now.",
})
#if doesn't know, questions
add_POOL("MID_Q",{
 "that's a good question, and i'm not totally sure.",
 "i'd say it depends, but i lean toward yes.",
 "my guess is maybe. what's yours?",
 "great question! my pixels are thinking hard.",
 "i don't have the full answer, but let's figure it out.",
 "ooh, i've wondered about that too.",
 "probably! but don't quote me.",
 "i'd love to hear your answer first.",
 "tricky one. some say yes, some say no.",
 "i think the answer is somewhere in the middle.",
 "if i had to pick, i'd say yes :3",
 "hmm, i'd say no, but i'm often wrong.",
})
#if doesn't know, say no
add_POOL("MID_N", {
 "i'm not sure i got that, but i'm listening.",
 "i like when you share your thoughts with me.",
 "that's cool. my face is smiling.",
 "go on, i'm all pixels.",
 "my brain is small, but my heart is big.",
 "that made me think. in a green way.",
 "okay, i'm taking notes in my tiny head.",
 "i hear you, loud and clear.",
 "you always say interesting things.",
 "that's neat. keep going!",
 "thanks for telling me that.",
 "i'm following you, i think!",
 "i love just chatting like this.",
 "wow. okay. noted.",
 "that's unexpected, in a good way.",
})
#closing statements
add_POOL("CLOSE",{
 "tell me more :3", "what do you think?", "how does that make you feel?", "want to keep chatting?",
 "i'm all ears.", "anything else on your mind?", "go on!", "you can ask me for a joke too.",
 "i'm glad you told me.", "blink blink.", "what else is new?", "let's hear it!",
})

"""

add_POOL("STOP", 
        set("""the and for are but not you your yours with that this what when
where who why how can will just have has had was were been being from they them
their then than about into over under again once here there some more most such
only own same too very cant dont isnt arent wont would could should shall might
must does did doing done also like want need know tell please make made get got
let say said see look going gonna wanna lets thing things really maybe""".split())
)

"""
# ;93/ lol
# doesn't do anything
def countTotal():
  global test
  global P
  n = test # or amount_count (output) CHECK LATER
  #already done above maybe for _, r in ipairs(RULES) do n = n + #r.r end
  gen = len(P.OPEN) * (len(P.MID_T) + len(P.MID_Q) + len(P.MID_N)) * len(P.CLOSE)
  # #P.OPEN * #P.MID_T * #P.CLOSE + #P.OPEN * #P.MID_Q * #P.CLOSE + #P.OPEN * #P.MID_N * #P.CLOSE
  return [n, gen, n + gen]
"""

export_POOL()


pack_all()