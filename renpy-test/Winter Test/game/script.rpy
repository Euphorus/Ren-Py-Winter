# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# The game starts here.

label start:

    default male_character = "Sharma ji ka ladka"
    default female_character = "Rani"


    scene bg_city with dissolve


    show rani casual neutral at left
    with moveinleft
    with dissolve
    rani "what's your name?" (cb_name="rani")

    show yuvraj casual neutral at right
    with moveinright
    with dissolve

    

    # This ends the game.

    return