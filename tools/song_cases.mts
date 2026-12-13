// T-831, SONGS OF THE MIND part B (docs/superpowers/plans/2026-12-13-songs-of-the-mind-game.md, Task 1): cases for the
// game's C port of the song's style and performance, run through the companion's own songstyle.ts (part A) and printed
// as JSON for tools/mind_port.py, which writes them into the engine's test/mind/song_cases.h. Seeded, so the same seed
// always makes the same file. Moods are in quarter points, as a game mind's MIND_FX values round to.
//
//   cd companion/server && npx tsx ../../tools/song_cases.mts COMPANION_SERVER SEED COUNT
const [server, seedArg, countArg] = process.argv.slice(2);
const { styleOf, performanceOf } = await import(`${server}/src/psyche/songstyle.ts`);
const AX = ["glad", "mad", "sad", "afraid", "companionship", "belonging", "engagement", "excitement"];
const TR = ["O", "C", "E", "A", "N"];
const BACKING = ["held", "drone", "broken", "pulse", "walk"];
let seed = Number(seedArg);
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const ri = (a: number, b: number) => a + Math.floor(rnd() * (b - a + 1));
// fixed natures first: all zeros, each trait at each end, the design's two examples
const natures: number[][] = [[0, 0, 0, 0, 0]];
for (let t = 0; t < 5; t++) for (const v of [-9, 9]) { const n = [0, 0, 0, 0, 0]; n[t] = v; natures.push(n); }
natures.push([-4, 9, 0, 0, 0], [9, 0, 0, 5, 0], [0, -10, 0, 0, 10], [0, 10, 0, 0, -10], [3, 3, 3, 3, 3], [-3, 3, -3, 3, -3]);
const cases = [];
for (let c = 0; c < Number(countArg); c++) {
  const n = c < natures.length ? natures[c] : TR.map(() => ri(-10, 10));
  const nature = Object.fromEntries(TR.map((t, i) => [t, n[i]]));
  const calm = c % 7 === 0;
  const mood = AX.map(() => ri(-40, 40)), base = AX.map(() => ri(-10, 10)), restless = ri(0, 40);   // quarters; base whole
  const st = calm ? null : { mood: Object.fromEntries(AX.map((a, i) => [a, mood[i] / 4])), base: Object.fromEntries(AX.map((a, i) => [a, base[i]])), restless: restless / 4 };
  const style = styleOf(nature), p = performanceOf(st, style);
  cases.push({ nature: n, calm, mood, base, restless,
               expect: [style.voices, BACKING.indexOf(style.backing), Math.round(p.tempo * 100), Math.round(p.level * 100), Math.round(p.length * 100)] });
}
console.log(JSON.stringify(cases));
