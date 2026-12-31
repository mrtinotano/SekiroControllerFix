"""Draws docs/banner.jpg (1280x720), used by the README, the website and Nexus Mods. Needs Pillow, numpy and scipy (Windows fonts)."""
import math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as blur, distance_transform_edt as edt, zoom

K = 2; W, H = 1280 * K, 720 * K
rng = np.random.default_rng(7)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32) / K
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
step = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
mix = lambda a, b, t: a + (b - a) * (t[..., None] if isinstance(t, np.ndarray) else t)

def noise(cx, cy, octaves=5, gain=.55):
    """Fractal noise, 0..1. cx, cy: size in pixels of the largest blobs."""
    out = np.zeros((H, W), np.float32); a = 1
    for _ in range(octaves):
        g = rng.random((int(720 / cy) + 4, int(1280 / cx) + 4)).astype(np.float32)
        out += a * zoom(g, (H / (g.shape[0] - 3), W / (g.shape[1] - 3)), order=3 if a > .3 else 1)[:H, :W]
        a *= gain; cx, cy = max(cx / 2, 1.5), max(cy / 2, 1.5)
    return (out - out.min()) / (out.max() - out.min())

def draw(fn):
    im = Image.new("L", (W, H)); fn(ImageDraw.Draw(im)); return np.asarray(im, np.float32) / 255

# Night, mist and the glow of a fire below the frame
mist = noise(520, 170)
img = mix(rgb("#080d13"), rgb("#22313c"), np.exp(-((Y - 330) / 260) ** 2) * (.25 + .75 * mist))
img += rgb("#b8461a") * (np.exp(-(((X - 640) / 620) ** 2 + ((Y - 790) / 210) ** 2)) * (.3 + .7 * noise(360, 140)) * .95)[..., None]

# Sparks
e = np.zeros((H, W), np.float32)
for _ in range(120):
    y = 725 - rng.gamma(1.4, 150); x = rng.normal(640, 400); s = rng.uniform(.5, 1.8); l = rng.uniform(1, 7); t = rng.uniform(-2.2, -.9)
    x0, x1, y0, y1 = (int(np.clip(q * K, 0, lim)) for q, lim in ((x - 14, W), (x + 14, W), (y - 14, H), (y + 14, H)))
    if x1 <= x0 or y1 <= y0: continue
    dx, dy = X[y0:y1, x0:x1] - x, Y[y0:y1, x0:x1] - y; p = np.clip(dx * math.cos(t) + dy * math.sin(t), -l, l)
    e[y0:y1, x0:x1] += np.exp(-((dx - p * math.cos(t)) ** 2 + (dy - p * math.sin(t)) ** 2) / s ** 2) * rng.uniform(.4, 1.1)
img += rgb("#ffb35c") * e[..., None] + rgb("#ff5a12") * (blur(e, 5 * K) * 2.2)[..., None]

# Title: worn metal letters with blade cuts
def line(s, y, size, x0, x1, face="pala.ttf"):
    """Text whose letters fill x0..x1; returns its mask and the edges of each letter."""
    f = ImageFont.truetype(face, size * K); w = [f.getbbox(ch) for ch in s]; ink = [q[2] - q[0] for q in w]
    gap = ((x1 - x0) * K - sum(ink)) / (len(s) - 1); im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); x = x0 * K; at = []
    for ch, q, i in zip(s, w, ink):
        if ch != " ": d.text((x - q[0], y * K), ch, font=f, fill=255, anchor="ls")
        at.append((x / K, (x + i) / K)); x += i + gap
    return np.asarray(im, np.float32) / 255, at
def slash(d, p0, p1, bow, w):
    """A thin blade-shaped cut."""
    n = 30; dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    pt = lambda t, k: ((p0[0] + dx * t + nx * (bow * 4 * t * (1 - t) + k)) * K, (p0[1] + dy * t + ny * (bow * 4 * t * (1 - t) + k)) * K)
    d.polygon([pt(i / n, 0) for i in range(n + 1)] + [pt(i / n, w * math.sin(math.pi * i / n)) for i in range(n, -1, -1)], fill=255)
def metal(img, m, cols, rust, depth):
    dist = edt(m > .5); h = blur(np.sqrt(np.clip(dist / (depth * K), 0, 1)) * depth * K * .8, .7 * K); gy, gx = np.gradient(h)
    l = np.clip((.5 * gx * 1.1 + .8 * gy * 1.1 + .8) / np.sqrt((gx ** 2 + gy ** 2) * 1.21 + 1) / math.sqrt(1.53), 0, 1)
    col = mix(rgb(cols[0]), rgb(cols[1]), step(.3, .75, noise(70, 45, 6))) * (.86 + .28 * noise(6, 10, 3))[..., None]
    spots = step(.63, .74, noise(46, 34, 6) + .1 * step(5, 0, dist / K)) * rust
    col = mix(col, mix(rgb("#8a4a22"), rgb("#2e1a12"), step(.35, .75, noise(12, 12, 4))), spots)
    shadow = blur(np.roll(m, (5 * K, 3 * K), (0, 1)), 4 * K) * .95 + blur(m, 9 * K) * .5
    img = mix(img, np.zeros(3), np.clip(shadow, 0, 1))
    return mix(img, np.clip(col * (.38 + .82 * l)[..., None] + (l ** 18 * .22)[..., None], 0, 1), m)
B = 392  # baseline of the big line
big, at = line("SEKIRO", B, 262, 140, 1140)
def cuts(d):
    (s0, s1), (k0, k1), (o0, o1) = at[0], at[2], at[5]
    slash(d, (s0 - 8, B - 56), (s1 + 12, B - 112), 16, 6.5); slash(d, (k0 - 14, B - 54), (k1 + 6, B - 144), 20, 6); slash(d, (o0 - 12, B - 92), (o0 + 92, B - 170), -14, 6.5)
small, _ = line("CONTROLLER FIX", B + 92, 88, 143, 1137)
img = metal(img, big * (1 - draw(cuts)), ("#f1ede4", "#aebbc2"), .95, 7); img = metal(img, small, ("#d9a94e", "#a9762c"), .55, 3.4)

img = np.clip(img + (rng.random((H, W, 1)) - .5) * .02, 0, 1)
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "docs/banner.jpg"
Image.fromarray((img * 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS).save(out, quality=90, optimize=True); print(out.name, out.stat().st_size)
