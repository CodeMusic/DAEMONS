#!/usr/bin/env python3
"""THE EUDAIMONIA SITE's pictures: a throwaway EUDAIMONIA photographed, page by page, for the book (the user,
2026-11-22: "do we have a guide or manual pdf for Eudaimonia ... yes, write them"). Built as THE COMPANION's are
(tools/companion_shots.py), so the book is taken again whenever the site changes.

    python3 tools/eudaimonia_shots.py                  say which pictures the book asks for and which are missing
    python3 tools/eudaimonia_shots.py --write          take every one again
    python3 tools/eudaimonia_shots.py --write --only board,lane      take only those

Then `python3 tools/manual.py --book eudaimonia --write` prints the book with them.

WHAT IT DOES
  1. Makes a THROWAWAY EUDAIMONIA's data in a temporary folder with docs/manual-eudaimonia/seed.ts: example tickets
     mirrored from a made-up Redmine by the site's own mirror, the lanes as agent accounts with daemons, a space of the
     site's own, a public one, a lane's working memory, and an admin whose password is a test one made there.
  2. Starts the site (eudaimonia/src/main.ts) on a free port with that folder, no replica, a Redmine that is nowhere
     (this machine's discard port, a key that is no key) and a test riddle for THE EASTER EGG: nothing of the real site,
     the real Redmine or roverbyteseer is read or written.
  3. Opens it in headless Google Chrome (Playwright) and, for each shot in shots.json, signs in if it says "signin",
     opens its "hash", runs its steps -- {"click": "exact text"}, {"wait": ms} -- and takes its "clip" (a CSS selector)
     or the window, at 2x, and trims the window's empty floor from under a short page. Every request the page makes anywhere but the throwaway site (and Google's fonts) is refused.
  4. Files each as docs/manual-eudaimonia/pictures/<name>.png and lists it in frames.json's "pictures", where
     tools/manual.py's {{pictures NAME}} finds it.

Needs: Node 22.18+ (Homebrew's node@22), EUDAIMONIA's node_modules (its `npm ci`), Playwright for Python, Google Chrome.
"""
import datetime, json, os, socket, subprocess, sys, tempfile, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EUD = os.path.join(ROOT, "eudaimonia")
BOOK = os.path.join(ROOT, "docs", "manual-eudaimonia")
SHOTS = os.path.join(BOOK, "shots.json")
FRAMES = os.path.join(BOOK, "frames.json")
PICS = os.path.join(BOOK, "pictures")
NODE = "/opt/homebrew/opt/node@22/bin"
FONTS = ("fonts.googleapis.com", "fonts.gstatic.com")


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def node_env(**more):
    env = dict(os.environ, PATH=NODE + ":" + os.environ.get("PATH", ""), PRAXIS_REPLICA="off",
               REDMINE_ENV=os.path.join(tempfile.gettempdir(), "no-redmine.env"), EUDAIMONIA_EGG="a-test-riddle")
    env.update(more)
    return env


def dead_end_redmine(tmp):
    """A Redmine that is nowhere: the discard port on this machine and a key that is no key, so the site draws what an
    admin sees with Redmine beside it (a waiting ticket's answers as buttons) and can never reach or write a real one.
    The tickets themselves come from the seeded PRAXIS, which the site prefers once it holds all three spaces."""
    path = os.path.join(tmp, "redmine.env")
    open(path, "w").write("REDMINE_URL=http://127.0.0.1:9\nREDMINE_KEY_PLAYGROUND=not-a-key\nREDMINE_KEY_USER=not-a-key\n")
    return path


def trim(path, margin=40):
    """A page shown alone fills the window, so a short one leaves the window's floor under it: cut it off, keeping a
    margin. The floor is the colour of the bottom row; the content ends at the last row that differs from it."""
    from PIL import Image, ImageChops
    im = Image.open(path).convert("RGB")
    floor = Image.new("RGB", (im.width, 1), im.getpixel((im.width // 2, im.height - 1)))
    for y in range(im.height - 1, 0, -1):
        diff = ImageChops.difference(im.crop((0, y, im.width, y + 1)), floor).getbbox()
        if diff:
            break
    end = min(im.height, y + margin)
    if end < im.height - margin:
        im.crop((0, 0, im.width, end)).save(path)


def start_site(tmp):
    data = os.path.join(tmp, "site")
    subprocess.run(["node", os.path.join(BOOK, "seed.ts"), data], env=node_env(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    port = free_port()
    log = open(os.path.join(tmp, "site.log"), "w")
    proc = subprocess.Popen(["node", "src/main.ts", "--port", str(port), "--data", data], cwd=EUD,
                            env=node_env(REDMINE_ENV=dead_end_redmine(tmp)), stdout=log, stderr=subprocess.STDOUT)
    url = "http://127.0.0.1:%d" % port
    for _ in range(60):
        try:
            urllib.request.urlopen(url + "/api/me", timeout=2).read()
            break
        except Exception:
            time.sleep(0.5)
    else:
        proc.terminate()
        raise SystemExit("eudaimonia_shots: the throwaway site did not start (%s)" % os.path.join(tmp, "site.log"))
    secret = open(os.path.join(data, ".test-admin")).read().strip()
    avatar = open(os.path.join(data, ".test-avatar")).read().strip()
    return proc, url, secret, int(avatar) if avatar else None


def take(url, secret, avatar, shots, view, only):
    from playwright.sync_api import sync_playwright
    host = url.split("//")[1]
    taken = {}
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        for name, sh in shots.items():
            if only and name not in only:
                continue
            w, h = sh.get("viewport", view)
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2)
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.split("/")[2] in (host,) + FONTS
                      or r.request.url.startswith("data:") else r.abort())
            pg = ctx.new_page()
            try:
                if sh.get("signin"):
                    # the throwaway admin, by its test password: from the page's own origin, as a browser signs in
                    pg.goto(url + "/", wait_until="networkidle")
                    pg.evaluate("""async ([pw, av]) => {
                        await fetch('/api/signin', {method: 'POST', headers: {'Content-Type': 'application/json'},
                                                    body: JSON.stringify({name: 'admin', password: pw})});
                        if (av) await fetch('/api/avatar', {method: 'POST', headers: {'Content-Type': 'application/json'},
                                                            body: JSON.stringify({avatar: av})}); }""", [secret, avatar])
                pg.goto(url + "/dashboard" + sh.get("hash", ""), wait_until="networkidle")   # E-67: "/" is the front door
                if sh.get("signin"):          # only a hash moved: load the page again, so it knows who is signed in
                    pg.reload(wait_until="networkidle")
                pg.wait_for_timeout(1200)
                for st in sh.get("steps", []):
                    if "click" in st:
                        pg.get_by_text(st["click"], exact=True).first.click(timeout=5000)
                        pg.wait_for_timeout(900)
                    elif "fill" in st:
                        pg.locator(st["fill"][0]).first.fill(st["fill"][1])
                        pg.wait_for_timeout(300)
                    elif "wait" in st:
                        pg.wait_for_timeout(st["wait"])
                pg.wait_for_timeout(800)
                out = os.path.join(PICS, name + ".png")
                if sh.get("clip"):
                    el = pg.locator(sh["clip"]).first
                    if sh.get("height"):       # the top of a tall element, as much as the book wants
                        box = el.bounding_box()
                        pg.screenshot(path=out, full_page=True, clip={"x": box["x"], "y": box["y"], "width": box["width"],
                                                                      "height": min(box["height"], sh["height"])})
                    else:
                        el.screenshot(path=out)
                else:
                    pg.screenshot(path=out)
                if sh.get("trim", True):
                    trim(out)
                taken[name] = sh.get("about", "")
                print("  took %s" % name)
            except Exception as e:
                print("  !! %s: %s" % (name, str(e).splitlines()[0][:160]))
            ctx.close()
        b.close()
    return taken


def main():
    args = sys.argv[1:]
    write = "--write" in args
    only = set(args[args.index("--only") + 1].split(",")) if "--only" in args else None
    spec = json.load(open(SHOTS, encoding="utf-8"))
    shots, view = spec["shots"], spec.get("viewport", [1100, 800])
    missing = [n for n in shots if not os.path.exists(os.path.join(PICS, n + ".png"))]
    print("  %d pictures asked for; %d not yet taken%s" % (len(shots), len(missing),
                                                         (": " + ", ".join(missing)) if missing else ""))
    if not write:
        return 0
    os.makedirs(PICS, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="eudaimonia-shots-") as tmp:
        proc, url, secret, avatar = start_site(tmp)
        try:
            taken = take(url, secret, avatar, shots, view, only)
        finally:
            proc.terminate()
            proc.wait(timeout=10)
    frames = json.load(open(FRAMES, encoding="utf-8")) if os.path.exists(FRAMES) else {
        "about": "THE EUDAIMONIA SITE's pictures: a throwaway EUDAIMONIA with example tickets, taken by "
                 "tools/eudaimonia_shots.py from shots.json", "frames": {}}
    pics = frames.setdefault("pictures", {})
    today = datetime.date.today().isoformat()
    for name, about in taken.items():
        pics[name] = {"from": "docs/manual-eudaimonia/pictures/%s.png" % name, "taken": today, "shows": about}
    for name in list(pics):                      # a shot no longer asked for is no longer listed
        if name not in shots:
            del pics[name]
    tmpf = FRAMES + ".tmp"
    open(tmpf, "w", encoding="utf-8").write(json.dumps(frames, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmpf, FRAMES)
    print("  %d taken; frames.json lists %d" % (len(taken), len(pics)))
    return 0 if not only or len(taken) == len(only) else 1


if __name__ == "__main__":
    sys.exit(main())
