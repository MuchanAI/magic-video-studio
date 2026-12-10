#!/usr/bin/env python3
"""Style catalog samples 09/10/11 — procedural PIL animation, free tools only.
09 stop-motion (clay-like blob hopping, stepped 10 poses/sec)
10 collage (torn paper / tape / stamp, jitter layers)
11 pixel (160x90 pixel grid, nearest-neighbour upscale)
All 1280x720, 12s, 30fps. Labels on screen for first 3 seconds.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.expanduser(os.environ.get("STYLE_OUT", "./style-samples"))
TMP = "/tmp/style-catalog-frames"
os.makedirs(TMP, exist_ok=True)
W, H, FPS, DUR = 1280, 720, 30, 12
N = FPS * DUR
# Fonts: try the common system fonts first, then fall back to any .ttf you point to.
# Set the FONT_B / FONT_R environment variables if your fonts live elsewhere.
import glob
def _pick(bold):
    env = os.environ.get("FONT_B" if bold else "FONT_R")
    if env and os.path.exists(env):
        return env
    for pat in ("/usr/share/fonts/**/NotoSansCJKsc-Bold.ttf" if bold else "/usr/share/fonts/**/NotoSansCJKsc-Regular.ttf",
                "/usr/share/fonts/**/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/**/DejaVuSans.ttf"):
        hits = sorted(glob.glob(pat, recursive=True))
        if hits:
            return hits[0]
    raise SystemExit("No font found. Install a CJK font or set FONT_B / FONT_R.")
FONT_B = _pick(True)
FONT_R = _pick(False)

def font(size, bold=True):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)

def label_chip(img, text, frame):
    """Label visible first 3 seconds (frames 0-89)."""
    if frame >= 90:
        return img
    d = ImageDraw.Draw(img, "RGBA")
    f = font(44)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x0, y0 = 36, 32
    d.rounded_rectangle([x0, y0, x0 + tw + 48, y0 + th + 30], radius=18,
                        fill=(255, 255, 255, 235), outline=(60, 40, 20, 255), width=3)
    d.text((x0 + 24, y0 + 13), text, font=f, fill=(60, 40, 20, 255))
    return img

def save_seq(name, frames):
    d = os.path.join(TMP, name)
    os.makedirs(d, exist_ok=True)
    for i, fr in enumerate(frames):
        fr.save(os.path.join(d, f"f{i:04d}.png"))
    return d

# ---------------------------------------------------------------- 09 stop-motion
def wood_bg():
    img = Image.new("RGB", (W, H), (198, 155, 106))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        r = int(205 - 55 * t); g = int(164 - 48 * t); b = int(112 - 30 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    rnd = random.Random(7)
    # plank seams + grain
    for py in (180, 360, 540):
        d.line([(0, py), (W, py)], fill=(120, 88, 55), width=4)
        for _ in range(40):
            x = rnd.randint(0, W - 120); yy = py + rnd.randint(-70, 70)
            d.line([(x, yy), (x + rnd.randint(40, 120), yy + rnd.randint(-2, 2))],
                   fill=(150, 112, 70), width=2)
    # soft vignette
    vig = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(vig)
    dv.ellipse([-220, -160, W + 220, H + 160], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180))
    dark = Image.new("RGB", (W, H), (90, 60, 35))
    img = Image.composite(img, dark, vig)
    return img

def clay_blob(size, body=(232, 131, 58), belly=(245, 178, 110)):
    """A lumpy clay character on transparent layer, ~size px tall."""
    s = size
    layer = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = s, s
    rnd = random.Random(11)
    # lumpy body: cluster of overlapping circles
    for dx, dy, r in [(-0.28, 0.05, 0.52), (0.28, 0.05, 0.52), (0, -0.22, 0.55),
                      (-0.15, 0.28, 0.45), (0.15, 0.28, 0.45), (0, 0.05, 0.62)]:
        d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                   cx + dx * s + r * s, cy + dy * s + r * s], fill=body + (255,))
    # fingerprint-ish speckles
    for _ in range(60):
        a = rnd.uniform(0, 6.283); rr = rnd.uniform(0, 0.55) * s
        x = cx + math.cos(a) * rr; y = cy + math.sin(a) * rr * 0.9
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(200, 100, 40, 90))
    # belly patch
    d.ellipse([cx - 0.34 * s, cy + 0.08 * s, cx + 0.34 * s, cy + 0.62 * s],
              fill=belly + (255,))
    # eyes
    for ex in (-0.22, 0.22):
        d.ellipse([cx + ex * s - 0.11 * s, cy - 0.28 * s,
                   cx + ex * s + 0.11 * s, cy - 0.06 * s], fill=(255, 255, 255, 255))
        d.ellipse([cx + ex * s - 0.05 * s, cy - 0.20 * s,
                   cx + ex * s + 0.05 * s, cy - 0.10 * s], fill=(40, 25, 15, 255))
    # smile
    d.arc([cx - 0.2 * s, cy - 0.02 * s, cx + 0.2 * s, cy + 0.28 * s],
          start=15, end=165, fill=(90, 45, 20, 255), width=6)
    # blush
    for bx in (-0.42, 0.42):
        d.ellipse([cx + bx * s - 0.09 * s, cy - 0.02 * s,
                   cx + bx * s + 0.09 * s, cy + 0.12 * s], fill=(235, 120, 90, 160))
    # little clay feet
    for fx in (-0.28, 0.28):
        d.ellipse([cx + fx * s - 0.16 * s, cy + 0.55 * s,
                   cx + fx * s + 0.16 * s, cy + 0.78 * s], fill=(210, 105, 45, 255))
    return layer

def clay_ball(r, color):
    layer = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([4, 4, 4 + 2 * r, 4 + 2 * r], fill=color + (255,))
    d.ellipse([4 + r // 3, 4 + r // 4, 4 + r, 4 + r], fill=(255, 255, 255, 70))
    return layer

def gen_stop_motion():
    bg = wood_bg()
    blob = clay_blob(150)
    ball1 = clay_ball(34, (90, 160, 110))
    ball2 = clay_ball(26, (220, 90, 90))
    frames = []
    for i in range(N):
        pose = i // 3                      # 10 poses/sec -> stepped feel
        rnd = random.Random(1000 + pose)   # jitter stable within a pose
        t = i / FPS
        # travel left -> right, hop cycle ~0.6s (6 poses)
        prog = (t / DUR)
        x = 120 + prog * (W - 320)
        cyc = (pose % 6) / 6.0             # 0..1 within hop
        hop_h = math.sin(cyc * math.pi) * 130
        y_base = 520
        y = y_base - hop_h
        squash = 1.0
        if cyc < 0.15:                     # landing squash
            squash = 0.86 + 0.14 * (cyc / 0.15)
        elif cyc > 0.6:                    # mid-air stretch
            squash = 1.0 + 0.10 * math.sin((cyc - 0.6) / 0.4 * math.pi)
        jx = rnd.uniform(-2, 2); jy = rnd.uniform(-1.5, 1.5)
        rot = rnd.uniform(-2.5, 2.5)
        fr = bg.copy()
        # shadow (shrinks as hop rises)
        sh = ImageDraw.Draw(fr, "RGBA")
        sh_w = 150 - hop_h * 0.45
        sh.ellipse([x - sh_w / 2, y_base + 78, x + sh_w / 2, y_base + 104],
                   fill=(60, 35, 15, 110))
        # static props
        fr.paste(ball1, (950, 560), ball1)
        fr.paste(ball2, (180, 585), ball2)
        # character with squash/stretch + rotation
        bw, bh = blob.size
        ch = blob.resize((int(bw * (2 - squash) * 0.5 + bw * 0.5), int(bh * squash)),
                         Image.LANCZOS) if False else blob
        ch = blob.rotate(rot, resample=Image.BICUBIC, expand=False)
        cw, chh = ch.size
        scale_y = squash
        ch2 = ch.resize((int(cw * (1 + (1 - squash) * 0.6)), int(chh * scale_y)),
                        Image.LANCZOS)
        fr.paste(ch2, (int(x + jx - ch2.size[0] / 2), int(y + jy - ch2.size[1] / 2 + 40)),
                 ch2)
        # hop dust puff on landing poses
        if pose % 6 == 0:
            d2 = ImageDraw.Draw(fr, "RGBA")
            for k in range(5):
                px = x + rnd.uniform(-40, 40); py = y_base + 80 + rnd.uniform(-6, 6)
                d2.ellipse([px - 5, py - 4, px + 5, py + 4], fill=(255, 240, 210, 90))
        fr = label_chip(fr, "09 定格 stop-motion", i)
        frames.append(fr.convert("RGB"))
    return frames

# ---------------------------------------------------------------- 10 collage
def torn_rect(w, h, color, seed, jag=14):
    """Rectangle with jagged torn edges, transparent bg."""
    rnd = random.Random(seed)
    layer = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pts = []
    step = 26
    for x in range(20, w + 20, step):      # top
        pts.append((x, 20 + rnd.uniform(-jag, jag)))
    for y in range(20, h + 20, step):      # right
        pts.append((w + 20 + rnd.uniform(-jag, jag), y))
    for x in range(w + 20, 20, -step):     # bottom
        pts.append((x, h + 20 + rnd.uniform(-jag, jag)))
    for y in range(h + 20, 20, -step):     # left
        pts.append((20 + rnd.uniform(-jag, jag), y))
    d.polygon(pts, fill=color + (255,))
    # white torn edge highlight
    d.line(pts + [pts[0]], fill=(255, 255, 255, 120), width=2)
    return layer

def tape_strip(w, h, seed):
    rnd = random.Random(seed)
    layer = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle([10, 10, 10 + w, 10 + h], fill=(235, 220, 160, 150))
    for x in range(10, 10 + w, 8):
        d.line([(x, 10), (x, 10 + h)], fill=(255, 255, 255, 40), width=1)
    return layer

def stamp_mark(text, seed):
    layer = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(seed)
    d.ellipse([10, 10, 250, 250], outline=(200, 60, 50, 220), width=6)
    d.ellipse([28, 28, 232, 232], outline=(200, 60, 50, 200), width=3)
    f = font(64)
    d.text((130, 118), text, font=f, fill=(200, 60, 50, 220), anchor="mm")
    # grunge speckles
    for _ in range(120):
        x = rnd.randint(10, 250); y = rnd.randint(10, 250)
        d.ellipse([x, y, x + 3, y + 3], fill=(242, 234, 216, 255))
    return layer

def gen_collage():
    # paper background
    bg = Image.new("RGB", (W, H), (242, 234, 216))
    d = ImageDraw.Draw(bg)
    rnd = random.Random(5)
    for _ in range(2500):
        x = rnd.randint(0, W - 1); y = rnd.randint(0, H - 1)
        d.point((x, y), fill=(225, 212, 185))
    sky = torn_rect(1280, 330, (168, 205, 225), 21)
    hill = torn_rect(1280, 260, (140, 175, 120), 22)
    sun = torn_rect(190, 190, (240, 170, 60), 23, jag=10)
    photo = torn_rect(420, 300, (250, 248, 240), 24, jag=8)
    # photo inner: simple cut-out mountain + bird
    pd = ImageDraw.Draw(photo)
    pd.polygon([(60, 260), (200, 90), (340, 260)], fill=(90, 120, 150, 255))
    pd.polygon([(180, 260), (300, 140), (400, 260)], fill=(70, 95, 125, 255))
    pd.ellipse([300, 50, 350, 100], fill=(240, 170, 60, 255))
    bird = Image.new("RGBA", (120, 60), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bird)
    bd.arc([5, 10, 60, 55], start=200, end=340, fill=(40, 40, 40, 255), width=6)
    bd.arc([60, 10, 115, 55], start=200, end=340, fill=(40, 40, 40, 255), width=6)
    tape1 = tape_strip(150, 44, 31)
    tape2 = tape_strip(150, 44, 32)
    stamp = stamp_mark("拼贴", 33)
    scrap1 = torn_rect(200, 90, (225, 120, 110), 34, jag=10)
    scrap2 = torn_rect(150, 120, (120, 150, 190), 35, jag=10)
    layers = [  # (image, base_x, base_y, base_rot, amp)
        (sky, -20, -10, 0, 1.5),
        (hill, -20, 430, 0, 2.0),
        (sun, 950, 90, 0, 2.5),
        (photo, 110, 180, -2, 2.0),
        (bird, 700, 150, 0, 4.0),
        (tape1, 180, 165, -12, 1.0),
        (tape2, 380, 460, 8, 1.0),
        (scrap1, 700, 480, 6, 3.0),
        (scrap2, 880, 420, -8, 3.0),
        (stamp, 980, 430, 12, 1.0),
    ]
    frames = []
    for i in range(N):
        step = i // 6                      # jitter changes every 6 frames
        rnd = random.Random(500 + step)
        fr = bg.copy()
        for img, bx, by, brot, amp in layers:
            ox = rnd.uniform(-amp, amp); oy = rnd.uniform(-amp, amp)
            rot = brot + rnd.uniform(-0.6, 0.6)
            li = img.rotate(rot, resample=Image.BICUBIC, expand=True)
            fr.paste(li, (int(bx + ox), int(by + oy)), li)
        fr = label_chip(fr, "10 拼贴 collage", i)
        frames.append(fr.convert("RGB"))
    return frames

# ---------------------------------------------------------------- 11 pixel
def gen_pixel():
    LW, LH = 160, 90
    SCALE = 8
    frames = []
    # palette
    SKY = [(70, 130, 200), (110, 165, 220), (150, 195, 235)]
    GROUND = (90, 160, 90); GROUND_D = (70, 135, 70)
    SUN = (250, 210, 60)
    # pixel character sprite 16x24, two walk frames (legs differ)
    def sprite(leg):
        s = [[None] * 16 for _ in range(24)]
        skin = (255, 200, 150); hair = (90, 60, 40); shirt = (220, 80, 60)
        pants = (60, 90, 180); shoe = (50, 40, 30)
        for x in range(5, 11):
            for y in range(0, 4):
                s[y][x] = hair
        for x in range(4, 12):
            for y in range(4, 9):
                s[y][x] = skin
        s[5][5] = (30, 30, 30); s[5][10] = (30, 30, 30)  # eyes
        for x in range(3, 13):
            for y in range(9, 16):
                s[y][x] = shirt
        # arms
        for y in range(10, 15):
            s[y][2] = skin; s[y][13] = skin
        # legs: frame A left fwd, frame B right fwd
        if leg == 0:
            for y in range(16, 21):
                s[y][5] = pants; s[y][10] = pants
            for y in range(21, 24):
                s[y][4] = shoe; s[y][10] = shoe
        else:
            for y in range(16, 21):
                s[y][5] = pants; s[y][10] = pants
            for y in range(21, 24):
                s[y][5] = shoe; s[y][11] = shoe
        return s
    spr = [sprite(0), sprite(1)]
    for i in range(N):
        t = i / FPS
        low = Image.new("RGB", (LW, LH), SKY[0])
        d = ImageDraw.Draw(low)
        for band, c in enumerate(SKY):
            d.rectangle([0, band * 22, LW, (band + 1) * 22], fill=c)
        # pixel sun + clouds
        d.rectangle([128, 8, 143, 23], fill=SUN)
        d.rectangle([130, 6, 141, 25], fill=SUN)
        for cx, cy in [(30, 14), (90, 26)]:
            d.rectangle([cx, cy, cx + 18, cy + 4], fill=(255, 255, 255))
            d.rectangle([cx + 4, cy - 3, cx + 14, cy + 7], fill=(255, 255, 255))
        # ground
        d.rectangle([0, 66, LW, LH], fill=GROUND)
        rnd = random.Random(9)
        for _ in range(60):
            x = rnd.randint(0, LW - 1); y = rnd.randint(68, LH - 1)
            d.point((x, y), fill=GROUND_D)
        # pixel flowers
        for fx in (20, 55, 140):
            d.rectangle([fx, 60, fx + 1, 65], fill=(60, 130, 60))
            d.point((fx, 58), fill=(255, 120, 160))
            d.point((fx + 1, 59), fill=(255, 120, 160))
        # tiny pixel house
        d.rectangle([118, 48, 145, 66], fill=(200, 150, 90))
        d.polygon([(116, 48), (131, 36), (147, 48)], fill=(180, 70, 60))
        d.rectangle([128, 56, 134, 66], fill=(80, 50, 30))
        # walking character: crosses screen, wraps
        speed = 14  # px/sec in low-res
        cx = int((t * speed) % (LW + 40)) - 20
        leg = (i // 6) % 2                 # 5 steps/sec
        bob = 0 if leg == 0 else -1
        sp = spr[leg]
        for yy in range(24):
            for xx in range(16):
                c = sp[yy][xx]
                if c:
                    px, py = cx + xx, 42 + yy + bob
                    if 0 <= px < LW and 0 <= py < LH:
                        d.point((px, py), fill=c)
        big = low.resize((W, H), Image.NEAREST)
        # pixelated label (render text, then pixelate the chip region)
        big = label_chip(big, "11 像素风 pixel", i)
        if i < 90:
            region = big.crop((36, 32, 36 + 470, 32 + 100))
            region = region.resize((58, 12), Image.BOX).resize((470, 100), Image.NEAREST)
            big.paste(region, (36, 32))
        frames.append(big.convert("RGB"))
    return frames

# ---------------------------------------------------------------- main
import subprocess, sys

def encode(name, frames, fps=30):
    seq = save_seq(name, frames)
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps),
                    "-i", os.path.join(seq, "f%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-movflags", "+faststart", out], check=True)
    return out

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "09"):
        print("rendering 09 stop-motion ...", flush=True)
        p = encode("09-stop-motion", gen_stop_motion())
        print(" ->", p, flush=True)
    if which in ("all", "10"):
        print("rendering 10 collage ...", flush=True)
        p = encode("10-collage", gen_collage())
        print(" ->", p, flush=True)
    if which in ("all", "11"):
        print("rendering 11 pixel ...", flush=True)
        p = encode("11-pixel", gen_pixel())
        print(" ->", p, flush=True)
    print("done")
