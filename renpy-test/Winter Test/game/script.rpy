# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# The game starts here.

label start:

    default male_character = "Sharma ji ka ladka"
    default female_character = "Rani"

    default met_rani = False

    scene bg_city with dissolve


    show rani casual neutral at left
    with moveinleft
    with dissolve
    rani "what's your name?" (cb_name="rani")

    show yuvraj casual neutral at right
    with moveinright
    with dissolve

    if met_rani == True:
        jump say_nothing

    elif met_rani == False:
        pass


    menu:
        "My name is {i}Yuvraj.{/i}.":
            $ male_character = "Yuvraj"
            rani "That's what I thought!" (cb_name="rani")

        "My name is Sharma ji ka ladka.":
            $ male_character = "Sharma ji ka ladka"
            rani "I'm not sure I can follow you." (cb_name="rani")
            jump confusion

        "Say nothing.":
            jump say_nothing

    yuvraj "What's your name?" (cb_name="yuvraj")
    rani "My name is [female_character]." (cb_name="rani")
    yuvraj "{b}I like your name.{/b}" (cb_name="yuvraj")
    

    # This ends the game.

    return

label say_nothing:
    yuvraj "..." (cb_name="yuvraj")
    rani "..." (cb_name="rani")
    "They stared at each other for quite a while."

    return

label confusion:
    "They both seems confused to get to know each other."
    rani "Are you sure that is your real name?" (cb_name="rani")
    yuvraj "Haa yaaawr!!!!" (cb_name="yuvraj")
    return