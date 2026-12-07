# Generates jittery red/cyan quads like the CodePen's animated <polygon>s.
# Run from the folder that contains gui/  ->  python make_selectors.py
import random, os
from PIL import Image, ImageDraw

W, H = 560, 100          # must match the button size in p5_ui.rpy
COUNT = 8                # variants per colour
SS = 4                   # supersampling for smooth edges
COLORS = {"red": (255, 0, 34, 255), "cyan": (28, 254, 255, 255)}

# Same maths as the pen (viewBox 100x50)
VW, VH = 100, 50
CX, CY = VW / 2, VH / 2
HPAD, VPAD = 20, 5       # "center padding" in the pen's settings
w, h = CX - HPAD, CY - VPAD

def quad():
    r = random.random
    return [
        (r() * w,            r() * h),
        (r() * w + CX + HPAD, r() * h),
        (r() * w + CX + HPAD, r() * h + CY + VPAD),
        (r() * w,            r() * h + CY + VPAD),
    ]

os.makedirs("gui/p5", exist_ok=True)
random.seed(5)
for name, rgba in COLORS.items():
    for i in range(COUNT):
        img = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
        pts = [(x * W * SS / VW, y * H * SS / VH) for x, y in quad()]
        ImageDraw.Draw(img).polygon(pts, fill=rgba)
        img = img.resize((W, H), Image.LANCZOS)
        img.save(f"gui/p5/{name}_{i}.png")
print("done")
