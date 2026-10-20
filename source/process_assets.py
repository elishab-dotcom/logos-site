from PIL import Image, ImageOps, ImageFilter
import numpy as np, os
SRC = "/mnt/user-data/uploads/michael website"
OUT = "/home/claude/logos/site/assets/img"
os.makedirs(OUT, exist_ok=True)

# ---------- Logo: white bg -> alpha, split into parts ----------
im = Image.open(f"{SRC}/Elegant Interlocked LD Agency Logo.png").convert("RGB")
a = np.asarray(im).astype(np.int16)
mn = a.min(axis=2)  # min channel; white -> 255
alpha = np.clip((252 - mn.astype(np.float64)) * 255.0 / (252.0 - 60.0), 0, 255)
alpha[alpha < 14] = 0
alpha = alpha.astype(np.uint8)
# recolor: keep the exact brand colors (anti-aliased edge keeps mixing via alpha)
rgb = a.astype(np.uint8)
# classify blue vs black pixels: blue where b - r > 40
blue_mask = (a[:,:,2] - a[:,:,0]) > 40
dark = np.zeros_like(rgb); dark[:] = (26, 28, 32)
blue = np.zeros_like(rgb); blue[:] = (49, 103, 170)
rgb_clean = np.where(blue_mask[:,:,None], blue, dark)
logo = Image.fromarray(np.dstack([rgb_clean, alpha]), "RGBA")

def bbox_of(img):
    return img.getbbox()

H, W = alpha.shape
# find horizontal bands with content
rows = (alpha > 20).sum(axis=1)
bands=[]; inb=False
for y,v in enumerate(rows):
    if v>0 and not inb: start=y; inb=True
    if v==0 and inb: bands.append((start,y)); inb=False
if inb: bands.append((start,H))
# merge bands separated by small gaps (noise within the monogram)
merged=[]
for b in bands:
    if merged and b[0]-merged[-1][1] < 30: merged[-1]=(merged[-1][0], b[1])
    else: merged.append(b)
bands=[b for b in merged if b[1]-b[0] > 8]
print("bands", bands)
# Expect 3 bands: monogram, LOGOS, DIGITAL AGENCY
mono_b, word_b, tag_b = bands[0], bands[1], bands[2]
def crop_band(b):
    part = logo.crop((0, b[0], W, b[1]))
    return part.crop(part.getbbox())
mono = crop_band(mono_b); word = crop_band(word_b); tag = crop_band(tag_b)
print("mono", mono.size, "word", word.size, "tag", tag.size)

def white_version(img):
    arr = np.asarray(img).copy()
    isblue = (arr[:,:,2].astype(int) - arr[:,:,0].astype(int)) > 40
    arr[~isblue, :3] = (255,255,255)
    arr[isblue, :3] = (157,187,227)   # blue-soft on navy
    return Image.fromarray(arr, "RGBA")

def compose_stacked(mono, word, tag, gap1=34, gap2=26):
    w = max(mono.width, word.width, tag.width)
    h = mono.height + gap1 + word.height + gap2 + tag.height
    c = Image.new("RGBA", (w, h), (0,0,0,0))
    c.paste(mono, ((w-mono.width)//2, 0), mono)
    c.paste(word, ((w-word.width)//2, mono.height+gap1), word)
    c.paste(tag, ((w-tag.width)//2, mono.height+gap1+word.height+gap2), tag)
    return c

def compose_lockup(mono, word, tag, gap=40, gap2=18):
    # monogram left, LOGOS over DIGITAL AGENCY on the right, text block scaled so its height ~ 78% of monogram
    text_h = word.height + gap2 + tag.height
    target = int(mono.height * 0.80)
    s = target / text_h
    word2 = word.resize((int(word.width*s), int(word.height*s)), Image.LANCZOS)
    tag2 = tag.resize((int(tag.width*s), int(tag.height*s)), Image.LANCZOS)
    g2 = int(gap2*s)
    tw = max(word2.width, tag2.width)
    th = word2.height + g2 + tag2.height
    w = mono.width + gap + tw
    h = max(mono.height, th)
    c = Image.new("RGBA", (w, h), (0,0,0,0))
    c.paste(mono, (0, (h-mono.height)//2), mono)
    ty = (h-th)//2
    # left-align text block
    c.paste(word2, (mono.width+gap, ty), word2)
    c.paste(tag2, (mono.width+gap, ty+word2.height+g2), tag2)
    return c

stacked = compose_stacked(mono, word, tag)
lockup = compose_lockup(mono, word, tag)
for name, img in [("logo-stacked", stacked), ("logo-lockup", lockup), ("logo-mark", mono), ("logo-word", word)]:
    img.save(f"{OUT}/{name}-dark.png", optimize=True)
    white_version(img).save(f"{OUT}/{name}-light.png", optimize=True)
    print(name, img.size)

# lockup at sensible web sizes (2x for retina): header shows ~ 44px tall -> export 2x = 88px tall
def export_scaled(img, name, height):
    s = height / img.height
    im2 = img.resize((round(img.width*s), height), Image.LANCZOS)
    im2.save(f"{OUT}/{name}.png", optimize=True)
    return im2.size
print("lockup-dark@2x", export_scaled(lockup, "logo-lockup-dark@2x", 96))
print("lockup-light@2x", export_scaled(white_version(lockup), "logo-lockup-light@2x", 96))
print("stacked-light@2x", export_scaled(white_version(stacked), "logo-stacked-light@2x", 260))
print("stacked-dark@2x", export_scaled(stacked, "logo-stacked-dark@2x", 260))
print("mark@2x", export_scaled(mono, "logo-mark-dark@2x", 160))

# favicons from the monogram on white rounded square
def favicon(size, pad_ratio=0.14, bg=(255,255,255,255), radius_ratio=0.2):
    c = Image.new("RGBA", (size,size), (0,0,0,0))
    # rounded bg
    mask = Image.new("L", (size,size), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(mask); d.rounded_rectangle((0,0,size-1,size-1), radius=int(size*radius_ratio), fill=255)
    bgim = Image.new("RGBA", (size,size), bg)
    c.paste(bgim, (0,0), mask)
    inner = int(size*(1-2*pad_ratio))
    s = min(inner/mono.width, inner/mono.height)
    m = mono.resize((max(1,int(mono.width*s)), max(1,int(mono.height*s))), Image.LANCZOS)
    c.paste(m, ((size-m.width)//2, (size-m.height)//2), m)
    return c
favicon(512).save(f"{OUT}/icon-512.png", optimize=True)
favicon(192).save(f"{OUT}/icon-192.png", optimize=True)
favicon(180, radius_ratio=0).save(f"{OUT}/apple-touch-icon.png", optimize=True)
favicon(32, pad_ratio=0.08).save(f"{OUT}/favicon-32.png", optimize=True)
fav = favicon(64, pad_ratio=0.08)
fav.save(f"{OUT}/favicon.ico", sizes=[(16,16),(32,32),(48,48)])

# ---------- Headshot ----------
ph = Image.open(f"{SRC}/Michael Lopez.jpg").convert("RGB")
print("photo", ph.size)
# portrait crop 4:5 centered on the face/upper body
w,h = ph.size
target_ratio = 4/5
cw = w; chh = int(cw/target_ratio)
if chh > h: chh = h; cw = int(chh*target_ratio)
left = (w-cw)//2; top = max(0, int(h*0.02))
if top+chh > h: top = h-chh
crop = ph.crop((left, top, left+cw, top+chh))
for width in (480, 800, 1200):
    s = width/crop.width
    crop.resize((width, int(crop.height*s)), Image.LANCZOS).save(f"{OUT}/michael-lopez-{width}.webp", "WEBP", quality=84, method=6)
# square crop for small uses
sq = min(w,h); sl=(w-sq)//2; st=int(h*0.0)
square = ph.crop((sl, st, sl+sq, st+sq))
square.resize((400,400), Image.LANCZOS).save(f"{OUT}/michael-lopez-square-400.webp","WEBP",quality=84,method=6)
print("done")
