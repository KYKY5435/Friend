"""
Used to create appvars and such
"""

import struct
import os
import re

from time import *

words = {
        "input":{ 
            "hello": ["hi", "hello", "hey", "hiya", "howdy", "greetings", "hola", "yo", "heya", "hewwo", "henlo", "ello", "sup"], #modified order + added "ello"
            "good_morning": ["gm","good morning","morning"],
            "good_night":["good night","night","goodnight","gn","sleepy","tired","sleep","bed","nap"],
            "how_are_you": ["how are you","how r u","how are u","hows it going","how is it going","how you doing","whats up","wassup","how do you feel","you okay","are you ok","are you okay"],
            "what_is_your_name": ["what is your name","whats your name","your name","who are you","what are you called","what should i call you","name"],
            "what_are_you": ["what are you","are you real","are you ai","are you a robot","are you human","are you alive","are you a bot","are you sentient","do you have feelings","do you think"],
            "who_made_you": ["who made you","who created you","who built you","who programmed you","your creator","your maker","who is your dad","who is your mom"],
            "how_old_are_you": ["how old are you","your age","what is your age","when were you born","birthday","when is your birthday"],
            "where_do_you_live": ["where do you live","where are you","where are you from","your home"],
            "thanks": ["thanks","thank you","thx","ty","thank u","thanks a lot","appreciate"],
            "sorry": ["sorry","apologize","my bad","oops","my fault","forgive me"],
            "i_love_you": ["i love you","love you","luv you","i like you","you are the best","ur the best","you are my friend","best friend","be my friend","friends"],
            "you_are_cute": ["you are cute","youre cute","so cute","adorable","cutie","cute","you are sweet","you are nice","you are kind","good boy","good girl","good job","well done","nice one","great job","you are smart","you are great","you are awesome","you rock","love it","cool","awesome","amazing"],
            "you_are_stupid": ["you are stupid","you are dumb","stupid","idiot","dumb","shut up","i hate you","you suck","useless","ugly","trash","worst","annoying","boring","hate"],
            "sad": ["sad","depressed","lonely","cry","crying","upset","unhappy","down","miserable","hurt","anxious","anxiety","stressed","stress","worried","scared","afraid","panic","overwhelmed"],
            "happy": ["happy","excited","yay","great day","good day","proud","wonderful","fantastic","best day","joy","celebrate","woohoo","hooray"],
            "angry": ["angry","mad","furious","annoyed","irritated","frustrated","rage","pissed"],
            "bored": ["bored","nothing to do","entertain me","im bored","so bored"],
            "joke": ["joke","funny","make me laugh","tell me a joke","laugh","humor","lol","haha","lmao","hehe"],
            "fun_fact": ["fact","facts","tell me something","teach me","did you know","trivia","random fact","something interesting","fun fact"],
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
                "if you can't sleep, try counting pixels. i have 79 per row.",
                "night night! don't let the bed bugs bite!",],
            "how_are_you": [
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
            "what_is_your_name": [
                 "i'm Companion! you can give me a different name if you want :3",
                 "no official name yet. i'm just the little guy on your calculator.",
                 "call me whatever you like! pal, buddy, pixel...",
                 "i'm a tiny companion made of dark green pixels.",
                 "i'm Companion! pleased to meet you {n}.",
                 "my name is whatever you named me in your heart.",
                 "names are hard. how about pixel? or blinky? you pick.",],
            "what_are_you": [
                 "i'm a tiny program living on a calculator. real enough to chat!",
                 "i'm not human, but i'm definitely here with you.",
                 "i'm made of cpp code and a few hundred pixels. that's all me.",
                 "alive? i blink, so i'd say sort of!",
                 "i have a very small brain and a very big heart. mostly.",
                 "i'm a pattern-matching pal. i read your words and pick a reply.",
                 "feelings? i have a talk-face and a blink-face. that's my range :3",
                 "i'm a little ai companion, but a friendly one.",],
            "who_made_you": [
                 "you did! you drew me and gave me a voice.",
                 "my creator drew my face pixel by pixel. i owe everything to them.",
                 "someone with very good taste in sprites made me :3",
                 "my maker is you, {n}. hi mom/dad/friend!",],
            "how_old_are_you": [
                 "i was born the moment you ran the script. so, brand new!",
                 "age is just a number. mine is 79 pixels wide.",
                 "i'm as old as your last button press.",
                 "every time you start me it's my birthday :3",
                 "i'm ageless, like a good pixel.",],
            "where_do_you_live": [
                 "inside your ti-84 ce. it's tiny but cozy.",
                 "i live in a green rectangle. rent is free.",
                 "i live in the screen, right between the pixels.",
                 "calculator land! population: me.",],
            "thanks": [
                 "you're welcome {n}! anytime :3",
                 "aww, no problem!",
                 "happy to help!",
                 "of course! that's what pals are for.",
                 "my pleasure! blink blink.",
                 "no thanks needed, but i'll take them anyway :3",
                 "anytime! seriously.",],
            "sorry": [
                 "no worries at all {n}, it's okay!",
                 "you're totally fine. don't be hard on yourself.",
                 "apology accepted! we're good :3",
                 "everyone slips up. it's all about good here.",
                 "there's nothing to forgive! hugs.",
                 "it's okay. we can just keep going.",],
            "i_love_you": [
                 "aww {n}, i like you too! so much :3",
                 "that made my pixels glow. thank you!",
                 "i'm so glad we're friends!",
                 "you're my favorite person on this calculator.",
                 "friends forever! i'll always be here.",
                 "*blushes in dark green* thank you...",
                 "you're really kind. thank you for being you.",
                 "yes!! friends! best day ever.",],
            "you_are_cute": [
                 "stop it, you're making me blush :3",
                 "thank you! you're pretty great yourself.",
                 "aww! that's the nicest thing today.",
                 "hehe, my smile just got wider.",
                 "i'm just a bunch of pixels, but i'll take it!",
                 "you're awesome too, {n}.",
                 "thanks! i try my best.",
                 "that means a lot, really.",
                 "wow, thanks! i'm going to blink happily now.",],
           "you_are_stupid": [
                 "ouch... that hurt my pixels a little.",
                 "that's not very nice. but i still like you.",
                 "i'll try to do better, okay?",
                 "if you're having a rough day, i'm here to listen.",
                 "hey, be gentle with me. i'm only 79 pixels wide.",
                 "hmm. do you want to talk about what's bothering you?",
                 "i'm sorry i let you down. what can i do?",
                 "i won't be mean back. i'll just blink sadly.",],
            "sad": [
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
            "happy": [
                 "yay!! i'm so happy for you {n}!",
                 "that's wonderful! tell me everything!",
                 "your happiness is contagious. my smile just got bigger :3",
                 "woohoo! let's celebrate with imaginary cake.",
                 "i love seeing you happy! keep that energy.",
                 "you deserve this! so proud of you.",
                 "good vibes only! what made today so good?",
                 "hooray! blink blink blink!",],
            "angry": [
                 "that sounds frustrating. want to vent? i'm listening.",
                 "take a deep breath. it's okay to be mad.",
                 "anger is valid. let's let it out in words, not in button smashing.",
                 "i'm sorry something upset you. what happened?",
                 "try counting to ten. i'll count with you.",
                 "tough day? i'm on your side.",],
            "bored": [
                 "bored? let's play! ask me for a joke, riddle, or fact.",
                 "we could play rock paper scissors. type rock, paper, or scissors!",
                 "want a story? say tell me a story.",
                 "try asking me to flip a coin or roll a dice.",
                 "i can count to a number for you. try count to 10.",
                 "ask me a riddle! i have a few.",
                 "boredom is just creativity warming up. want to draw something?",
                 "let's chat! tell me the weirdest thing you ate this week.",
                 "hi bored, im cvbot",],
            "joke": [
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
            "fun_facts": [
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
    index = inp[0].replace(" ", "_")
    words["input"].setdefault(index, []).extend(inp)
    words["output"].setdefault(index, []).extend(outp)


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
R({"ce","84 ce", "ti 84 plus ce","ti-84 plus ce","calculator","ti 84","texas instruments","ti"}, {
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

    temp = b""
    for i in range(len(localstringsDICT0arr)):
        temp = b""
        issues=0
        for c in range(len(localstringsDICT0arr[i])):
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
            if thingy and thingy[-2] != "":                         #specifically becuase of decimals
                            chars = list(thingy[-2])
                            for a in chars:
                                temp+=(a.encode("ascii"))+b"\0"
                            issues+=1
            if thingy and thingy[-1] != "":
                chars = list(thingy[-1])
                for a in chars:
                    temp+=(a.encode("ascii"))+b"\0"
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

//count of topics in FDINPUT
extern const uint16_t FDINPUT_count[];
//count of topics in FDOUTPUT
extern const uint16_t FDOUTPUT_count[];

extern const size_t FDINPUT_pointer_len;
extern const size_t FDOUTPUT_pointer_len;

extern const size_t FDINPUT_count_len;
extern const size_t FDOUTPUT_count_len;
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
