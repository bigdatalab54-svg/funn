from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("assets", exist_ok=True)

# Generate logo.png (200x200 badge logo)
logo = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
draw = ImageDraw.Draw(logo)

# Draw circle gradient/fill
draw.ellipse((10, 10, 190, 190), fill=(79, 70, 229, 255), outline=(139, 92, 246, 255), width=6)
draw.polygon([(100, 45), (155, 80), (100, 115), (45, 80)], fill=(255, 255, 255, 255)) # Cap top
draw.rectangle([(85, 115), (115, 145)], fill=(255, 255, 255, 255))
draw.ellipse((85, 135, 115, 155), fill=(255, 255, 255, 255))
logo.save("assets/logo.png")

# Generate background.jpg (1200x400 gradient backdrop)
bg = Image.new("RGB", (1200, 400), (15, 23, 42))
draw_bg = ImageDraw.Draw(bg)
for y in range(400):
    r = int(15 + (79 - 15) * (y / 400))
    g = int(23 + (70 - 23) * (y / 400))
    b = int(42 + (229 - 42) * (y / 400))
    draw_bg.line([(0, y), (1200, y)], fill=(r, g, b))
bg.save("assets/background.jpg")

print("Assets successfully generated!")
