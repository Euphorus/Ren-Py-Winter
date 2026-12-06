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
    with fade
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
    call day_card("25th December")
    call to_living_room
    "Christmas morning, with nobody to celebrate it with!!"

    menu:
        "What do I dooooooooooooo????"

        "Read a few chapters of manga":
            uv "I've been avoiding GTO for quite some time. Too many volumes mayne!"
            uv "But today nobody is stopping me. hehehehehe"
            n "Chapter after chapter, the fire crackles beside me for warmth."

        "Play some guitar, pluck few strings":
            $ guitar_days += 1
            #play that persona stat sound
            $ calm += 1
            #again play that persona stat sound
            uv "I know few open chords and power chords. But I don't feel satisfied with it."
            n "So I sit and learn how each note sounds on different frets."
            n "Then I remembered. Power chord is literally Root note + 5th note + root note but an octave high."

        "Sleep":
            show bg_sleep_option
            with dissolve 
            n "Back in my usual rotisserie routine."
            n "I've had BLAHAJ since the end of my third year of uni, when I was alone."
            n "Got him from the good ol' IKEA"

        "{color=#ff8fb3}The quick fix...{/color}":
            $ relapsed = True
            $ relapse_days = 25
            #jump relapse_start

    n "Evening comes. The fire is getting dim. (insert Clash Royale King GRRRR emote)."
    n "Just before sleep, a tune starts humming itself in my head. I don't know where and how it came."
    #jump day_26


    return

##===================================================================
##  26TH DECEMBER 
##===================================================================
label day_26:

    return

##=====================================================================
##  27TH DECEMBER - THE WORKOUT MONTAGE DAY HIEEEE YAAAAHHHHH!!!
##=====================================================================
label day_27:

    return

##=====================================================================
##  28TH DECEMBER - JUST A NORMAL DAY I THINK SO, NO PRESSURE!!!
##=====================================================================
label day_28:

    return

##=====================================================================
##  29th DECEMBER - yeah this where another of those mom insight that really needs me.
##=====================================================================
label day_29:

    return

##=====================================================================
##   30TH DECEMBER - ONE LAST DAY TO MAKE A DIFFERENCE
##=====================================================================
label day_30:

    return

##======================================================================
##   31ST DECEMBER - SO THERE ARE TWO VERSIONS OF 31ST ROUTE
##   ONE BEING THE NORMAL AND ANOTHER BEING THE RELAPSE ROUTE GETTING INTO THE WHEEL ENDING
##======================================================================
label day_31:

    return

##======================================================================
## YESS THIS IS THE RELAPSE BRANCH, DAMN
##======================================================================
label relapse_start:

    return

##======================================================================
##     THE WHEEL ENDING - BASICALLY IF I RELAPSE THE POST NUT CLARITY 
##     JUST MAKES AWARE OF STUFF BEYOND THE 3 DIMENSIONS.
##     GOD I SOUND SO STUPID
##======================================================================
label the_wheel:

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

