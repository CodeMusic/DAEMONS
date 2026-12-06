import os, sys
ROOT = os.path.expanduser("~/Projects/DAEMONS/.claude/worktrees/goal-loop-489a7a")
sys.path.insert(0, os.path.join(ROOT, "tools")); os.chdir(ROOT)
import gencolourbysong as g, gbafollower as f
from PIL import Image, ImageDraw
w = g.World()
forms = f.song_forms()
byconst = {"SPECIES_" + w.sp[k]["constant"].upper(): k for k in w.sp}
names = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else None
keys = sorted(forms, key=lambda s: int(byconst[s]))
if names: keys = [s for s in keys if w.sp[byconst[s]]["name"] in names]
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
keys = keys[start:start + 40]
S, C = 3, 32 * 3
cols = ["today", "0%", "50%", "100%"]
img = Image.new("RGB", (130 + 4 * (C + 6), 24 + len(keys) * (C + 6)), (24, 24, 28)); d = ImageDraw.Draw(img)
for c, t in enumerate(cols): d.text((130 + c * (C + 6), 6), t, fill=(220, 220, 220))
GBA = f.GBA
for r, sp in enumerate(keys):
    k = byconst[sp]; folder = forms[sp]; y = 22 + r * (C + 6)
    d.text((6, y + C // 2 - 6), w.sp[k]["name"], fill=(220, 220, 220))
    pal, t = g.ties(w, k, "A")
    fp = os.path.join(GBA, folder, "follower.png")
    if os.path.exists(fp):
        im = Image.open(fp)
    else:
        im = Image.open(os.path.join(GBA, folder, "icon.png")).crop((0, 0, 32, 32))
    im.info["transparency"] = 0
    im = im.convert("RGBA")
    bg = Image.new("RGBA", (32, 32), (60, 60, 66, 255)); bg.alpha_composite(im)
    img.paste(bg.convert("RGB").resize((C, C), Image.NEAREST), (130, y))
    grid = f.from_front(folder, pal)
    for c, s in enumerate((0, 128, 255)):
        sh = g.shown(w, k, "A", s)
        px = Image.new("RGB", (32, 32), (60, 60, 66))
        for yy in range(32):
            for xx in range(32):
                v = grid[yy][xx]
                if v: px.putpixel((xx, yy), sh[v])
        img.paste(px.resize((C, C), Image.NEAREST), (130 + (c + 1) * (C + 6), y))
out = os.path.join(ROOT, "gfx/drafts/t763/sheets/followers_%d.png" % (start // 40 + 1))
img.save(out); print(out, len(keys), len(forms))
