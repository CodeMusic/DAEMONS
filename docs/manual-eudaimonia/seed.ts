// THE EUDAIMONIA SITE's pictures (tools/eudaimonia_shots.py): a THROWAWAY EUDAIMONIA's data -- example tickets mirrored
// from a made-up Redmine by the site's own mirror, the lanes as agent accounts with daemons, a space of the site's own, a
// public one, and one lane's working memory. Nothing of the real site, the real Redmine or roverbyteseer is read.
//   node docs/manual-eudaimonia/seed.ts DIR       (Node 22.18+; DIR is emptied first; the admin's test password in DIR/.test-admin)
import { mkdirSync, writeFileSync, rmSync } from "node:fs";
import { join } from "node:path";
import { randomBytes } from "node:crypto";
import { DatabaseSync } from "node:sqlite";
const ROOT = join(import.meta.dirname, "..", "..");
const R = join(ROOT, "eudaimonia", "src") + "/";
const { px } = await import(R + "praxis.ts");
const { Mirror, MIRROR } = await import(R + "mirror.ts");
const { Spaces } = await import(R + "spaces.ts");
const { Minds } = await import(R + "mind.ts");
const { Accounts } = await import(R + "accounts.ts");
const { Avatars } = await import(R + "avatars.ts");

const DIR = process.argv[2];
rmSync(DIR, { recursive: true, force: true });
mkdirSync(DIR, { recursive: true });

// --- a made-up Redmine
const PROJECTS: Record<string, { id: number; name: string }> = {
  daemons: { id: 2, name: "DAEMONS" }, companion: { id: 3, name: "daemons-companion" }, eudaimonia: { id: 4, name: "daemons-eudaimonia" },
  embodied: { id: 5, name: "daemons-embodied" } };
// T-650: a ticket's way
const statuses = [{ name: "Backlog" }, { name: "Revolution Backlog" }, { name: "Cycle Backlog" }, { name: "Ready for Development" },
                  { name: "In progress" }, { name: "Code Review" }, { name: "Awaiting Feedback" }, { name: "Blocked" }, { name: "Deferred" },
                  { name: "Closed", is_closed: true }, { name: "Superseded", is_closed: true }];
let rid = 900;
type O = { lane?: string; tracker?: string; prio?: string; updated?: string; closed?: string; blocked?: string; order?: number;
           from?: string; desc?: string; notes?: [string, string, string][] };
const issues: any[] = [];
function issue(project: string, ticket: string, status: string, title: string, o: O = {}) {
  const id = rid++;
  issues.push({
    id, subject: title, description: o.desc ?? `**${title}** -- an example ticket on a test site.`, project: PROJECTS[project],
    tracker: { id: 1, name: o.tracker ?? "Job" }, status: { id: 1, name: status }, priority: { id: 2, name: o.prio ?? "Normal" },
    author: { id: 1, name: "Claude sessions" }, ...(o.lane ? { assigned_to: { id: 10, name: `Lane ${o.lane}` } } : {}),
    custom_fields: [{ id: 1, name: "Ticket", value: ticket }, { id: 3, name: "Order", value: o.order == null ? "" : String(o.order) },
                    { id: 9, name: "Blocked on", value: o.blocked ?? "" }, { id: 12, name: "State", value: "(empty)" },
                    { id: 8, name: "From", value: o.from ?? "the user, 2026-11-24" }],
    created_on: "2026-11-20T09:00:00Z", updated_on: o.updated ?? "2026-11-27T10:00:00Z", closed_on: o.closed ?? null,
    journals: (o.notes ?? []).map(([at, who, text], k) => ({ id: id * 10 + k, created_on: at, notes: text,
      user: who === "sessions" ? { id: 1, name: "Claude sessions" } : who === "user" ? { id: 5, name: "the user" } : { id: 10, name: `Lane ${who}` } })),
    relations: [],
  });
  return id;
}
const q = (question: string, ...choices: string[]) => `**Requesting Feedback From: @admin**\n${question}\n\nChoices:\n${choices.map((c) => `- ${c}`).join("\n")}`;

const t101 = issue("daemons", "T-101", "In progress", "Route 2's signposts, redrawn", { lane: "game", prio: "High", order: 1, updated: "2026-11-28T15:10:00Z",
  notes: [["2026-11-27T09:00:00Z", "game", "Claimed by lane-game on main."], ["2026-11-28T15:10:00Z", "game", "Four of the six drawn; the two by the river next."]] });
issue("daemons", "T-102", "Ready for Development", "A song for the lighthouse", { lane: "audio", order: 1 });
issue("daemons", "T-103", "Cycle Backlog", "The ferry's sprite, facing every way", { lane: "art", order: 1 });
issue("daemons", "T-106", "Ready for Development", "The harbour's fish stall, its prices in the game's money", { lane: "game", order: 2 });
const t104 = issue("daemons", "T-104", "Awaiting Feedback", "Which bell rings at dusk?", { updated: "2026-11-28T11:00:00Z",
  notes: [["2026-11-28T11:00:00Z", "story", q("The chapel's bell or the harbour's?", "The chapel's", "The harbour's", "Both, one after the other")]] });
const t105 = issue("daemons", "T-105", "Blocked", "The baker's three lines", { lane: "story", blocked: "T-104" });
issue("daemons", "T-99", "Closed", "The pier's lamps at night", { lane: "game", closed: "2026-11-27T18:00:00Z", updated: "2026-11-27T18:00:00Z" });
issue("daemons", "T-98", "Closed", "A sign read twice", { lane: "game", tracker: "Bug", closed: "2026-11-26T12:00:00Z", updated: "2026-11-26T12:00:00Z" });
issue("daemons", "T-97", "Closed", "The ferryman's coat in two colours", { lane: "art", closed: "2026-11-25T16:00:00Z", updated: "2026-11-25T16:00:00Z" });
issue("daemons", "T-109", "Awaiting Feedback", "The dusk song's key", { lane: "audio", updated: "2026-11-28T16:20:00Z",
  notes: [["2026-11-28T16:20:00Z", "audio", "**Requesting Feedback From: @lane-game**\nDoes the dusk song start on the last daylight step, or on the first dark one?"]] });
issue("daemons", "T-107", "Backlog", "A second verse for the ferry's song", { lane: "audio" });
issue("daemons", "T-108", "Revolution Backlog", "The island's school, its bell and its yard", { lane: "story" });
issue("daemons", "T-96", "Deferred", "A second ferry, at night", { lane: "game" });

issue("companion", "C-201", "In progress", "THE WEEK on the watch face", { lane: "app", prio: "High", order: 1, updated: "2026-11-28T14:00:00Z",
  notes: [["2026-11-28T08:30:00Z", "app", "Claimed by lane-app on main."]] });
issue("companion", "C-202", "Cycle Backlog", "A nightly backup of the hub, kept a week", { lane: "hub", order: 1 });
issue("companion", "C-203", "Ready for Development", "A goal's step ticked twice", { lane: "app", tracker: "Bug", prio: "Urgent", order: 2 });
issue("companion", "C-204", "Code Review", "The hub's page lists its devices", { lane: "hub", updated: "2026-11-28T12:00:00Z" });
issue("companion", "C-199", "Closed", "The den's light dims at night", { lane: "app", closed: "2026-11-28T10:00:00Z", updated: "2026-11-28T10:00:00Z" });
issue("companion", "C-200", "Closed", "A device asleep is marked so", { lane: "hub", tracker: "Bug", closed: "2026-11-27T09:00:00Z", updated: "2026-11-27T09:00:00Z" });

issue("eudaimonia", "E-31", "In progress", "THE SPACES print a board", { lane: "playground", updated: "2026-11-28T16:00:00Z" });
issue("eudaimonia", "E-32", "Backlog", "A space's colours from its town", { lane: "playground", order: 1 });
issue("eudaimonia", "E-33", "Awaiting Feedback", "How should THE DASHBOARD order the lanes?", { updated: "2026-11-28T09:30:00Z",
  notes: [["2026-11-28T09:30:00Z", "playground", q("By what they finished lately, or always the same order?", "What they finished lately", "Always the same order")]] });
issue("eudaimonia", "E-30", "Closed", "Sign in from away", { lane: "playground", closed: "2026-11-26T20:00:00Z", updated: "2026-11-26T20:00:00Z" });
issue("embodied", "B-11", "In progress", "The dog wags while it answers", { lane: "body", updated: "2026-11-28T13:00:00Z",
  notes: [["2026-11-28T13:00:00Z", "body", "The wag runs on the simulated body; the real one next."]] });
issue("embodied", "B-12", "Ready for Development", "A bow, shown by hand", { lane: "body", order: 1 });
issue("embodied", "B-10", "Closed", "STOP waits for nothing", { lane: "body", closed: "2026-11-26T15:00:00Z", updated: "2026-11-26T15:00:00Z" });
issues.find((i) => i.id === t105)!.relations = [{ id: 1, issue_id: t104, issue_to_id: t105, relation_type: "blocks" }];

const get = async (path: string) => {
  const u = new URL("http://redmine" + path);
  if (u.pathname === "/trackers.json") return { trackers: [{ name: "Job" }, { name: "Bug" }] };
  if (u.pathname === "/issue_statuses.json") return { issue_statuses: statuses };
  const one = /^\/issues\/(\d+)\.json$/.exec(u.pathname);
  if (one) return { issue: structuredClone(issues.find((i) => i.id === Number(one[1]))!) };
  if (u.pathname === "/issues.json") {
    const proj = PROJECTS[u.searchParams.get("project_id")!], offset = Number(u.searchParams.get("offset") ?? 0);
    const all = issues.filter((i) => proj && i.project.id === proj.id).sort((a, b) => a.updated_on.localeCompare(b.updated_on) || a.id - b.id)
      .map(({ journals: _j, relations: _r, ...rest }) => structuredClone(rest));
    return { issues: all.slice(offset, offset + 100), total_count: all.length };
  }
  throw new Error("no such path " + path);
};

const db = new DatabaseSync(join(DIR, "praxis.sqlite"));
const mirrorPx = new px.Praxis(db, { actor: MIRROR });
console.log("mirror:", JSON.stringify(await new Mirror(mirrorPx, get as any).run()));

// --- the site's own: a space of its own, a public one, and the game lane's working memory
const site = new px.Praxis(db, { actor: "eudaimonia" });
const spaces = new Spaces(site);
spaces.makeSpace("person:admin", { title: "The kitchen", prefix: "HOME" });
const h1 = spaces.make("person:admin", "HOME", { title: "Fix the cupboard's hinge", priority: "High", order: "1" });
spaces.make("person:admin", "HOME", { title: "Mop the floor", order: "2" });
const h3 = spaces.make("person:admin", "HOME", { title: "A shelf for the cookbooks", kind: "job", order: "3" });
spaces.change("person:admin", h1, { action: "state", state: "in-progress" });
spaces.change("person:admin", h1, { action: "note", text: "The screws are the wrong size; new ones on the list." });
spaces.change("person:admin", h3, { action: "state", state: "closed" });
spaces.makeSpace("person:admin", { title: "Recipes", prefix: "COOK", reach: "public" });
spaces.make("person:admin", "COOK", { title: "Bread, the slow way", order: "1" });
spaces.make("person:admin", "COOK", { title: "Soup for a cold night", order: "2" });
const minds = new Minds(site);
minds.hold("game", "T-101: four of Route 2's six signposts drawn", { about: "in-flight" });
minds.hold("game", "T-104's bell, for T-105's lines", { about: "waiting" });
minds.hold("game", "T-106, the fish stall", { about: "next" });

// --- the accounts: the admin's password changed, a person, and each lane an agent with its daemon
const accounts = new Accounts(join(DIR, "accounts.json"));
await accounts.open();
const admin = accounts.byName("admin")!;
const pass = randomBytes(9).toString("base64url");
await accounts.changePassword(admin, "admin", pass);
writeFileSync(join(DIR, ".test-admin"), pass + "\n", { mode: 0o600 });
const avatars = new Avatars(join(ROOT, "companion", "server", "data", "index_cards.json"), ROOT);
const pick = (n: string) => avatars.byName(n)?.id ?? null;
for (const [lane, d] of [["game", "CLUSTER"], ["story", "ECHO"], ["audio", "PING"], ["art", "PACKET"], ["app", "ROVERBYTE"],
                         ["hub", "KEEPER"], ["playground", "LOOKOUT"], ["body", "ROVERCUB"]] as const) {
  const sp = pick(d);
  if (sp == null) console.log("no daemon named", d);
  await accounts.make(admin, lane, "agent", false, sp);
}
// --- E-48: three lanes at work, one waiting, the rest offline
// (the site's presence.json as it keeps it; Presences itself saves two seconds late, after this script is gone)
const at = Date.now();
writeFileSync(join(DIR, "presence.json"), JSON.stringify(Object.fromEntries(
  ([["game", "working", 0], ["app", "working", 0], ["body", "working", 0], ["story", "waiting", 4], ["art", "ended", 70]] as const)
    .map(([lane, beat, ago]) => [lane, { ["example-" + lane]: { at: at - ago * 60_000, beat } }]))));
writeFileSync(join(DIR, ".test-avatar"), String(pick("GUARDIAN") ?? "") + "\n");   // the admin's, chosen by the shots tool
console.log("seeded", DIR);
