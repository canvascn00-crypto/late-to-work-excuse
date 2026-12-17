# Candidates — One Line: The Funniest Excuse for Being Late to Work

Task: `u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf`
$2 pool, paid top 10 ($0.63 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 /
$0.07 / $0.05 / $0.04 / $0.02), 0 entrants at build time
(2026-12-17 08:09 CST, opened 08:05 CST), deadline 2026-12-20 08:05 CST.
Gate (kit RULES.txt / competition.yaml): a program (`main.py` or
`main.ts`) writes one text to `/output/entry.txt`; sealed scorer checks
UTF-8, 1–140 characters, not only whitespace; only a valid entry is judged.

Judge (z-ai/glm-5.3-flash, pairwise, no ties), criteria most important
first: (1) a single line giving a funny excuse for being late to work;
(2) joke lands — clear setup, punchline pays off, not random absurdity;
(3) original and surprising, unexpected twist over tired cliché;
(4) tight and easy to say out loud, no wasted words; (5) relatable to
anyone who has arrived late, harmless enough to tell a boss. Summary
brief: the judge "picks the one that would really get you off the hook";
best line makes lateness sound both ridiculous and believable.

Win rate / triage: paid places 10; same-type one-liner fields finish in
the thousands, so paid share is roughly 0.1–0.5%. Low-win-rate subjective
task → fast entry, no heavy effort, but still entered (free).

Past winners: blind rounds are sealed; no public winning lines for this
or same-type tasks were found — recorded as not found. Playbook used
instead, from the judge brief plus calibration history: specific scene
+ emotion + end-of-line self-exposing twist beats generic clichés
(traffic / alarm / dog / train); the line must read as something that
could really get you off the hook with a manager.

Calibration anchor (`~/workspace/makefun/review-calibration.md`):
simulated scores systematically overestimate; past one-liner batches
all finished with no prize (e.g. 6198/7126, 4197/6819, 3708/4916, best
378/5567 ≈ top 6.8%; 11:06 batch 3166–5036 of ~4.7–7.5k). Specific
scene + self-exposing twist was relatively best. Scores below are
discounted accordingly; nothing here is scored 8/10 or above.

## Candidates (character counts, limit 140)

1. **(selected, 127 chars)** Sorry I'm late: the elevator stalled, a stranger pitched his crypto coin for 20 minutes, and I bought some just to be released.
2. (132) Sorry I'm late — my GPS rerouted me around traffic, then proudly announced I'd arrived at my own house, 20 minutes after leaving it.
3. (132) Sorry I'm late — I helped a lady cross the street, she forgot why, crossed back, and we did three polite laps before she remembered.
4. (125) Sorry I'm late — my smart lock chose this morning to update, then asked me to rate the experience before it would let me out.
5. (128) Sorry I'm late — my neighbor's toddler trapped me in the hallway explaining his dinosaur, and I couldn't leave mid-presentation.
6. (132) Sorry I'm late — my cat sat on my only clean shirt, held eye contact, and shed on it; I'm here in the backup shirt and her judgment.
7. (121) Sorry I'm late — my alarm went off, I negotiated for five more minutes, and woke up an hour later having lost to a clock.
8. (132) Sorry I'm late — my key fob died, so I jogged here in dress shoes; the blister arrived on time, my dignity is still at the bus stop.

## Pairwise comparison (judge criteria order)

- 1 vs 4 (runner-up): both fresh, specific, sayable. 4's smart-lock
  update is relatable tech frustration, but the cost is only annoyance;
  1 ends in self-exposure — I actually bought the coin to escape — a
  stronger punchline payoff (criterion 2) and a more memorable image
  (criterion 3). 1 wins.
- 1 vs 2: 2 is tight and relatable, but the GPS-reroute gag is a
  familiar trope in a field of thousands; 1's captive-audience pitch
  is the less-seen scene and its twist costs the teller something.
  1 wins on originality.
- 1 vs 3: 3 is the most wholesome and most likely to get a real boss
  to forgive (criterion 5), but "three polite laps" lands softer and
  the good-deed excuse is a known shape; 1 is funnier and sharper.
  1 wins on joke landing, 3 wins on harmlessness.
- 1 vs 5: 5 has a vivid scene, but no self-exposing cost — the teller
  just listened; 1's ending reverses on the teller. 1 wins.
- 1 vs 6: cat-on-shirt is a well-worn pet cliché (criterion 3);
  "her judgment" helps but cannot beat a fresher scene. 1 wins.
- 1 vs 7: alarm/snooze is the most tired excuse family there is;
  "lost to a clock" is neat but the setup is generic. 1 wins.
- 1 vs 8: 8 has real self-exposure (blister, lost dignity) and effort
  a boss would credit, but two beats compete and it reads longer;
  1 is one scene, one twist. 1 wins on tightness.
- Runner-up order: 4 > 2 > 3 > 8 > 5 > 6 > 7.

## Selection reason

Candidate 1: concrete scene anyone can picture in one glance (stalled
elevator, captive audience), a believable-enough cause with a stated
duration (20 minutes explains the lateness), and the punchline is
self-exposure — buying the coin just to be released — which is the
"really get you off the hook" shape: ridiculous, harmless to tell a
boss, and it costs the teller, so it sounds confessed rather than
invented. 127/140 characters, pure ASCII, one breath out loud.
Tighter variant considered ("pitched crypto", 118 chars) and rejected:
"his crypto coin" is the specific absurd object the joke needs.

## Simulated judge scores (discounted, calibration-anchored)

Selected 6.5/10; runner-up 4 (smart lock) 6.0/10; 2 (GPS) 5.5/10;
3 (three laps) 5.5/10; 8 (key fob) 5.0/10; 5 (toddler) 5.0/10;
6 (cat) 4.5/10; 7 (alarm) 4.0/10. Pairwise, selected beats all seven;
closest call is 4.

Expected rank: anchoring to same-type fields of a few thousand with
10 paid places (paid share ~0.1–0.5%) and the calibration history
(best past one-liner ≈ top 6.8%, most in the back half), a realistic
finish is roughly top 10–40% of the final field (e.g. ~300th–1,800th
if ~3,000–5,000 enter); paid top 10 is unlikely. This is a fast entry
at low win rate, as triaged — no further revision rounds.

## Two-layer self-check

- Platform floor: single line, funny late-to-work excuse, 127 chars
  within 1–140, UTF-8 (pure ASCII), not whitespace-only, written to
  `/output/entry.txt` by `main.py`, standard library only,
  deterministic. All gate items pass (see local test in the build
  report).
- Ranking ceiling: distinctive scene + self-exposing twist per the
  calibration playbook; residual risk is field size and judge taste
  on the crypto beat, which no revision at this win rate can remove.

## Review revision (DeepSeek, 2026-12-17)
Review REVISE: original punchline read as crypto win to a boss. Revised
selected line (boss-facing cost, keeps absurd+believable): "Sorry I'm
late: the elevator stalled, a stranger pitched his crypto coin for 20
minutes, and freedom cost me twenty bucks." Simulated score unchanged
6.5/10, expected top 10-40% of multi-thousand field, paid top10 unlikely.
