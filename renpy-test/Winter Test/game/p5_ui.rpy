# p5_ui.rpy -- put in game/ (next to screens.rpy). Needs the GL2 renderer.

init python:
    # Picks a random pre-drawn quad every 0.12s, like the pen's setInterval(animate, 120)
    def p5_shape(st, at, color):
        return "gui/p5/%s_%d.png" % (color, renpy.random.randint(0, 7)), 0.12

image p5_red  = DynamicDisplayable(p5_shape, color="red")
image p5_cyan = DynamicDisplayable(p5_shape, color="cyan")

# red layer + cyan layer on top. "add" is the closest blend to CSS "screen".
image p5_selector = Fixed(
    "p5_red",
    Transform("p5_cyan", blend="add"),
    xysize=(560, 100),
)

style p5_button is gui_button:
    xsize 560
    ysize 100
    background None
    hover_background "p5_selector"
    padding (70, 0, 0, 0)

style p5_button_text is gui_button_text:
    font gui.interface_text_font
    size 52
    italic True
    yalign 0.5
    idle_color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
