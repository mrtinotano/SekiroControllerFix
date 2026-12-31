"""Draws docs/banner.png (1280x720), used by the README and by Nexus Mods. Needs Pillow."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K = 2; W, H = 1280 * K, 720 * K
S = lambda *v: tuple(x * K for x in v)
img = Image.new("RGB", (W, H), "#121113"); d = ImageDraw.Draw(img)
glow = Image.new("RGB", (W, H), "#121113"); ImageDraw.Draw(glow).ellipse(S(400, 0, 880, 480), fill="#7d231c")
img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(110 * K)), .9); d = ImageDraw.Draw(img)
body = Image.new("L", (W, H), 0); b = ImageDraw.Draw(body)
b.rounded_rectangle(S(470, 130, 810, 300), 80 * K, fill=255)
for x, s in ((490, 1), (790, -1)):  # grips
    b.polygon([S(x - 45 * s, 200), S(x + 75 * s, 270), S(x + 20 * s, 385), S(x - 40 * s, 395), S(x - 72 * s, 345)], fill=255)
body = body.filter(ImageFilter.GaussianBlur(14 * K)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.2 * K))
img.paste("#ece6dc", (0, 0), body); d = ImageDraw.Draw(img)
dark, red = "#1b191c", "#b3392f"
c = lambda x, y, r, f: d.ellipse(S(x - r, y - r, x + r, y + r), fill=f)
c(545, 195, 30, dark); c(545, 195, 17, "#3a363c"); c(695, 268, 30, dark); c(695, 268, 17, "#3a363c")
d.rounded_rectangle(S(572, 258, 628, 276), 4 * K, fill=dark); d.rounded_rectangle(S(591, 239, 609, 295), 4 * K, fill=dark)
for x, y in ((740, 168), (740, 222), (713, 195), (767, 195)): c(x, y, 13, red)
c(640, 180, 14, red)
def text(y, s, size, fill, face="georgiab.ttf"):
    f = ImageFont.truetype(face, size * K); d.text((W / 2, y * K), s, font=f, fill=fill, anchor="mm")
text(500, "Sekiro Controller Fix", 84, "#ece6dc")
text(580, "No controller detected? One file, nothing to configure.", 32, "#b9b1a6", "georgia.ttf")
d.rectangle(S(560, 628, 720, 632), fill=red)
out = pathlib.Path(__file__).resolve().parent.parent / "docs/banner.png"
img.resize((1280, 720), Image.LANCZOS).save(out, optimize=True); print(out.name, out.stat().st_size)
