#I will follow the image block just like 
#Birds of Blood and Snow game to load images in a simple way
#turns out I have to make the image definition only when there is like two pictures and they are alternating between each other.
image blahaj_dance:
    "blahaj_dance_1.png"
    0.2
    "blahaj_dance_2.png"
    0.2
    repeat

image phone_3_missed:
    "phone_3_missed 1.png"
    0.2
    "phone_3_missed 2.png"
    0.2
    repeat

image phone_9_missed:
    "phone_9_missed 1.png"
    0.2
    "phone_9_missed 2.png"
    0.2
    repeat

image snow1 = Fixed(SnowBlossom("images/snow1.png", 50, xspeed=(20, 50), yspeed=(100, 200)))
image snow2 = Fixed(SnowBlossom("images/snow2.png", 50, xspeed=(20, 50), yspeed=(100, 200)))


##this is a test for the wheel to see if it is worth it or not!




#defining some persistent variables for the game. 
default calm = 0
default guitar_days = 0
default relapsed = False
default relapse_days = 0
default days_lost = 0
default mom_insight = False

#workout montage mayne!!
default qte_clicks = 0
default workout_wins = 0
default ex_i = 0
default ex_name = ""
default ex_goal = 0
define EXERCISES = [("Pushups", 10), ("Pullups", 6), ("Situps", 10), ("Squats", 10), ("Jump rope", 200)]

#relapse crashout mayne!!
default skip_day = 0
define SKIP_LINES = [
    "Same room. Same silence. The fire needs wood.",
    "I tell myself tomorrow will be different.",
    "The manga sits unopened. The guitar sits in its corner.",
    "I know exactly what this is. Knowing doesn't help yet.",
    "The quiet is louder than it was on the 24th."
]

#I am putting three endings, the thumbnail of my game will be a smooth giveaway on how many endings are there
default persistent.ending_good = False
default persistent.ending_guitar = False
default persistent.ending_wheel = False

## screen for the qts, nevermind
screen qte_screen(prompt, seconds):
    modal True
    text "[prompt]" xalign 0.5 ypos 0.25 size 60
    text "Reps: [qte_clicks]" xalign 0.5 ypos 0.42 size 40
    textbutton "PUSH!" xalign 0.5 ypos 0.6 text_size 64 action SetVariable("qte clicks", qte_clicks + 1)
    timer seconds action Return(True)

label to_living_room(lit=True):
    scene bg_living_room
    if lit:
        #play some fire crackle sound
        uv "Man they got some serious fire burning!!"
    return


label day_card(txt):
    scene black with fade
    centered "{size=64}[txt]{/size}"
    return



# The game starts here.
##====================================================================
##  24TH DECEMBER - PROLOGUE "I AM STUCK HERE MAYNE!!!"
##====================================================================

label start:
    call day_card("24th December\n{size=36}Christmas Eve{/size}")

    call to_living_room(False)
    #something for showing snow
    n "Christmas Eve. The whole neighbourhood is buried under thick, silent snow.\n"
    n "My housemates left before the first flake fell. Both of them went back to their parents to spend the final days of the year.\n"
    n "When they were around, the silence never had a chance. We watched {i}The Walking Dead{/i},played video games, arguing about each other's taste in women.\n"
    n "I've been fighting my own battle for a while now. Its been like what? 7 years? It was easy when there was something happening.\n"
    n "I was way too busy with university assignments and juggling university life with personal life.\n"
    n "I had a feeling something like this would happen, so I stocked up for two months. Well done!! (Patting myself)\n"
    nvl clear

    scene phone_3_missed with dissolve
    n "My phone buzzes on the table."
    n "{b}3 missed calls: Mom.{/b}"
    n "I know how that call goes. I switch the phone off to save the battery."
    n "That isn't why. There is something serious."
    nvl clear
    #hide phone_3_missed
    #with fade

    scene bg_living_room
    n "Then the quiet arrives."
    n "Oh no..."
    n "No no no no no no..."
    n "My brain hates it. It wants to fill the silence with something!!!"
    n "I pace. I sit. I pace again. I roll around my bed like a rotisserie chicken."
    n "Screw this. Let me try getting some wood for the fireplace and light it up."
    n "There is no electricity, but plenty of wood. Should be doable, right?"
    n "There are few things on my hand that I want to finish before the year ends."
    n "This solitude will be a blessing and curse. I need to use this solitude carefully."
    nvl clear

    jump day_25

    
    
    return





##I am just setting these days 

##===================================================================
##  25TH DECEMBER - THIS WAS DURING CHRISTMAS, YEAH I WAS STUCK AT HOME IN MANCHESTER
##===================================================================
label day_25:
    call day_card("25th December\n{size=36}Christmas{/size}")
    call to_living_room
    "Christmas morning, with nobody to celebrate it with!!"

    menu:
        "What do I dooooooooooooo????"

        "Read a few chapters of manga":
            uv "I've been avoiding GTO for quite some time. Too many volumes mayne!"
            uv "But today nobody is stopping me. hehehehehe"
            n "Chapter after chapter, the fire crackles beside me for warmth."
            nvl clear

        "Play some guitar, pluck few strings":
            $ guitar_days += 1
            #play that persona stat sound
            $ calm += 1
            #again play that persona stat sound
            uv "I know few open chords and power chords. But I don't feel satisfied with it."
            n "So I sit and learn how each note sounds on different frets."
            n "Then I remembered. Power chord is literally Root note + 5th note + root note but an octave high."
            nvl clear

        "Sleep":
            show bg_sleep_option
            with dissolve 
            n "Back in my usual rotisserie routine."
            n "I've had BLAHAJ since the end of my third year of uni, when I was alone."
            n "Got him from the good ol' IKEA"
            nvl clear

        "{color=#ff8fb3}The quick fix...{/color}":
            $ relapsed = True
            $ relapse_days = 25
            #jump relapse_start

    n "Evening comes. The fire is getting dim. (insert Clash Royale King GRRRR emote)."
    n "Just before sleep, a tune starts humming itself in my head. I don't know where and how it came."
    nvl clear
    jump day_26


    #return

##===================================================================
##  26TH DECEMBER 
##===================================================================
label day_26:
    call day_card("26th December")
    scene bg_kitchen
    with fade 
    n "Christmas is gone. Somewhere far away, someone is already testing fireworks."
    uv "Man, these people have no chill"

    n "Breakfast, though, sound refreshing. I washed the chicken, dice it into cubes, melt a lot of butter and I mean a lot, cholestrol ain't stopping me from having fun."
    uv "Yeah. Still need to work on my cooking but as long as it is edible. I'm a-okay."
    n "Proud that I can still cook, I check the clock. 11:00 AM. {i}Apparently{/i}"
    n "Two to three hours chasing the right flavour. Who chairs? I mattress."
    nvl clear

    call to_living_room
    n "Nothing beats a hot bath in cold weather."
    "I sit down. Alone."
    n "The silence is back. That same agitated feeling, panicking, like I could explode."
    n "My right foot keeps twitching. My whole body is craving something fun."

    menu:
        "What do I doooo?? AGAIN????"

        "Sit quiet. Just quiet. Do nothing":
            $ calm += 2
            $ mom_insight = True
            n "I go still. Silence. The feeling swells, but if I don't focus into it, it will pass. It did!"
            n "And in the quiet, a question I've been dodging walks right in."
            n "{b}What actually happened between me and my mom?{/b}"
            n "She never starts with advice. She starts with {i}\"Are you eating properly?\"{/i} and somewhere around the third sentence it turns into {i}\"Are you okay?\"{/i}"
            n "That second question is the one I can't answer. So I drop the call. I switch the phone off."
            uv "It was never the advice. I hung up because she was right. I hate to admit but she was right. I am not a-okay. Me no okay-lo."
            nvl clear

        "Play the guitar, the tune from your head.":
            $ guitar_days += 1
            $ calm += 1
            n "That tune from last night wouldn't let me sleep."
            n "I sit down and hunt for it on the fretboard. Which note fits? Which doesn't?"
            uv "Chat... am I composing music now??"

        "Dance with BLAHAJ. AAAHHHHHH":
            $ calm += 1
            scene blahaj_dance
            with dissolve 
            n "I pick up my beloved shark and start humming that tune."
            n "We dance from room to room. I hold his fin and twirl around the living room with full enthusiasm."
            n "It goes on for quite some time. It's the happiest I've been all week."
            nvl clear

    jump day_27

    #return

##=====================================================================
##  27TH DECEMBER - THE WORKOUT MONTAGE DAY HIEEEE YAAAAHHHHH!!!
##=====================================================================
label day_27:
    call day_card("27th December")
    scene bg_sleep_option
    with fade 
    n "My usual morning: hot bath, good morning to BLAHAJ"
    hide bg_sleep_option
    scene black with fade 
    n "Then, feeling lazy, I decide to do something about it. "
    uv "Workout time, I guess."

    $ workout_wins = 0
    $ ex_i = 0
    while ex_i < len(EXERCISES):
        $ ex_name, ex_goal = EXERCISES[ex_i]
        $ qte_clicks = 0
        call screen qte_screen(ex_name, 4)
        if qte_clicks >= ex_goal:
            "[ex_name]: clean. Felt great"
            $ workout_wins += 1
        else:
            "[ex_name]: ugly, but I got through it."
        $ ex_i += 1
    
    $ calm += 1
    n "Breaking a sweat was the best decision I made."
    n "On to another hot bath."
    uv "I AM TAKING WAY TOO MANY HOT BATHS, MAYNE!!"
    n "I say goodnight to BLAHAJ and go to sleep."
    nvl clear

    jump day_28
    
    #return

##=====================================================================
##  28TH DECEMBER - JUST A NORMAL DAY I THINK SO, NO PRESSURE!!!
##=====================================================================
label day_28:
    call day_card("28th December")
    call to_living_room
    n "I'm by the fireplace, still turning that tune over in my head. But I want to do something else."

    menu:
        "What do I do?"

        "Keep working on that tune!":
            $ guitar_days += 1
            $ calm += 1
            n "Hours disappear. The melody started to take its shape."
            n "I record a rought take on my phone. {i}At least I recorded it.{/i}"
            nvl clear
            
        "Read the manga. Why Onizuka angry?":
            n "Someone at the academy has framed Onizuka with a fake scandal."
            n "And now he has to be expelled as soon as possible. It shooketh both him and the chairwoman."
            n "Turns out it was the principal, jealous I guess"
            uv "What an old creep!!"
            nvl clear

        "{color=#ff8fb3}The quick fix...{/color}":
            $ relapsed = True
            $ relapse_days = 28
            jump relapse_start

    jump day_29

    #return

##=====================================================================
##  29th DECEMBER - yeah this where another of those mom insight that really needs me.
##=====================================================================
label day_29:
    call day_card("29th December")
    scene bg_snowstreet
    with fade 
    n "The snow outside is thinning. Maybe, just maybe, I can go out and see how the neighbourhood is doing."
    uv "Maybe I should go outside"
    uv "I want to go outside, but is it necessary to go outside?"
    n "I stand at the door and I Wonder, if you know, what it means....."
    n "Well. That was a waste of time."
    nvl clear
    hide bg_snowstreet

    call to_living_room
    if mom_insight:
        n "But it wasn't a waste. Standing there, I finally know what I want to say to Mom."
        n "Once the air is clear, I can fix this."
        nvl clear

    else:
        "I turn on the phone back on to see if I can catch some signals."
        show phone_9_missed
        with dissolve 
        n "{b}9 missed calls: Mom.{/b} One voicemail."
        show mom_portrait at right 
        ma "Beta, it's Mom. The news says the snow is very bad over there."
        ma "I'm not calling to give advice. I just want to hear your voice. Call when you're ready."
        hide mom_portrait
        hide phone_9_missed
        with dissolve 
        n "I switch the phone off again before the battery dies. My hands aren't steady."
        uv "She was never the problem. I hung up because I was scared she was right."
        $ mom_insight = True
        nvl clear

    jump day_30

    #return

##=====================================================================
##   30TH DECEMBER - ONE LAST DAY TO MAKE A DIFFERENCE
##=====================================================================
label day_30:
    call day_card("30th December")
    #call to_living_room
    n "The day after tomorrow is New Year's. I'm ready."
    n "I take a pen and write down how I'll approach Mom. Not a speech. Just the first sentence."
    "{i}\"Ma, I'm sorry I stopped picking up.\"{/i}"

    menu:
        "One last day to make a difference. What do I do?"

        "Finish writing the music":
            $ guitar_days += 1
            $ calm += 1
            n "I play it start to finish. Every note sits where it should."
            n "STREETS AIN'T READY FOR THE SHIT RIGHT HERE!"
            nvl clear

        "Finish the manga volumes":
            n "The last volume went fast. Onizuka wins, he might be pervert, loud and absolute deranged, but he refuses to give up on his students. He may not be the teacher everyone wants, he became one everyone needs."
            n "I close the book and sit with it for a long minute."
            nvl clear
            uv "DAMN"

    "The fire pops. I notice something."
    if calm >= 4:
        n "I'm sitting here in total silence, and I'm {i}okay{/i}."
        n "I don't need to consume anything to fill it. Living in the silence is much easier than forcing something."
        $ calm += 1
        nvl clear
    else:
        n "The silence isn't screaming anymore. It pokes at me, but I can sit through it."
        n "Living in the silence."
        nvl clear
    
    jump day_31

    #return

##======================================================================
##   31ST DECEMBER - SO THERE ARE TWO VERSIONS OF 31ST ROUTE
##   ONE BEING THE NORMAL AND ANOTHER BEING THE RELAPSE ROUTE GETTING INTO THE WHEEL ENDING
##======================================================================
label day_31:
    call day_card("31st December")
    call to_living_room(False)
    n "a ray of sunshine finally cuts through the window."
    show bg_sleep_option
    with dissolve
    n "I pack one big suitcase, and that's it. BLAHAJ goes on top, along with my books and guitar."
    n "I have had enough of this house. I need mom."
    nvl clear 

    if guitar_days >= 3:
        n "I sense some sort of achievement from my side that I was able to do something with my guitar."
        call guitar_ending
        #call to_living_room(False)

    n "As soon as the roads got clear and the transportation went back to their schedule, I booked a bus to the airport."
    n "I didn't even say goodbye to the house. I just want to leave this life and start again from scratch."
    nvl clear

    jump good_ending

    
    #return

##======================================================================
## YESS THIS IS THE RELAPSE BRANCH, DAMN
##======================================================================
label relapse_start:
    $ days_lost = 31 - relapse_days
    scene black with fade
    n "I'm not going to narrate this part."
    n "The fire keeps burning. The silence stops."
    n "This something I have been dealing for quite some time."
    n "I thought it was gone, forever when I arrived to a new country."
    n "But it came back and this time louder."
    n "{i}\"See? This is why.\"{/i}"
    nvl clear

    $ skip_day = relapse_days + 1
    while skip_day <= 30:
        #block of code to run
        scene black 
        $ skip_text = SKIP_LINES[skip_day - 26]
        #centered "{size=48}[skip_day]th December{/size}\n\n{i}[skip_text]{/i}"
        $ skip_text += 1

    n "The days blue. I lose [days_lost] of them."
    n "No manga, no music, no dance with BLAHAJ. Just fire, floor and the loop."
    nvl clear

    jump the_wheel 

    #return

default skip_text = ""

##======================================================================
##     THE WHEEL ENDING - BASICALLY IF I RELAPSE THE POST NUT CLARITY 
##     JUST MAKES AWARE OF STUFF BEYOND THE 3 DIMENSIONS.
##     GOD I SOUND SO STUPID
##======================================================================
label the_wheel:
    call day_card("31st December")
    n "I woke up on the floor. The fire has burned down to ash."
    n "I lost my appetite for everything. I'm a bean that lives. gets warm, and goes round and round in the same loop."
    n "The silence is back, and it needs filling. {i}What do I do?{/i}"

    show wheel with dissolve
    n "Something shimmers at the end of my vision. Behind my left shoulder."

    call screen wheel_hint



    return


##=======================================================================
##    HEHEHEHEHEHEHE MY FAVOURITE ENDING
##      GUITAR ENDING
##=======================================================================
label guitar_ending:

    return


##=======================================================================
##      THE GOOD ENDING I ALWAYS WANTED
##=======================================================================
label good_ending:

    return

