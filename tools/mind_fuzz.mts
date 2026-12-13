// T-849: random minds for the game's C port of ONE MIND, run through the companion's own core (the TypeScript every
// platform shares) and printed as JSON for tools/mind_port.py, which writes them into the engine's test/mind/fuzz.h.
// Seeded, so the same seed always makes the same file. Slow drift is off (the game leaves it to the companion), and
// every event is one the game can tell: its own moments, or talk with shifts of its own.
//
//   cd companion/server && npx tsx ../../tools/mind_fuzz.mts COMPANION_SERVER SEED COUNT
const [server, seedArg, countArg] = process.argv.slice(2);
const core = await import(`${server}/src/psyche/mind/index.ts`);
const { DEFAULT_CONFIG, PUSHES, TICK, mindNew, mindPack, mindPush, mindRead, mindSettle, mindUnpack } = core;
const CFG = { ...DEFAULT_CONFIG, drift: false };
const AX = ["glad", "mad", "sad", "afraid", "companionship", "belonging", "engagement", "excitement"];
const TR = ["O", "C", "E", "A", "N"];
const KINDS = ["won", "lost", "faint", "heal", "follow-walk", "level", "massage", "box-day", "leader", "evolved", "released",
  "hof", "traded", "played", "remnant-unveiled", "interrupt", "whiteout-fainted", "new-map", "super-effective"];
const BLEND: Record<string, number> = { homesick: 1, "in awe": 2, hurt: 3 };
let seed = Number(seedArg);
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const ri = (a: number, b: number) => a + Math.floor(rnd() * (b - a + 1));
const MIN = 60000;
const cases = [];
for (let c = 0; c < Number(countArg); c++) {
  const species = Object.fromEntries(TR.map((t) => [t, ri(-10, 10)]));
  let now = ri(0, 1000) * MIN;
  const start = now;
  let m = mindNew(species, now);
  const steps = [];
  for (let s = 0; s < 10; s++) {
    now = Math.max(0, now + (rnd() < 0.1 ? -ri(1, 120) : ri(0, 300)) * MIN);   // now and then the clock goes back
    m = mindSettle(m, now, CFG);
    let event = null;
    if (rnd() < 0.7) {
      const at = now - (rnd() < 0.3 ? ri(0, 300) * MIN : 0);
      const flags: string[] = [];
      let shifts: Record<string, number>, e: any;
      if (rnd() < 0.5) {
        const kind = KINDS[ri(0, KINDS.length - 1)], row = PUSHES[kind];
        e = { kind, at, why: rnd() < 0.7 ? "x" : "" };
        shifts = row.shifts;
        if (row.together) flags.push("MIND_EV_TOGETHER");
        if (row.trauma) flags.push("MIND_EV_TRAUMA");
        if (row.novel) flags.push("MIND_EV_NOVEL");
      } else {
        shifts = {};
        for (const a of AX) if (rnd() < 0.3) shifts[a] = ri(-30, 30) / 10;
        e = { kind: "chat", at, shifts, why: rnd() < 0.7 ? "x" : "", resolved: rnd() < 0.15 };
        flags.push("MIND_EV_TOGETHER", "MIND_EV_TALK");
        if (e.resolved) flags.push("MIND_EV_RESOLVED");
      }
      if (e.why) flags.push("MIND_EV_WHY");
      m = mindPush(m, e, now, CFG);
      event = { at: at / 1000, shifts: AX.map((a) => Math.round((shifts[a] ?? 0) * 100)), flags };
    }
    const roundTrip = rnd() < 0.2;
    if (roundTrip) {
      const tick = Math.floor(now / TICK);
      m = mindUnpack(mindPack(m, now, tick, CFG, { beautyTop: 0, fillerBit0: 0 }), species, tick, now, CFG);
    }
    const st = mindRead(m, now, CFG);
    const k = (x: number) => Math.round(x * 1000);
    steps.push({ at: now / 1000, event, roundTrip,
      expect: [...AX.map((a) => k(st.mood[a])), ...TR.map((t) => st.nature[t] * 1000), k(st.restless), k(st.valence), k(st.arousal),
        (BLEND[st.blend ?? ""] ?? 0) * 1000, st.thought ? AX.indexOf(st.thought.axis) * 1000 : -1000] });
  }
  cases.push({ species: TR.map((t) => species[t]), start: start / 1000, steps });
}
process.stdout.write(JSON.stringify(cases));
