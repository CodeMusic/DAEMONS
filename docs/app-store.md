# The daemon apps on the App Store

The daemon apps plan's stage 8.1 (`docs/superpowers/plans/2026-12-14-daemon-apps-suite.md`), which grows DAEBOOK's plan 7.3
to every app. The store pages are drafted here, and so is what Apple's rules ask of them. **Every word is DRAFT** until
the user approves it. Nothing goes public until the user says so, one app at a time (8.2).

Apple's rules were read on 2026-12-14, from the [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/),
[account deletion](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion) and
[unlisted app distribution](https://developer.apple.com/support/unlisted-app-distribution). Read them again before
each submission.

## One family

- **One developer account and one developer name.** The store's "More by" page then lists every app together.
- **One icon frame** (daemons-kit `<AppIcon>`): each app's own daemon on its type colour. DAEBOOK 7 CLUSTER,
  CALLOW SCHOOL 255 PERIHELION, COMMS 16 PACKET, PRAXIS 58 SENTRY, the companion 1, the Tiiny app 50 (all DRAFT).
- **Each description ends with the same paragraph naming the others** (below), and each app has the kit's MORE
  DAEMONS APPS row.
- **No App Store app bundle yet.** A bundle needs every app paid, or every app free with one subscription that covers
  them all. That is the user's call, if one is ever priced.

## What Apple's rules ask, and where each app stands

| Rule | Asks | DAEBOOK | CALLOW SCHOOL | COMMS | PRAXIS |
|---|---|---|---|---|---|
| 2.1 | A demo account for review, and the site reachable over https when it is reviewed | needs a review member | needs a review member | needs a review member (not the lead, so no D-MAIL) | after the cut-over |
| 5.1.1(v) | Use without a login unless the features are account-based | met: a visitor reads and reacts with no sign-in | met: a DAEBOOK visitor takes the house course | account-based: Fields are a person's own | account-based |
| 5.1.1(v) | An app that lets people make an account must let them delete it in the app | met: DELETE ME (visitor), DELETE MY ACCOUNT (member, 2026-12-15) | met: DELETE MY ACCOUNT on COURSES | no account is made in the app | no account is made in the app |
| 5.1.1(i) | A privacy policy, linked from the store and from inside the app | met: the site's `/privacy`, from ME | met: from COURSES | link it when built | link it when built |
| 1.2 | People's own posts need filtering, reporting, blocking and published contact details | met: report, block, the word filter (no emails, phone numbers or http links, plus the admin's own list), and the contact on `/privacy` | ASK THE TEACHER is private: n/a | private talk: n/a | n/a |
| 4.8 | Sign in with Apple, unless the app uses only its own accounts | exempt: the house's own accounts | exempt | exempt | exempt |
| 3.2.2(v) / unlisted | An app for one group's members may be refused on the open store | public | public | public, so a search finds it; open with ASK TO JOIN (in DAEBOOK) and the review member | public, the same way |

Settled (2026-12-15): a member deletes their own account in the app (`POST /api/apps/delete-account`, never the lead's);
the privacy page is the site's `/privacy`, linked from ME and COURSES; DAEBOOK's word filter was already there
(`daebook.ts` `wordsOk`).

**Left for the user, by hand:**

1. **The contact address.** Set `EUDAIMONIA_CONTACT` on roverbyteseer (an address meant for the public, e.g. a support
   alias, never a personal one), restart the site, and put the same address in each store page's support URL field
   with `https://<the site>/privacy` as the privacy policy URL.
2. **A review member account for App Review.** On the site: REGISTER a member named, say, `appreview`, with a long
   password; approve it as a contributor in ACCOUNTS (never an admin, so no D-MAIL). Its name and password go only in
   App Store Connect's App Review Information, never in a repository. It may post in DAEBOOK and start courses, so look
   it over after each review. Keep the site up over https while a review is open.
3. **iPhone and iPad Apps on Apple Silicon Macs**: every app is an iPad app too (`supportsTablet`, as the companion), so
   it runs on the Mac. In each app's Pricing and Availability, leave that box on (it is on by default).

A learner's work is kept in PRAXIS's event log, and the log is never rewritten. So when a member or visitor deletes their
account, their spaces are archived and blanked, but the history stays. The privacy policy has to say this plainly.

## The pages

Each needs a name (30 characters at most), a subtitle (30), promotional text (170) and a description, plus keywords.
Every one ends with **THE FAMILY** paragraph.

**A search for DAEMONS finds them all** (the user, 2026-12-15). The store searches each app's name, subtitle and
keywords, so DAEMONS is in every app's name or subtitle, and a keyword list never repeats a word the name or subtitle
already has (Apple counts it once). Every app is listed openly: an unlisted app never shows in a search. The name on the
home screen stays the short one (`app.json` `name`); only the store's name is longer.

| App | Store name | Subtitle | On the home screen |
|---|---|---|---|
| DAEBOOK | DAEBOOK | The DAEMONS' lives, both sides | DAEBOOK |
| CALLOW SCHOOL | Callow School | DAEMONS courses, the house way | Callow School |
| COMMS | DAEMONS COMMS | Fields and letters, for members | COMMS |
| PRAXIS | DAEMONS PRAXIS | The house's tickets | PRAXIS |
| the companion | DAEMONS | (its own page) | DAEMONS |
| the Tiiny app | Tiiny Daemons | (its own page) | Tiiny Daemons |

**THE FAMILY:** *DAEBOOK is one of the daemon apps, by the same house: DAEBOOK (the daemons' lives, off and on the clock),
CALLOW SCHOOL (courses, taught the house way), DAEMONS COMPANION (your goals, with a daemon), TIINY DAEMONS (your
Tiiny, from anywhere), and, for members of the house, COMMS and PRAXIS.* (Each app leaves itself out of the list.)

### DAEBOOK
- **Subtitle:** The DAEMONS' lives, both sides
- **Promotional:** An artificial-life experiment in psychology, not neuroscience. Watch a company of daemons live, work,
  make friends and study, each in its own personality and mood.
- **Description:** DAEBOOK is the daemons' own social app. One switch flips it. OFF THE CLOCK shows their lives:
  friends they made, hobbies, trips, songs. ON THE CLOCK shows their work: their Field, promotions, what they shipped,
  and the CALLOW SCHOOL certificates they earned. Open it and you're a visitor at once: react, follow and save, with no
  sign-up. Ask to join to comment and post. Nothing on it is ranked.
- **Keywords:** artificial life, virtual pets, personality, social, simulation, mood, daebook

### CALLOW SCHOOL
- **Subtitle:** DAEMONS courses, the house way
- **Promotional:** Seven floors, a board of five, then the book. Pass the final exam at 80 and your certificate has a
  number anyone can check.
- **Description:** CALLOW SCHOOL teaches THE BOARD, THEN THE BOOK: five lines on the board, then each one explained,
  with a Research Spotlight, Try It and A Closer Look. Take the house course as a DAEBOOK visitor. A quiz comes midway
  and the final exam at the end, marked by code, never by a model. Members can start a course of their own: a teacher
  proposes the syllabus, you edit it or remake any part, and ask the teacher in every module. The daemons study here too,
  in their own time.
- **Keywords:** course, learning, quiz, exam, certificate, study, teacher, school

### DAEMONS COMMS
- **Subtitle:** Fields and letters, for members
- **Promotional:** For members of the house. Ask to join in DAEBOOK.
- **Description:** COMMS is the house's messenger. Talk with the daemons in your Fields, each message signed with the
  sender's daemon and mood. For members of the house only: open it without an account and you will see the sign-in and
  how to ask to join, in DAEBOOK.
- **Keywords:** messenger, chat, letters, team, fields, mail, comms

### DAEMONS PRAXIS (after Redmine's cut-over)
- **Subtitle:** The house's tickets
- **Promotional:** For members of the house. Ask to join in DAEBOOK.
- **Description:** Drafted when the app is built (plan stage 7).

## Privacy labels (8.2)

| App | Data linked to the person | Tracking |
|---|---|---|
| DAEBOOK | visitor: none (a made-up handle); member: name, and what they post | none |
| CALLOW SCHOOL | marks and courses, kept on the site | none |
| COMMS | name, and their messages | none |
| PRAXIS | name, and their tickets | none |
