# DAEVO's people and ratings in THE VAULT's backup (C-863)

A short design. The user chose the approach and the line on 2027-01-01.

## Why

THE VAULT backs up what is on PRAXIS: every HOME and SHARED space, sealed (`server/src/backup.ts`). DAEVO keeps the
household's named people and every rating in plain hub tables (`daevo_people`, `daevo_ratings`), which the backup never
sees. A hub restored from the recovery code would come back with no people and no ratings.

## Goal, and what is not the goal

- **Goal**: after a restore, the household's people and every rating they ever gave are there, with the same ids.
- **Not**: backing up pairings or anything that rebuilds itself. TVs pair again, each phone says again who it is, and
  the sofa, who is watching and the library start empty (the library is rescanned). The user's line.
- **Would be a failure**: a key of any kind in the backup; a second copy of the people that can drift from the first;
  a change to what DAEVO's routes answer.

## Approaches

1. **Move them onto PRAXIS (chosen).** People and ratings become items in a HOME space. One truth. The backup, the
   weekly proof and a restore cover them with no new vault code. Cost: two storage classes rewritten, today's rows
   moved once, and the space syncs to paired phones as every HOME space does.
2. **Keep the tables and mirror them** into a space. Less rewriting, but two copies that can drift, and the proof would
   only show that the copy came back.
3. **A sealed dump of its own** at the vault. New vault and restore code, outside the weekly proof.

## The design

- **One HOME space**, title DAEVO, made the first time it is needed, by the hub only (the pattern of
  `lifemanagement/practice.ts` `ensureSpace`). It has a form of its own so the hub finds it again.
- **A person is an item**: its name, when it was added, and the id DAEVO already uses (`p` and twelve hex digits), kept
  as a field so every rating and every route keeps the id it has. A removed person stays, marked gone, as today: its
  ratings are nobody else's.
- **A rating is an item**: the member's id, the title, the step (-3 to 3), when, and which daemon asked. Never edited,
  never deleted: every one is kept, as today.
- **`People` and `Taste` keep their methods and what they return and throw.** `server/src/daevo/http.ts` and the app do
  not change. The rules stay where they are: twelve people at most, a name cleaned and unique, a rating only from a
  known member.
- **What stays in tables**: which phone says it is which person (`daevo_people_keys`), who is watching, the TVs, the
  sofa, the library. None of it is backed up.
- **Today's rows move once.** When the hub starts and the old tables hold rows, each becomes an item in one step that
  happens whole or not at all, the counts are checked, and only then are the two old tables dropped. A hub with no rows
  just drops them.
- **A space that arrives by sync or restore is read as it is.** If two items claim one person id, the earlier one is
  the person; a rating naming nobody known is kept and shown to nobody.

## Tests that prove it

- The existing people, taste and DAEVO route tests pass unchanged.
- Rows in the old tables become items, with the same ids, names, order and history; the tables are gone; running it
  again changes nothing.
- A round trip through the backup's own test harness: people and ratings made, backed up, restored into a new database,
  and read back the same. The TVs, the sofa and who is watching are empty there.
- A removed person's ratings survive the move and the restore.

## Left to the builder

- The names of the form and its fields, and whether a person's id is also the item's key.
- How the phone's list of spaces treats this one. My call, unless the app has no way to do it: it is not listed there,
  since nothing on the phone edits it.
- How `ratings()` and `history()` read at a household's scale (thousands of items, not millions).

## My calls, to check

- Ids stay as they are, so nothing already rated is orphaned.
- The old tables are dropped after the move, not kept beside the space.
- The link between a phone and a person is not backed up, because it hangs on a pairing key that a restore does not
  bring back.
