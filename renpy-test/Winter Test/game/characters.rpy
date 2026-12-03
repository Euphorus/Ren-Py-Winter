#Characters go here. You can add more characters by copying the define line and changing the name and color.


define rani = Character("Rani", color="#E117E8", callback = name_callback, cb_name = "rani")
define yuvraj = Character("[male_character]", color="#D42D0D", callback=name_callback, cb_name = "yuvraj")

image rani casual neutral = At('rani_casual_neutral', sprite_highlight('rani'))
image yuvraj casual neutral = At('yuvraj_casual_neutral', sprite_highlight('yuvraj'))

