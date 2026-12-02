# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg_city with fade

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show yuvraj casual neutral at right
    with moveinright 
    with dissolve
    # These display lines of dialogue.
    yuvraj "Hello, world! This is my first time using RenPy and it is quite scary cause I don't know how to write a good visual novel script." (cb_name = "yuvraj")
    #hide yuvraj casual neutral

    show rani casual neutral at left
    with moveinleft

    rani "Oh my god, Yuvi!! Will you shut the fuck up???" (cb_name = "rani")

    rani "Let me continue how to get started with RenPy." (cb_name = "rani")

    rani "Once you install it and run it, just add images and dialogues and what not like how I am speaking." (cb_name = "rani")

    yuvraj "I THINK I AM GONNA DIE!! RANI HELP ME!! I THINK I AM HAVING A PANIC ATTACK!!" (cb_name = "yuvraj")

    rani "Yuvraj i told you before and I won't say it again, I will kill you." (cb_name = "rani")

    # This ends the game.

    return
