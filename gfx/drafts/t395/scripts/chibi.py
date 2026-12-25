"""T-395: chibi redraws of the five painted NEXUS residents, for the user to choose from. DRAFTS; nothing here writes
into the game.

    python3 gfx/drafts/t395/scripts/chibi.py gen fronts|backs [NAME ...]
    python3 gfx/drafts/t395/scripts/chibi.py reduce
    python3 gfx/drafts/t395/scripts/chibi.py sheet

Both arms are T-452's arm C (FLUX.2 klein 4B + the Limbicnation pixel-art LoRA, 512x512), each front drawn with the
resident's approved painting as its reference and each back with its own front as reference:
  A  the roster's look: a mid-grey body, reduced onto the type's colour ramp (9.4)
  B  the NEXUS's look: the painting's natural colours, reduced to one 16-colour palette (9.4's exception)
The paintings come from gfx/drafts/nexus/ (a sparse checkout needs them: git show HEAD:<path>); REFS names the folder.
"""
import json, os, sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, ROOT + "/tools")
OUT = ROOT + "/gfx/drafts/t395"
REFS = os.environ.get("T395_REFS", ROOT + "/gfx/drafts/nexus")
LORA = [["klein4b_pixelart_limbicnation.safetensors", 1.0]]
SEEDS = (7201, 7202)
KEY = (0, 200, 0)

#  painting, type, what it is, natural colours, what the back keeps
WHO = {
    "perihelion": ("round5/perihelion_8102", "ELECTRIC",
        "a wise tiger standing proudly on four legs, bold tiger stripes, a kind teacher's calm eyes, its long raised tail "
        "turning into a comet: a bright star at the tip with a streaming trail of light and little stars",
        "orange tiger fur with dark stripes, white muzzle and chest, glowing teal light on its legs and its comet tail",
        "tiger stripes down its back, the long comet tail with a bright star at the tip"),
    "lynx": ("round5/lynx_8101", "NORMAL",
        "a lynx point Siamese kitten sitting, very large upright ears with small dark tufts at the tips, soft tabby stripes "
        "on its forehead and cheeks, large round clear eyes, long whiskers, a fluffy pale chest, a ringed tail, no mask",
        "cream white fur, warm brown tabby stripes on its face, ears, paws and tail, bright blue eyes",
        "very large tufted ears, a ringed tail, a plain pale back"),
    "lyubov": ("round7/lyubov_full_9404", "FIRE",
        "a proud elegant lioness lying down with her head held high and her front paws crossed, no mane, small round ears, "
        "half closed noble eyes, a flowing folk art flower and leaf pattern painted along her side, a long tail curled round her",
        "golden yellow fur, a white muzzle, red and dark blue Russian folk flowers painted on her side",
        "the folk flower pattern on her back, the long tail curled round her, small round ears, no mane"),
    "multimal": ("round7/multimal_9201", "WATER",
        "a winged creature: one big feathered bird wing spread up from its shoulder, clearly seen above its back, with long "
        "separate feathers; it is many animals at once, a shadow with the long curved horns of an antelope, the body of a wolf "
        "standing on four legs and a bushy fox tail, gentle eyes, "
        "a small warm light glowing in its chest",
        "a deep dark blue shadowy body, brown horns, a pale tail tip, a warm golden light in its chest",
        "long curved horns, one large feathered wing, a big bushy tail"),
    "illumined": ("round7/illumined_9101_lit", "WATER",
        "a radiant long haired cat sitting, a thick fluffy ruff, fur that flows out into soft rays of light, a star shaped "
        "light glowing on its chest, a big plumed tail, large serene eyes",
        "white and cream fur with pale aqua and lavender shading, glowing aqua eyes, a pale golden light on its chest",
        "thick fluffy fur flowing out into soft rays of light, a big plumed tail"),
}
HEAD = "pixel art sprite, chibi, "
STYLE = ("cute chibi proportions, big head, large expressive eyes, clean black outline, simple bold shapes, soft shading, full "
         "body, centered, large in the frame, space on every side, on a plain flat bright green background, no shadow on the "
         "ground, no scenery, no frame, no text, game asset")
GREY = "mostly greyscale, a medium grey body with light grey highlights and dark grey shading, only small touches of colour"


def front_prompt(n, arm):
    _, _, what, natural, _ = WHO[n]
    return HEAD + "redraw the animal in the image as a single cute chibi game creature: %s, facing left in three-quarter view, %s, %s" % (
        what, GREY if arm == "A" else natural, STYLE)


def back_prompt(n, arm):
    return HEAD + ("turn this exact creature around: the same creature seen from directly behind, rear view, facing away from the "
        "viewer, the back of its head, no face and no eyes visible, %s, the same size, proportions and colours, the same pixel art "
        "style, black outline, full body, centered, on a plain flat bright green background, no shadow, game asset" % WHO[n][4])


def draw(out, prompt, seed, ref):
    if os.path.exists(out + ".png"):
        return
    import spriteforge as SF
    SF.run(dict(mode="t2i", out=os.path.relpath(out, ROOT), prompt=prompt, negative="", seed=seed, steps=None, cfg=None,
                sampler=None, scheduler=None, denoise=1.0, stop_at=None, size=(512, 512), model="klein4b", loras=LORA,
                references=[ref]))


def raw(n, arm, seed, view):
    return "%s/raw/%s_%s_%s_%d" % (OUT, n, arm, view, seed)


def gen(view, names):
    for n in names or WHO:
        for arm in "AB":
            for s in SEEDS:
                if view == "fronts":
                    draw(raw(n, arm, s, "front"), front_prompt(n, arm), s, "%s/%s.png" % (REFS, WHO[n][0]))
                else:
                    draw(raw(n, arm, s, "back"), back_prompt(n, arm), s, raw(n, arm, s, "front") + ".png")


# ---- reduction: 64x64, 16 colours -------------------------------------------------------------------------------
def cut(path):
    """The creature off its green ground: a flood from the border takes the key and its shadow, then enclosed key pixels and
    the green fringe go too. RGBA at the draft's own size."""
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    lean = a[..., 1] - np.maximum(a[..., 0], a[..., 2])      # teal and aqua lean to blue as much as green, so they stay
    lab, n = _label(lean > 70)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    size = np.bincount(lab.ravel())
    off = np.isin(lab, [k for k in range(1, n + 1) if k in border or size[k] > 150])
    for _ in range(4):      # the fringe, only where it touches ground already taken
        near = off.copy()
        near[1:] |= off[:-1]; near[:-1] |= off[1:]; near[:, 1:] |= off[:, :-1]; near[:, :-1] |= off[:, 1:]
        off |= near & (lean > 24)
    #  the largest piece and anything of size near it (loose stars stay, specks go)
    lab, n = _label(~off)
    size = np.bincount(lab.ravel())
    keep = np.isin(lab, [k for k in range(1, n + 1) if size[k] >= 400])
    spill = np.maximum(a[..., 0], a[..., 2])
    a[..., 1] = np.where(a[..., 1] > spill + 40, spill, a[..., 1])
    return Image.fromarray(np.dstack([a, keep * 255]).astype(np.uint8), "RGBA")


def _label(m):
    from scipy import ndimage
    return ndimage.label(m)


def shrink(im, size=62, floor=0):
    """To `size` px by cell vote, never by blurring: a cell a third of which is outline is outline; otherwise it is the mean
    of its other pixels."""
    a = np.asarray(im).astype(float)
    ys, xs = np.where(a[..., 3] > 127)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = max(a.shape[:2]) / size
    h, w = max(1, round(a.shape[0] / k)), max(1, round(a.shape[1] / k))
    out = np.zeros((64, 64, 4), np.uint8)
    oy, ox = 64 - h - floor, (64 - w) // 2
    for y in range(h):
        for x in range(w):
            c = a[int(y * k):max(int(y * k) + 1, int((y + 1) * k)), int(x * k):max(int(x * k) + 1, int((x + 1) * k))].reshape(-1, 4)
            on = c[c[:, 3] > 127]
            if len(on) * 2 < len(c):
                continue
            dark = on[:, :3].max(1) < 62
            px = on[dark] if dark.mean() >= .36 else on[~dark]
            out[oy + y, ox + x] = (*np.median(px[:, :3], 0).round().astype(int), 255)
    lab, n = _label(out[..., 3] > 0)          # stray specks go: a loose piece under 14 px says nothing at this size
    small = np.bincount(lab.ravel()) < 14
    out[small[lab]] = 0
    #  close the outline: every pixel on the silhouette's edge is outline, as the draft drew it
    on = np.pad(out[..., 3] > 0, 1)
    inner = on[:-2, 1:-1] & on[2:, 1:-1] & on[1:-1, :-2] & on[1:-1, 2:]
    out[(out[..., 3] > 0) & ~inner, :3] = (24, 22, 28)
    return Image.fromarray(out, "RGBA")


def write_pal(path, pal):
    pal = (list(pal) + [(0, 0, 0)] * 16)[:16]
    open(path, "w").write("JASC-PAL\r\n0100\r\n16\r\n" + "".join("%d %d %d\r\n" % tuple(int(v) for v in c) for c in pal))


def grey(im, t, gbs):
    """T-452's fold: a colour within 40 degrees of the type's own hue joins the body, so the type ramp carries it."""
    import colorsys
    a = np.asarray(im).astype(int).copy()
    th = colorsys.rgb_to_hsv(*[v / 255 for v in gbs["TYPE_COLOR"][t]])[0]
    for y, x in zip(*np.where((a[..., 3] > 127) & (a[..., :3].max(2) - a[..., :3].min(2) >= gbs["SAT_ACCENT"]))):
        r, g, b = a[y, x, :3]
        d = abs(colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[0] - th)
        if min(d, 1 - d) * 360 <= 40 and t != "NORMAL":
            a[y, x, :3] = (r * 299 + g * 587 + b * 114) // 1000
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def sprite_lib():
    src = open(ROOT + "/tools/gbasprite.py").read()
    g = {"__file__": ROOT + "/tools/gbasprite.py", "__name__": "gbs"}
    exec(compile(src[:src.index("pairs = renamed()")], "gbasprite.py", "exec"), g)
    return g


def natural(front, back):
    """One 15-colour palette for both views, by k-means in RGB seeded from a median cut, so small bright marks survive."""
    ims = [np.asarray(i) for i in (front, back) if i]
    px = np.concatenate([i[i[..., 3] > 127][:, :3] for i in ims]).astype(float)
    q = Image.fromarray(px.astype(np.uint8)[None]).quantize(colors=15, method=Image.MAXCOVERAGE, dither=Image.Dither.NONE)
    c = np.array(q.getpalette()[:45], float).reshape(-1, 3)
    for _ in range(12):
        near = ((px[:, None] - c[None]) ** 2).sum(2).argmin(1)
        c = np.array([px[near == k].mean(0) if (near == k).any() else c[k] for k in range(len(c))])
    c = c.round().astype(int)
    grids = []
    for i in ims:
        g = ((i[..., None, :3].astype(int) - c) ** 2).sum(3).argmin(2) + 1
        grids.append(np.where(i[..., 3] > 127, g, 0))
    return grids, [(205, 205, 172)] + [tuple(v) for v in c]


def reduce_all():
    gbs = sprite_lib()
    os.makedirs(OUT + "/reduced", exist_ok=True)
    for n in WHO:
        for arm in "AB":
            for s in SEEDS:
                f, b = raw(n, arm, s, "front") + ".png", raw(n, arm, s, "back") + ".png"
                if not os.path.exists(f):
                    continue
                views = [shrink(cut(p)) for p in (f, b) if os.path.exists(p)]
                key = "%s/reduced/%s_%s_%d" % (OUT, n, arm, s)
                if arm == "B":
                    grids, pal = natural(views[0], views[1] if len(views) > 1 else None)
                else:
                    grids, pal = [], None
                    for i, v in enumerate(views):
                        tmp = key + "_tmp.png"
                        grey(v, WHO[n][1], gbs).save(tmp)
                        g, p = gbs["place_rich"](tmp, gbs["TYPE_COLOR"][WHO[n][1]], shared=pal)
                        os.remove(tmp)
                        pal = pal or p
                        grids.append(np.array(g))
                pal = (list(pal) + [(0, 0, 0)] * 16)[:16]
                for g, view in zip(grids, ("front", "back")):
                    im = Image.fromarray(np.asarray(g).astype(np.uint8), "P")
                    im.putpalette([int(v) for c in pal for v in c] + [0] * 720)
                    im.save("%s_%s.png" % (key, view), transparency=0)
                    assert im.size == (64, 64) and np.asarray(im).max() < 16
                write_pal(key + ".pal", pal)


# ---- the sheet ------------------------------------------------------------------------------------------------------
PAPER, INK, GROUND = (236, 234, 226), (30, 30, 34), (205, 205, 172)


def art(path):
    im = Image.open(path)
    idx = np.asarray(im)
    a = np.array(im.convert("RGBA"))
    a[..., 3] = np.where(idx == 0, 0, 255)
    return Image.fromarray(a).crop((0, 0, 64, 64))


def battle(front, back):
    """240x160 at 1x: the foe's front on its ground, the lead's back behind the text box."""
    s = Image.new("RGBA", (240, 160), (248, 248, 232, 255))
    d = ImageDraw.Draw(s)
    d.ellipse((136, 62, 216, 78), fill=(196, 206, 150))
    d.ellipse((8, 100, 120, 120), fill=(196, 206, 150))
    s.alpha_composite(front, (144, 12))
    s.alpha_composite(back, (40, 48))
    d.rectangle((0, 112, 239, 159), fill=(40, 80, 104))
    d.rectangle((4, 116, 235, 155), outline=(232, 232, 232), width=2)
    return s


def sheet():
    """One page a daemon: the painting in the game, then each draft; front and back at 3x, and in battle at 1x."""
    font = lambda z: ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", z)
    os.makedirs(OUT + "/sheets", exist_ok=True)
    for n in WHO:
        cols = [("NOW: the painting", "%s/gfx/nexus/%s/" % (ROOT, n))]
        cols += [("%s%d: %s" % (arm, k + 1, "type colour" if arm == "A" else "natural colours"), "%s/reduced/%s_%s_%d_" % (OUT, n, arm, s))
                 for arm in "AB" for k, s in enumerate(SEEDS)]
        cols = [c for c in cols if os.path.exists(c[1] + "back.png")]
        sh = Image.new("RGB", (12 + len(cols) * 252, 640), PAPER)
        d = ImageDraw.Draw(sh)
        d.text((12, 8), "%s -- T-395 chibi DRAFTS, not in the game" % n.upper(), fill=INK, font=font(16))
        for i, (label, base) in enumerate(cols):
            x = 12 + i * 252
            f, b = art(base + "front.png"), art(base + "back.png")
            d.text((x, 34), label, fill=INK, font=font(14))
            for im, y in ((f, 56), (b, 256)):
                bg = Image.new("RGBA", (64, 64), GROUND + (255,))
                bg.alpha_composite(im)
                sh.paste(bg.convert("RGB").resize((192, 192), Image.NEAREST), (x + 24, y))
            sh.paste(battle(f, b).convert("RGB"), (x, 460))
        sh.save("%s/sheets/%s.png" % (OUT, n))
        print(n, [c[0] for c in cols])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["gen"]:
        gen(a[1], a[2:])
    elif a[:1] == ["reduce"]:
        reduce_all()
    elif a[:1] == ["sheet"]:
        sheet()
