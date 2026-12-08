#!/usr/bin/env node
// The smoke test a ROM release waits on (T-643): each edition boots, reaches its title, starts a new game, saves it in
// the game, and opens that save again. No model, no save of anyone's: the game it plays is the one it starts.
//
//   node tools/smoketest.mjs                  both editions, engineGba's build
//   node tools/smoketest.mjs content          one of them
//   node tools/smoketest.mjs --shots DIR      a screenshot at each step (and always one where it failed, in DIR or /tmp)
//
// mGBA's core, as the playground runs it: this starts ../daemons-eudaimonia's playground on a port of its own, opens it
// in a Google Chrome with no window and a profile of its own, and plays by pressing buttons. What it checks it reads
// from the game's memory, at the addresses in engineGba's .elf, so it looks at what the game is doing, never at pixels.
// It needs Node 22, Google Chrome and the network (the core comes from EmulatorJS's CDN). Exit 0: both passed.
import { spawn, execFileSync } from "node:child_process";
import { existsSync, mkdtempSync, realpathSync, rmSync, writeFileSync, mkdirSync } from "node:fs";
import { createServer } from "node:net";
import { homedir, tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const GBA = join(ROOT, "engineGba");
const PLAYGROUND = [join(ROOT, "eudaimonia"), join(homedir(), "Projects/daemons-eudaimonia")].find((d) => existsSync(join(d, "server/playground.py")));
const CHROME = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"].find(existsSync);
const ELF = { content: "daemonsContent.elf", context: "daemonsContext.elf" };
const SAVE_ROW = 4;                          // src/start_menu.c: STARTMENU_SAVE
const BTN = { B: 0, SELECT: 2, START: 3, UP: 4, DOWN: 5, LEFT: 6, RIGHT: 7, A: 8 };

const args = process.argv.slice(2);
const at = args.indexOf("--shots"), shots = at >= 0 ? args.splice(at, 2)[1] : null;
const editions = args.length ? args : ["content", "context"];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const die = (why) => { console.error("smoketest: " + why); process.exit(2); };
for (const e of editions) if (!ELF[e]) die(`no edition ${e}: content or context`);
if (!PLAYGROUND) die("the playground isn't here (../daemons-eudaimonia)");
if (!CHROME) die("Google Chrome isn't here");
if (typeof WebSocket === "undefined") die("Node 22 or newer");

const freePort = () => new Promise((res) => { const s = createServer().listen(0, "127.0.0.1", () => { const { port } = s.address(); s.close(() => res(port)); }); });

function symbols(edition) {
  const want = ["gMain", "gSaveBlock1Ptr", "gSaveBlock2Ptr", "sLockFieldControls", "sStartMenuCursorPos", "sStartMenuOrder",
    "CB1_Overworld", "CB2_Overworld", "CB2_TitleScreenRun", "Task_StartMenuHandleInput", "gTasks"];
  const out = execFileSync("arm-none-eabi-nm", [join(GBA, ELF[edition])], { encoding: "utf8", maxBuffer: 1 << 28 });
  const s = {};
  for (const m of out.matchAll(/^([0-9a-f]{8}) \w (\S+)$/gm)) if (want.includes(m[2])) s[m[2]] = parseInt(m[1], 16);
  for (const w of want) if (!(w in s)) throw new Error(`${ELF[edition]} has no ${w}`);
  return s;
}

// ---- Chrome, over its DevTools socket --------------------------------------------------------------------------------
async function chrome() {
  const profile = mkdtempSync(join(tmpdir(), "daemons-smoke-")), port = await freePort();
  const p = spawn(CHROME, ["--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, "--no-first-run",
    "--mute-audio", "--autoplay-policy=no-user-gesture-required", "--disable-background-timer-throttling",
    "--disable-renderer-backgrounding", "--window-size=900,700", "about:blank"], { stdio: "ignore" });
  const gone = async () => { p.kill("SIGKILL"); await sleep(500); rmSync(profile, { recursive: true, force: true, maxRetries: 5 }); };
  let target;
  for (let i = 0; i < 120 && !target; i++) {
    await sleep(250);
    try { target = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === "page"); } catch { /* not up yet */ }
  }
  if (!target) { await gone(); throw new Error("Chrome did not start"); }
  const ws = new WebSocket(target.webSocketDebuggerUrl), waiting = new Map(); let id = 0;
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = () => j(new Error("Chrome's socket")); });
  ws.onmessage = (m) => { const d = JSON.parse(m.data), w = waiting.get(d.id); if (w) { waiting.delete(d.id); d.error ? w.j(new Error(d.error.message)) : w.r(d.result); } };
  const send = (method, params = {}) => new Promise((r, j) => { waiting.set(++id, { r, j }); ws.send(JSON.stringify({ id, method, params })); });
  await send("Page.enable");
  return {
    gone, send,
    async js(expression) {
      const r = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
      if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
      return r.result.value;
    },
    async shot(file) { writeFileSync(file, Buffer.from((await send("Page.captureScreenshot", { format: "png" })).data, "base64")); },
  };
}

// ---- one edition ------------------------------------------------------------------------------------------------------
async function play(edition, url) {
  const sym = symbols(edition), br = await chrome(), began = Date.now();
  const say = (t) => console.log(`  ${edition}: ${t} (${((Date.now() - began) / 1000).toFixed(0)} s)`);
  let step = 0, doing = "starting";
  const dir = shots || join(tmpdir(), "daemons-smoke");
  const shot = async (name, always) => { if (!shots && !always) return; mkdirSync(dir, { recursive: true }); const f = join(dir, `${edition}-${++step}-${name}.png`); await br.shot(f); return f; };
  const until = async (what, secs, test) => {
    doing = what;
    for (const end = Date.now() + secs * 1000; Date.now() < end; await sleep(150)) { const v = await test(); if (v) return v; }
    throw new Error(`never ${what}`);
  };
  const hit = async (b) => {
    await br.js(`EJS_emulator.gameManager.simulateInput(0,${BTN[b]},1)`); await sleep(110);
    await br.js(`EJS_emulator.gameManager.simulateInput(0,${BTN[b]},0)`); await sleep(140);
  };
  // the game's memory: EWRAM where THE WIRE's host finds it (site/wire.js), IWRAM the 256 KB after it
  const see = () => br.js(`(() => { const M = window.EJS_emulator && EJS_emulator.gameManager && EJS_emulator.gameManager.Module; if (!M) return null;
    const H = M.HEAPU8, S = ${JSON.stringify(sym)}, w = (o) => (H[o] | H[o+1] << 8 | H[o+2] << 16 | H[o+3] << 24) >>> 0;
    if (window.__ew === undefined) { const f = window.__find(H); for (const e of f) { const c = w(e + 0x40000 + (S.gMain - 0x03000000) + 4); if ((c >>> 24) === 8) { window.__ew = e; break; } } }
    if (window.__ew === undefined) return null;
    const a = (v) => v >>> 24 === 2 ? window.__ew + v - 0x02000000 : window.__ew + 0x40000 + v - 0x03000000;
    const sb1 = w(a(S.gSaveBlock1Ptr)), sb2 = w(a(S.gSaveBlock2Ptr)), ok = (p) => p >>> 24 === 2;
    let menu = false; for (let t = 0; t < 16; t++) { const o = a(S.gTasks) + t * 40; if (H[o + 4] && (w(o) & ~1) >>> 0 === S.Task_StartMenuHandleInput) menu = true; }
    return { cb1: (w(a(S.gMain)) & ~1) >>> 0, cb2: (w(a(S.gMain) + 4) & ~1) >>> 0, locked: H[a(S.sLockFieldControls)], menu,
      row: H[a(S.sStartMenuOrder) + H[a(S.sStartMenuCursorPos)]],
      where: ok(sb1) ? Array.from(H.slice(a(sb1), a(sb1) + 6)).join(",") : "", name: ok(sb2) ? Array.from(H.slice(a(sb2), a(sb2) + 8)).join(",") : "" }; })()`);
  const walking = (s) => s && s.cb1 === sym.CB1_Overworld && s.cb2 === sym.CB2_Overworld && !s.locked;
  const open = async (save) => {
    await br.send("Page.navigate", { url }); await sleep(1500);
    await until("opened the playground", 60, () => br.js(`document.readyState === "complete" && !!document.getElementById("cartfile")`).catch(() => false));
    await br.js(`document.querySelector('input[name=edition][value=${edition}]').click()`);
    // E-46: the playground sends no game, so this build is chosen in the page, as a player chooses their own file
    const { root } = await br.send("DOM.getDocument"), { nodeId } = await br.send("DOM.querySelector", { nodeId: root.nodeId, selector: "#cartfile" });
    await br.send("DOM.setFileInputFiles", { nodeId, files: [realpathSync(join(GBA, ELF[edition].replace(".elf", ".gba")))] });
    await until("took this build as its cart", 60, () => br.js(`!document.getElementById("play").disabled`));
    await br.js(`(async () => { if (!globalThis.__find) { const t = await (await fetch("wire.js")).text(); const m = t.match(/function findEwram[\\s\\S]*?\\n  }\\n/)[0];
      globalThis.__find = new Function("const EWRAM=0x02000000,EWRAM_SIZE=0x40000,GAME_HEAP=0x1C000,BLOCK=16,BLOCK_MAGIC=0xA3A3;const u32=(b,o)=>(b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24))>>>0;" + m + ";return findEwram")(); } delete window.__ew; })()`);
    if (save) await br.js(`(async () => { const i = document.getElementById("savefile"), b = Uint8Array.from(atob("${save}"), (c) => c.charCodeAt(0)), d = new DataTransfer(); d.items.add(new File([b], "smoke.sav")); i.files = d.files; i.dispatchEvent(new Event("change", { bubbles: true })); await new Promise((r) => setTimeout(r, 500)); })()`);
    await br.js(`document.getElementById("play").click()`);
    if (!save) return;
    await sleep(800);
  };
  const started = () => until("started the game", 120, async () => {
    await br.js(`(() => { const d = document.getElementById("kept"); if (d && d.open) document.getElementById("${"kept-new"}").click(); })()`);
    return see().catch(() => null);
  });
  try {
    await open();
    await started(); say("boots");
    await until("reached the title", 90, async () => { const s = await see(); if (s && s.cb2 === sym.CB2_TitleScreenRun) return s; await hit("START"); });
    await shot("title"); say("its title");
    let n = 0;
    await until("started a new game", 240, async () => { const s = await see(); if (walking(s)) return s; await hit(n++ % 9 === 8 ? "START" : "A"); if (n % 60 === 0) await shot("opening"); });
    await sleep(1500);
    doing = "opened the menu";
    await until(doing, 40, async () => { const s = await see(); if (s.menu) return s; await hit(walking(s) ? "START" : "B"); await sleep(400); });
    const before = await see();
    if (before.name.startsWith("255") || before.name.startsWith("0,0,0")) throw new Error("the new game's player has no name");
    await shot("new-game"); say("a new game, in the world");
    await until("reached SAVE in the menu", 30, async () => { const s = await see(); if (s.row === SAVE_ROW) return s; await hit("DOWN"); });
    await hit("A");
    const saved = await until("saved", 60, async () => {
      const b64 = await br.js(`(() => { const b = EJS_emulator.gameManager.getSaveFile(); if (!b) return null; let t = ""; for (let i = 0; i < b.length; i += 8192) t += String.fromCharCode(...b.subarray(i, i + 8192)); return btoa(t); })()`);
      const b = b64 && Buffer.from(b64, "base64");
      let sectors = 0; if (b) for (let o = 0; o + 0x1000 <= Math.min(b.length, 28 * 0x1000); o += 0x1000) if (b.readUInt32LE(o + 0xFF8) === 0x08012025) sectors++;
      const s = await see();
      if (sectors >= 14 && walking(s)) return b64;
      if (!walking(s)) await hit("A"); await sleep(250);
    });
    await shot("saved"); say("saved in the game");
    await open(saved);
    await started(); n = 0;
    const after = await until("opened its save", 150, async () => { const s = await see(); if (walking(s)) return s; await hit(n++ % 2 ? "START" : "A"); });
    if (after.where !== before.where || after.name !== before.name) throw new Error(`the save opened elsewhere: ${before.name} at ${before.where}, then ${after.name} at ${after.where}`);
    await shot("reloaded"); say("its save opened where it was left");
    return true;
  } catch (e) {
    console.error(`  ${edition}: FAILED -- ${e.message} (while: ${doing}); ${await shot("failed", true).catch(() => "no picture")}`);
    console.error("  " + JSON.stringify(await see().catch(() => null)));
    return false;
  } finally { await br.gone(); }
}

const port = await freePort();
const server = spawn("python3", [join(PLAYGROUND, "server/playground.py"), "--port", String(port), "--no-companion", "--no-inplay"], { cwd: PLAYGROUND, stdio: "ignore" });
let ok = true;
try {
  const url = `http://localhost:${port}/`;
  let up = false;
  for (let i = 0; i < 80 && !up; i++) { await sleep(250); up = await fetch(url).then((r) => r.ok, () => false); }
  if (!up) throw new Error("the playground did not start");
  for (const e of editions) ok = (await play(e, url)) && ok;
} catch (e) { console.error("smoketest: " + e.message); ok = false; } finally { server.kill(); }
// E-54: the result left for EUDAIMONIA's THE TESTS -- both editions', since one alone is not the suite
if (editions.length === Object.keys(ELF).length) try {
  const dir = join(homedir(), ".daemons/tests"), sha = execFileSync("git", ["-C", GBA, "rev-parse", "--short=9", "HEAD"], { encoding: "utf8" }).trim();
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, "rom-smoke.json"), JSON.stringify({ suite: "the ROM smoke test", title: "THE GAME", repo: "pokefirered-daemons",
    tier: "every release", ok, at: new Date().toISOString(), subject: `the build at ${sha}`, tickets: ["T-643"] }));
} catch (e) { console.error("smoketest: its result was not kept: " + e.message); }
console.log(ok ? "smoketest: passed" : "smoketest: FAILED");
process.exit(ok ? 0 : 1);
