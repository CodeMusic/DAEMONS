// C-487: the battle end's own song, as the app mixes it, in balance and leaning -- a sample for the user's ear
import { readFileSync, writeFileSync } from "node:fs";
const R = process.argv[2], OUT = process.argv[3];
const { heardAt, ringBeats, songOf } = await import(`${R}/server/src/damagotchi/ownsong.ts`);
const { mixWav, wavPcm } = await import(`${R}/app/sound/instrument.ts`);
const { balanceOf, leanPan } = await import(`${R}/server/src/psyche/lean.ts`);
const sounds = JSON.parse(readFileSync(`${R}/server/data/sounds/instruments.json`, "utf8"));
const species = Number(process.argv[4] ?? 4);
function twinkle(cs: number[], at: number, ms: number, out: any[]) {
  const k = cs.length; if (!k) return; const hop = k > 2 && k % 3 ? 3 : 1;
  for (let u = 0, j = 0; u < ms; u += 70, j++) out.push({ midi: cs[(j * hop) % k], at: at + u, ms: Math.min(126, ms - u), vel: 0.55 });
}
function song(parts: any[], shares: number[]) {
  const notes: any[] = []; let t0 = 0;
  parts.forEach((p, k) => {
    const beat = 60000 / p.bpm, share = shares[k]; let t = t0;
    heardAt(p, share).forEach((n: any) => { const ms = ringBeats(n.beats) * beat * 0.95;
      if (n.sure >= 1) notes.push({ midi: n.midi, at: t, ms, vel: 0.8 }); else twinkle(n.candidates, t, ms, notes); t += n.beats * beat; });
    t = t0; for (const [midi, beats] of p.bass) { notes.push({ midi, at: t, ms: beats * beat * 0.9, vel: 0.22 + 0.25 * share }); t += beats * beat; }
    t0 += p.notes.reduce((a: number, [, b]: number[]) => a + b, 0) * beat + 700;
  });
  return notes;
}
const parts = songOf(species);
const shares = parts.map((_: any, i: number) => (i < parts.length - 1 ? 1 : 0.8));
const marks = (n: number) => [...Array(7)].map((_, i) => i < n).concat(false), roots = (n: number) => [...Array(7)].map((_, i) => i < n);
const cases = [
  ["1-in-balance-CONTENT", "CONTENT", 3, 3],
  ["2-leaning-REASON-5-CONTENT", "CONTENT", 6, 1],
  ["3-leaning-REASON-5-CONTEXT", "CONTEXT", 6, 1],
  ["4-leaning-INSTINCT-2-CONTENT", "CONTENT", 2, 4],
] as const;
for (const [name, edition, m, r] of cases) {
  const ins = Object.entries(sounds).find(([, s]: any) => s.edition === edition)!;
  const [iname, meta]: any = ins;
  const pcm = wavPcm(new Uint8Array(readFileSync(`${R}/server/data/sounds/${meta.file ?? iname + ".wav"}`)));
  const pan = leanPan(balanceOf({ marks: marks(m), roots: roots(r), choice: "REASON" }), edition);
  writeFileSync(`${OUT}/${name}.wav`, mixWav(song(parts, shares), [], pcm, meta, 1, pan));
  console.log(name, iname, "pan", pan.toFixed(2), parts.map((p: any) => p.name).join(" > "));
}
