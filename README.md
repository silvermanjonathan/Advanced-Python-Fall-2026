# Advanced Python, Fall 2026

**Repo: `Advanced-Python-Fall-2026`**

Live hub: `https://silvermanjonathan.github.io/Advanced-Python-Fall-2026/advanced_python_hub.html`

Day page pattern: `https://silvermanjonathan.github.io/Advanced-Python-Fall-2026/wed01_cold_read.html`

Raw file pattern: `https://raw.githubusercontent.com/silvermanjonathan/Advanced-Python-Fall-2026/main/<filename>`

Robofun, 110 West End Avenue. Wednesdays 4:00 to 5:30, 16 September to 16 December 2026.
Thirteen sessions, grades 5 to 8.

Flat repo. All CSS and JS inline. No `index.html`. `advanced_python_hub.html` is the
homepage.

**This course is self-contained.** It assumes no particular prior class. The hub lists the
six prerequisites it does assume, and every session that needs an idea from an earlier
session names that session and re-derives it. Nothing anywhere references a summer camp, a
previous term, or any other course, because the Wednesday section is different students who
were not in those rooms.

## Deploy

Create the repo as `Advanced-Python-Fall-2026` under `silvermanjonathan`, push the root of
this folder to it, and set GitHub Pages to serve from the branch root. Do not add an
`index.html`. The hub is the homepage and every day page links back to it.

If you are embedding in Google Sites, use a full-page URL embed per page. No page uses
`localStorage` or `sessionStorage`, so the embed will not break.

Re-upload `advanced_python_hub.html` whenever you add or rename a page. It holds the only
copy of the syllabus link table.

## The thirteen sessions

| # | Date | Page | Core |
|---|---|---|---|
| 1 | 16 Sep | `wed01_cold_read.html` | Cold read 60 lines, then style-pass two programs |
| 2 | 23 Sep | `wed02_return_and_modules.html` | `return`, composition, your own importable module |
| 3 | 30 Sep | `wed03_counting.html` | Dicts and `Counter`, build a Caesar cipher, then break one |
| 4 | 21 Oct | `wed04_two_way.html` | Session 3's console asks encrypt or decrypt; E or D picks `KEY` or `-KEY` |
| 5 | 28 Oct | `wed05_objects.html` | `class`, `__init__`, `self`, virtual pets, six broken pets, a forest of trees in pygame, your own creature or forest |
| 6 | 4 Nov | `wed06_rock_paper_scissors.html` | Who wins rock paper scissors, decided with if lines, a dictionary, and `(a - b) % 3`; a game against the computer |
| 7 | 18 Nov | `wed07_heuristics.html` | Hill climbing, a genetic algorithm, a fair comparison |
| 8 | 25 Nov | `wed08_monte_carlo.html` | Monty Hall, convergence, and a silent bug. Capstone brief |
| 9 | 2 Dec | `wed09_benford.html` | Benford on two CSVs, histogram in pygame |
| 10 | 9 Dec | `wed10_markov.html` | Word-pair model, then what the big language models do |
| 11 | to be set | `wed11_classes.html` | Session 5's classes on a list of objects, the plume. Sketches due |
| 12 | to be set | `wed12_orbits.html` | Gravity toward a body, time steps |
| 13 | 16 Dec | `wed13_demo_day.html` | Not written yet, then the parent demo |
| 14 | to be set | `wed14_recursion.html` | Recursion and the base case: circles inside circles and a tree of smaller trees in pygame, then three to write (stairs, add_up, a bullseye) |

No class on 11 November, Veterans Day. Fourteen Wednesdays fall in the term and that is
the one that comes out.

**Two dates to confirm against Robofun's closure list before this goes to parents.**
30 September falls in the intermediate days of Sukkot. 25 November is the day before
Thanksgiving. Session 10 is built self-contained for the attendance risk: nothing later in
the term depends on it.

## Prerequisites

Stated in full on the hub. Variables and reassignment; `print` and f-strings; `if` /
`elif` / `else` and comparisons; `for i in range(n)` with a counter or running total; a
list and `values[i]`; `def` with parameters, even if their functions have only ever
printed.

Everything else is treated as new, including `return` values, dictionaries, files, and
classes.

**No mathematics beyond grade 5 arithmetic is assumed.** Four things the course needs are
introduced from zero where they are first used, and the hub says so in a table:

| Introduced in | What, and how far it goes |
|---|---|
| Session 3 | Cryptography from nothing: what a Caesar cipher does, and the words plaintext, ciphertext, key. Students encode `dawn` and `zebra` by hand, including the wrap past z, before touching `ord` or `chr`. |
| Session 10 | Logarithms, only as far as "what power of ten gives this number". The calculator does the arithmetic. |
| Session 12 | Splitting a speed and an angle into an across amount and an up amount. Given as a tool, with a squares check students can verify themselves (5.0 and 8.66 against a speed of 10). |
| Session 13 | The Pythagorean theorem, stated plainly as the distance rule, with a worked non-collapsing case. |

Session 1 is deliberately a diagnostic. Advanced enrollment at an after-school program is
usually parent-chosen rather than skill-verified, and the band here is grades 5 to 8, so
session 1 uses only the prerequisite list and measures tracing. If a third of the room
cannot trace an accumulator, slow sessions 2 and 3.

## Programs

Put these on the classroom machines. Three data files are needed on disk, and all three are
generated by scripts here, so nothing has to be fetched over the network. `retired/` holds
`clean_readings.py` and `readings_raw.txt` from the removed messy files session,
`transposition.py` from the removed transposition session, `avalanche.py` from the
removed hashing session, and `what_it_costs.py` from the removed searches and brute force
session; nothing on the site uses them.

| Session | Files |
|---|---|
| 1 | `sweep_report.py`, `gate_log.py`, `wed01_worksheet.html` to print one per student (`wed01_worksheet.pdf` is the download link on the page), `wed01_worksheet_key.html` for the teacher, and `wed01_doors_trace.html` for the projector |
| 2 | `sweep_tools.py`, `sweep_report2.py`, `print_the_return.py`; answer key for section 5: `sweep_tools_more.py`, `sweep_report3.py`, `first_over_enumerate.py` |
| 3 | `counter_tour.py`, `caesar_encode.py`, `caesar_crack.py` |
| 4 | `undo_tour.py`, `two_way_step1.py`, `two_way_step2.py`, `two_way_console.py`, `two_way_space.py`; `verify_two_way.py` for the teacher |
| 5 | `pets.py`, `forest.py`; `verify_pets.py` and `verify_forest.py` for the teacher |
| 6 | `rps_if.py`, `rps_dict.py`, `rps_game.py`, `rps_clock.py`, `rps_three_ways.py`, `rps_spock.py`; `verify_rps.py` for the teacher |
| 7 | `smarter_than_brute.py` |
| 8 | `monty_hall.py` |
| 9 | `make_data.py`, `read_ledger.py`, `safe_count.py`, `benford.py`, `benford_histogram.py`, `honest_ledger.csv`, `cooked_ledger.csv` |
| 10 | `markov.py`, `corpus.txt` |
| 11 | `sparks_parallel.py`, `plume.py`, `verify_plume.py` |
| 12 | `orbit.py`, `verify_orbit.py`, `verify_orbit_band.py` |
| 13 | none yet |
| 14 | `countdown.py`, `countdown_back.py`, `circles.py`, `circles_two.py`, `tree.py`, `stairs.py`, `add_up.py`, `bullseye_start.py`, `bullseye.py`; `verify_recursion.py` for the teacher |

Sessions 1 to 9 and 11 are terminal only and run anywhere. Sessions 10, 12, and 13 need
pygame. Confirm pygame is installed before 25 November.

Seeds are fixed so classroom runs match the pages: 4703 in session 8, 1963 in session 9,
20261125 in session 10, 20261202 in session 11, 20261209 in session 12.

## Verification

Every output printed on a page came from running the program, on Python 3.12.3 with
pygame 2.6.1. The two graphics sessions were verified headless.

```
cd build
python3 make.py        # writes all 17 pages, then validates
python3 crosscheck.py  # runs every program, asserts each quoted line appears
python3 pdf.py         # optional: re-renders wed01_worksheet.pdf (needs weasyprint)
```

`make.py` checks tag balance, reveal and answer parity, escaped angle brackets in `<pre>`
blocks, that every step of indentation in a code block sits in an indent guide span,
link resolution, dash characters and entities, and absence of browser storage.

Every code block shows the indent guides VS Code draws: a bar down each four-space
step of indentation, so even a single line shown on its own in a hint shows how far in
it goes. They are 6px wide in `#595959`, not VS Code's 1px light grey, because thin
light lines wash out on the projector, and they run unbroken through blank lines inside
a block. `build.indent_guides` puts each step's four spaces in a `<span class="ig">`,
the door-trace program included; each guide takes its height from the line it sits in,
so it fits the worksheet's and the trace's tighter line spacing, and its spaces never
wrap. The spaces stay spaces, so copied code keeps its indentation. The bars are
borders, so they print.
`crosscheck.py` runs each program and asserts that every line quoted on its page appears
in the real stdout, including the broken Monty Hall variant and the session 13 table of
other starting speeds, which `verify_orbit_band.py` produces by running `orbit.py` with
the frame clock switched off.

Also verified in a headless browser before the first printing: no horizontal overflow on
any of the 14 pages at 390px, and all 41 reveal buttons toggle. The second printing added
three reveals (44 now) without changing the button markup or the script beyond an
`aria-controls` attribute, and was not re-run in a browser.


## Review

`advanced_python_review.html` is the Review for Advanced Python Fall 2026: a short review
in two parts, each planned as the first 10 minutes of a class session, so it never takes
a whole session. It was built from one assessment result and is weighted to the topics
with the most wrong answers. Dictionaries had the lowest score, so they get three
questions in part 1 and come back first in part 2. The teacher panel on the page has the
table. Adding `#part2` to the address opens the page at part 2. The hub links it under
Extras.

Its generator is `build/review.py`, which holds the 19 short programs, runs each one as
`Jonathan_review.py` when the page is built, and stops if a quoted output line or error
name is not in the real run. `crosscheck.py` runs them again.

## Self-containment

Every backward reference in the course points at a session in the course, verified by an
audit that parses each page for "session N" and checks that N precedes it. The only
forward references are the pager links and three deliberate signposts: the capstone
deadline in sessions 9 and 10, and the seed discussion in session 8.

**Page rule, added in the second printing:** anything an exit assesses must appear on the
student side of the page, not only in the teacher panel and not only in the file on the
machines. Three faults in the first printing (session 4's report writing, session 7's two
searches, session 1's slow path) lived in a panel or nowhere.

Session 10 is the first window in the course, so `benford_histogram.py` is shown in full
there, with the frame-loop idiom read before the drawing, and the terminal-and-window rule is
stated there rather than assumed. Sessions 1 and 11 build their own starting material rather
than recalling any: `gate_log.py` gives session 1 a second style-pass target, and
`sparks_parallel.py` gives session 11 a live parallel-list failure to react to.

Session 3 teaches the Caesar cipher before cracking one. That ordering is deliberate and
should not be reversed for time: a crack on a mechanism the student did not build is a
magic trick rather than a lesson, and the teacher panel says so.

An audit lists every second-person claim on every page ("you traced", "you built",
"you found") and each one now resolves either to work done inside that same session or to
a named earlier session. The phrase "all term" survives in three places, and in all three
it is a forward-looking rule for the term ahead rather than a claim about past work.

## Threads that run across sessions

Sessions 1, 2, and 4 use the same ten readings totalling 503. Session 4's dirty file
cleans down to session 1's exact list, which is the retrieval hook.

The strict `>` gate is the spine of the first half. It decides index 5 over index 9 in
session 1, becomes two named functions in session 2, and returns as the keep rule in session 8.

Session 3's plaintext restates the course rule set in session 1: read the code and trace
the code before you ever run the code.

Every session's teacher panel names the prior concept it re-touches. Seven days between
sessions means every session is a cold start.

## Standards

Mapped to the Common Core State Standards for Mathematics (Multi-State). All 27 codes and
their wording were retrieved from the CASE Network through the Learning Commons Knowledge
Graph on 12 September 2026. At most three per session. Footers say "mapped to".

Two deliberate deviations from the retrieved text, both declared on every page that shows
a standards list. The "for example" illustrations attached to `7.SP.C.6` and `8.EE.A.1`
are omitted, because they illustrate rather than state the standard. And mathematical
markup in the source is rendered as plain text, so `7.SP.C.5`'s fraction appears as 1/2.
Nothing else is shortened.

`6.SP.B.5.a` and `6.SP.B.5.c` are the lettered children of `6.SP.B.5`. The parent's own
statement is only a stem ending in a colon, so it is unusable in a teacher panel; the
children carry the stem and are quoted in full. `make.py` now rejects any page whose
standards list contains a statement ending in a colon, a semicolon, or "such as by".

The graph carries Common Core and state-adopted frameworks. It returned nothing for New
York's Computer Science and Digital Fluency codes in any format tried, and it rejects CSTA
as a jurisdiction outright, naming `Multi-State` or a US state as the only options. So
**no CSTA or New York code appears anywhere on this site**, because none could be
verified. Paste the codes you want and they can be added under the usual `??` flags.

Three codes fit the material almost exactly. `8.F.A.1` defines a function as a rule
assigning each input exactly one output, which is session 2. `7.SP.C.6` is long-run
relative frequency, which is session 9. `7.SP.C.7` asks students to explain sources of
discrepancy when a model and observed frequencies disagree, which session 9 does with a
real bug supplying the discrepancy.

## Code rules

Version 1, dated 12 September 2026. Published in full on the hub. Summary:

One frame-loop idiom: `while running:`, an `event.get()` loop, a QUIT listener,
`clock.tick(60)`. A window never closes itself. Flat gates only. Words in the terminal,
visuals in the window. No `pygame.font`. No bare `except:`. A module never prints. No
turtle, since it does not work in our VS Code setup.

`break` is lifted from session 7 and only where the loop exit is itself the topic. Before
that, every `while` names its exit condition.

## Open decisions

Built one way, can be built the other. Tabled on the hub.

1. **Classes lifted: yes**, from session 12. Flip it and sessions 12 and 13 need
   replacing, since the plume and the orbit both go.
2. **Theme: none.** Sessions 3 and 4 are both about ciphers and could share one theme.
   Sessions 5 to 12 would not.
3. **Capstone sketch due session 11.** It was session 10, the light attendance day, and
   moved in the second printing: the sketch describes a window, and session 10 is the
   first window students see. No build time is lost, because the build lives in the
   session 12 and 13 stretch exits.
4. **Cartridge Ledger**: one printed card for the whole term, thirteen rows, stamped at
   the door. Not built here. It is a print artifact, not a page.

## Printing history

First printing, 12 September 2026. Fourteen pages, 27 verified standards, 19 programs,
4 data files, 41 predict-and-reveal prompts.

Second printing, 13 September 2026, after an external review. Fourteen pages, 27 verified
standards, 21 programs, 4 data files, 44 predict-and-reveal prompts. Faults found and fixed:

6. Three claims contradicted the programs. Session 5 read column 4 of the route grid as
   `ntartha`, a seven-letter string from a six-row grid; it is `ntarht`. Session 11 said
   `('the', 'machine')` appears seven times in the corpus; it appears eleven times with
   seven distinct followers, and the "one in seven each" probability note was wrong with
   it. Session 13 said `dx = 6.0` escapes and `DT = 3.0` makes the orbit fall apart;
   6.0 is a larger ellipse that stays on screen, escape is about 7.6, and the orbit holds
   at DT 3.0 and breaks near DT 8. Session 13 now carries a verified table of those runs,
   `verify_orbit_band.py` produces it, and `crosscheck.py` checks it. The session 13
   teacher note that blamed unstable orbits on DT rather than on bugs is rewritten.
7. `avalanche.py` carried a summer-camp reference in a docstring the pages had already
   dropped. Removed, so the file on the machines matches the page.
8. Session 4's teacher panel allocated 15 minutes to report writing and the page had no
   such section; `write_report` never appeared. Section 4 added. Session 7's page never
   showed the two searches its floor exit asks students to explain; both functions added
   to the opener's reveal. Session 9's sections summed to 100 minutes; sections 3 and 4
   are 20 each now.
9. Session 10 was the first window in the course and showed seven lines of a program that
   did not exist. `benford_histogram.py` added, shown in full on the page, run headless on
   both CSVs, and the frame-loop idiom is now taught there rather than assumed in session
   12.
10. The capstone had no rubric, no checkpoints, and no build time; the hub said the sketch
    deadline "leaves four sessions to build" when sessions 10 to 13 have between zero and
    five minutes of slack. The capstone is now stated as an addition to the plume or the
    orbit, built in the session 12 and 13 stretch exits, with a four-line yes-or-no
    rubric on session 9's page and a checkpoint in the panels of sessions 11, 12, and 13.
    This is a narrowing of scope, not a new decision: session 13's demo and stretch exit
    already assumed it.
11. Session 1 said to slow sessions 2 and 3 if the diagnostic failed and did not say how.
    The panel now states the slower plan for both sessions. Session 12's minus-sign
    explanation now says which way a positive `dy` moves a particle, which its own middle
    exit assesses. Reveal buttons gained `aria-controls`. The standards note now declares
    the dropped italic markup on the inherited stem of `6.SP.B.5.a` and `6.SP.B.5.c`, which
    the earlier note covered only for mathematical notation.
12. Two decisions changed at the author's request after the review. The capstone sketch
    deadline moved from session 10 to session 11, because the sketch describes a window
    and session 10 is the first window students see; the hub, the session 9 brief, the
    session 10 flag, the session 11 checkpoint, and open decision 3 all say so. And a
    page rule was added under Self-containment: anything an exit assesses must appear on
    the student side of the page. Session 5 was brought under it (`to_grid` shown,
    `rail_decode` stated as the student's to write).
13. Readability pass on every program and every code block on the pages: one blank line
    between the steps of a loop or function body (read, accumulate, gate; velocity,
    position, trail). Programs and page blocks were edited together so they still match.
    Output is unchanged and `crosscheck.py` passes. `sweep_tools.py` was left alone so
    the line number in session 2's quoted traceback stays 17.
14. Session 1 gained a printed worksheet, `wed01_worksheet.html`, generated by
    `build/ws01.py` and linked from the session page and its teacher panel. It carries a
    hand-trace table for each of the three loops (one row per pass, with the reading or
    door value filled in and a tinted yes/no column for each gate), the four prediction
    lines, a predicted-against-printed table for section 3, the two rename tables, and the
    stretch. Laid out for letter paper; the style pass starts a fresh sheet. Fifteen pages
    now.
15. Session 1 also gained `wed01_doors_trace.html`, generated by `build/trace01.py`: the
    worksheet's `gate_log.py` table filled in one gate at a time, with the program line
    highlighted, the current door marked, and a sentence saying whether each gate said yes
    or no. Step, play, back, reset; arrow keys work. The table it produces was checked
    row by row against `gate_log.py` under node. Sixteen pages now.
16. Session 1 no longer has a "Where to stop" section. The session ends after the
    `gate_log.py` style pass, which is the exit, and the worksheet ends in the same place.
    Every other session keeps its floor, middle, and stretch exits.
17. Session 2's "Test it, do not trust it" section (the five checks and the
    `average_of([])` traceback) was removed. The time went to building the module (35)
    and the import (20). The checks block was removed from `sweep_report2.py` and from
    `crosscheck.py` to match. Session 2's "Where to stop" section was removed as well; the
    session ends when the import works and the output matches session 1. Session 2's
    opener now asks for session 1's habits as ideas rather than its printed numbers.
    Session 2 then gained a new section 5, "Add to the module": seven suggested functions
    on the readings list (`smallest_of`, `largest_of`, `spread_of`, `count_under`,
    `count_between`, `total_over`, `first_over_index`), each with its answer computed by
    the generator from the readings, and a print line per function added to
    `sweep_report2.py`. Timing is 10, 20, 25, 15, 20. The answers, all seven functions and
    their print lines, sit behind a second reveal and ship as `sweep_tools_more.py` and
    `sweep_report3.py`, which `crosscheck.py` runs.
18. Standards in every teacher panel are now written as lines, code first then the full
    statement, instead of a two-column table. The `make.py` guard against truncated stems
    was rewritten for the new markup and negative-tested again.
19. A prose pass over every student-facing page and both worksheet pages, using the
    plain-teaching-prose skill built from the teacher's corrections in review: no
    epigrams or balanced pairs, no value words for code (honest, earns, lie), no body
    metaphors for return, no commentary about the lesson, no scope words that overreach,
    questions with a named referent and an answer shape. Session 2 is retitled
    "Functions that return a value", session 3 "Counting, and what counting lets you do",
    and session 11's section 4 "What the big ones do". Programs and outputs unchanged.
20. `wed01_worksheet_key.html`: the session 1 worksheet with every slot filled, built by
    the same generator (`build/ws01.py`) in key mode, so the two cannot drift. Trace rows
    are computed from the programs' own arithmetic; the printed lines match
    `sweep_report.py`; suggested names and one-sentence answers are the teacher's. Linked
    from the session 1 teacher panel, not from the student page. Seventeen pages now.
21. Session 3 now has students write `shift_by` before the crack. The middle exit already
    assessed it and the panel already warned against cracking a cipher students had not
    built, but no step on the page asked for it. Section 3 gains "Write it as a function"
    (hints, then the answer, read from `caesar_encode.py`; the build asserts it is
    identical to `shift_by` in `caesar_crack.py`); section 3 is 30 minutes, section 4 is
    25, sets and exits 10. `crosscheck.py` runs `caesar_encode.py`.
22. Session 3's crack is now three steps before the whole program: count the letters
    (`letter_counts`, with a prediction), turn the top letter into a key (a second copy
    of the alphabet strip, then hints and the answer with `guess_shift`), and decode
    (`shift_by` with a negative key, with `uhdg` decoded by hand first). The full
    `caesar_crack.py` comes last, as a check that the steps add up. Section 2 gained a
    Counter subsection: what `from collections import Counter` does, and a verified
    tour (`counter_tour.py`) of reading a count, 0 for a missing key, `most_common`,
    `total`, `update`, and `==` as an anagram check.
23. `count_between` in session 2's section 5 now uses one gate with `and`
    (`if v >= low and v <= high:`) instead of one gate inside another, in
    `sweep_tools_more.py`, the hints, and the answer key. `and` is added to session 2's
    "lifted" list on the page and the hub, and hint 2 defines it.
24. The `first_over_index` answer in session 2's section 5 now also shows a second
    version with `enumerate`, after a two-line demo of what `enumerate` gives. Both come
    from `first_over_enumerate.py`, which `crosscheck.py` runs.
25. The messy files session (old session 4, 7 October) was removed. Sessions 5 to 13 each
    moved up one week and one number, and the page files were renamed to match
    (`wed05_transposition.html` became `wed04_transposition.html`, and so on;
    `wed13_orbits_demo.html` became `wed12_orbits.html`). The orbits session no longer
    holds the demo. Session 13, 16 December, is a new page, `wed13_demo_day.html`: a
    blank first half, then the parent demo moved from orbits. Date-bound content moved
    with the dates: the Veterans Day gap flag is on session 9 (Benford), the
    Thanksgiving flag is on session 10 (Markov), the capstone brief goes out with
    session 8 on 4 November, and the sketch is still due on 2 December, now session 11.
    Session numbers in items 1 to 24 above are the numbers before this change.
26. Reading a file was taught in the removed session, so session 9 (Benford) now teaches
    it in the first five minutes of section 2: `read_ledger.py` opens `honest_ledger.csv`
    with `with open(...) as f:` and `csv.DictReader`, prints three rows, and the page
    explains each piece, that values come out as text, and what `FileNotFoundError`
    means. `crosscheck.py` runs it.
27. Session 9 also teaches `try` and `except` right after that, with `safe_count.py`:
    a function that counts a CSV's rows and, on a misspelled file name, catches
    `FileNotFoundError`, prints a message, and returns 0 so the program keeps going. The
    page explains why the error must be named (a bare `except:` hides bugs), which the
    hub's code rules already required. Section 2 is now 30 minutes, section 3 is 20.

Known corrections made before first printing:

1. Session 9 showed the corrected switch block beside the broken run's numbers, and
   stated `2/3 = 0.6668` where the real output says `0.6667`. Both fixed, and
   `crosscheck.py` now exists to catch that class of error.
2. Thirty references to summer camp and prior courses across seven pages, which
   would have pointed students at material they never saw. All removed. Session 3's
   ciphertext was re-chosen so its plaintext restates this course's own rule instead of a
   previous course's; sessions 1, 6, and 12 gained their own starting material; and
   sessions 10 and 12 stopped claiming habits the students had not yet formed.
3. Five faults in the standards text. `6.SP.B.5` is a parent standard whose statement is
   only the stem "Summarize numerical data sets in relation to their context, such as by:",
   and it shipped in sessions 3 and 4 ending in that colon. It is replaced by its children
   `6.SP.B.5.a` and `6.SP.B.5.c`, which carry the stem and complete the sentence. Separately,
   an audit against the retrieved text showed I had silently shortened `7.SP.C.5` and
   `8.F.B.4` by dropping their final sentences while claiming the wording was official; both
   are restored in full. The two remaining deviations, dropped illustrations and plain-text
   math, are now declared rather than silent. `make.py` gained a guard against truncated
   statements, and the guard was negative-tested against the original fault.
4. Removing those references left the knowledge they assumed. Session 3 cracked a Caesar
   cipher whose only explanation was the phrase "a real Caesar shift of an English
   sentence", and `ord`, `chr`, `math.log10`, `math.cos`, `math.radians` and the
   Pythagorean theorem all appeared in code with no explanation anywhere. Session 3 now
   has a 20-minute section building the cipher from nothing, and sessions 10, 12, and 13
   introduce their mathematics in plain language. Session 5's opener changed from "two
   weeks ago you broke a Caesar cipher" to a named reference to session 3.
5. The employer name, street address and neighbourhood were stripped from every page at
   the author's request, then restored at the author's request. The build carries them.
   The `make.py` guard that blocked them, and its base64 blocklist, were removed with
   them, so nothing in the toolchain now objects to their presence. Re-adding the guard
   is a five-line change if that decision reverses again.
28. Session 3, "The parallel list problem": the plain dictionary example and `counter_tour.py`
    now label the prints that show a whole count, `made without Counter:` and
    `made with Counter:`, so students can tell which output came from which. The labels
    are f-strings, which session 2 already uses.
29. `caesar_crack.py` had a leftover constant, `ENGLISH_ORDER = "etaoinshrdlcumwfgypbvkjxqz"`
    (the alphabet sorted from most to least common letter in English). Nothing in the
    program used it, so it was deleted from the file and from the page. Output unchanged.
30. Session 3 opener is now "the accumulator pattern", 15 minutes: the word accumulator
    and its three parts (start before the loop, update inside, use after), a running
    total, a string accumulator with the empty string and `+`, and one that adds to the
    front. Then the existing `count_of` task. New file `accumulators.py`; the page reads
    its three loops from the file. Sets and exits went from 10 minutes to 5 to pay for it.
31. Session 3: the two sentences after the frequency ratio note ("Any small sample has
    this problem. Session 8 is about it.") were deleted.
32. Session 3: removed `print("distinct letters used:", len(set(ciphertext.replace(" ", ""))))`
    from `caesar_crack.py` and the page, and the "Sets, in one line" part that explained it.
    Sets and `.replace()` are off the session 3 lists on the page and the hub. Exits are
    back to 10 minutes. Session 10's "the list on the page is the set" now reads "the
    program prints each word once, with the repeats removed."
33. New page `wed03_cipher_console.html`, linked from the top of session 3 as "After the
    session: the cipher console in pygame". About 45 minutes, take-home or early
    finishers. Four programs that each add one thing (`console_1_window.py`,
    `console_2_tiles.py`, `console_3_board.py`, `cipher_console.py`), the letter module
    `letters.py`, and the stretch answer `cipher_console_replay.py`. `verify_console.py`
    runs them all without a screen; its output is checked by crosscheck and its
    screenshots (build/shots) are embedded in the page. The build checks that the
    console's `shift_by` is identical to `caesar_encode.py`'s. The masthead helper now
    takes `time=None` to drop the Time pill. The hub lists the new files, adds the page
    to the pygame environment row, and notes that the console draws letters from squares.
34. Review pass on the cipher console page. Fixes: the loop list no longer gives away the
    close-button question, which is now a line-by-line trace; `running = 1` explained;
    string indexing (`ALPHABET[i]`) taught where it is first used; the centring numbers
    (`x + 7`, `138`) and the box numbers (`x - 3`, `127`, `26`, `32`) explained; step 3
    gets a list of what it adds to step 2; section 5 now says it adds `GLOW` and
    replaces the line that drew all of `coded`; KEY 10 names the row it produces
    (computed from the real `shift_by`); "maths" and "full stop" changed to "math" and
    "period". The IndexError claim for the box gate and a new AttributeError for the
    stretch (the two sides of `and` swapped, then the mouse moves) are both shown from
    real runs. `letters.py`: n, k and q redrawn so n is no longer a solid block. The
    validator now also fails on a link to a missing non-HTML file, such as a download.
35. Download buttons for every helper file. `build.downloads()` makes a row of buttons,
    and the validator now fails any page whose code imports a module from the repo, or
    reads a .csv or .txt from the repo, without a download for it. Buttons added:
    session 1 `sweep_report.py` (section 3) and `gate_log.py` (section 4); session 2
    the starter (below); the cipher console page's four programs and `letters.py`, now
    buttons instead of inline links; session 9 `honest_ledger.csv`, `cooked_ledger.csv`,
    `benford.py` (section 2) and `benford_histogram.py` (section 4); session 10
    `corpus.txt`; session 11 `sparks_parallel.py` and `plume.py`; session 12 `orbit.py`.
    Session 2's starter is `sweep_tools_starter.py`, which saves as `sweep_tools.py`:
    the docstring, one `# name(parameters) goes here` comment per function, and one for
    the section 5 additions. The build checks the comments name the functions in
    `sweep_tools.py`, in order. Teacher notes and the hub mention the buttons. Every
    button was clicked in Chromium over HTTP and saved the right file under the right
    name.
36. The cipher console page is now easy to find: a row on the hub straight after
    session 3, a button at the end of session 3, and the page-to-page links run
    session 3, the cipher console, then session 4. The page itself shows its first
    program and its finished program split into labelled parts (`build.labelled_code`),
    each label saying what the part does and whether it runs once or on every frame.
37. The cipher console moved into session 3 as section 4 (25 minutes), and its separate
    page `wed03_cipher_console.html` is gone. Breaking a Caesar cipher by counting
    letters (the old section 4) moved to a new Extras page, `extra_crack_caesar.html`,
    listed under a new Extras heading on the hub. Session 3 is now 15 opener, 15
    parallel lists and Counter, 30 the cipher and `shift_by`, 25 the console, 5 exits,
    with new exits (the R replay is the stretch) and teacher notes. Ripple fixes:
    session 3's title is "Counting, and a cipher in a window"; session 4's opener no
    longer assumes students broke a cipher, and links the Extras page; session 9 no
    longer calls its histogram the first window; the capstone notes, session 1's slower
    plan, the hub environment, lifted-skills and programs rows all follow.
38. Session 3's console (section 4, now 30 minutes) is typed, not downloaded. Students
    download two files: `letters.py` and `cipher_console_starter.py`, which saves as
    `cipher_console.py` and already holds the message, key, colors, `shift_by` and the
    prints. Each step shows only the lines to type and where they go. The whole file
    after each step sits in an answer key at the bottom of the page, behind one button.
    The answer-key files are `cipher_console_step1.py` to `cipher_console_step3.py`
    and `cipher_console.py`; the build checks that the starter plus each step's lines,
    exactly as the page shows them, gives the next file. `console_1_window.py`,
    `console_2_tiles.py` and `console_3_board.py` are gone. Exits are checked in the
    last minutes of section 4.
39. `Counter` moved from session 3 to the Extras page, as its section 1 (10 minutes),
    before breaking the cipher (section 2, 25 minutes), which is where it is used. The
    "made without Counter" and "made with Counter" print labels went with it; session
    3's plain dictionary example prints `{'b': 1}` again. Session 3 section 2 is now 10
    minutes and the exits are back to 5. Session 9 uses a Counter in `benford.py`, so
    it now says in one paragraph what a Counter is and what `+= 1` means, and lists
    both as new that week. Session 4's opener, the hub and the programs table follow.
40. Session 3's parallel list section is gone. Session 3 is now 15 opener, 30 the
    cipher and `shift_by`, 40 the console, 5 exits, titled "A cipher in a window".
    The words dictionary and key are defined where the console first meets `SHAPES`,
    with `KeyError` for a capital letter. The plain dictionary example and its
    `KeyError` question moved to the Extras page, whose section 1 is now "Dictionaries
    and Counter" (15 minutes, page about 40). Pages that pointed back to session 3's
    lists or dictionaries now stand on their own: session 9 defines a row as a
    dictionary like `SHAPES`, session 10 compares `defaultdict` with a plain dictionary
    and session 9's Counter, session 11's opener explains lists kept in step itself,
    and session 4's opener no longer mentions a dictionary.
41. Session 3's opener task is now `hide_letters(text)`: every letter becomes `*` and
    every space is kept, so `"meet at dawn"` gives `"**** ** ****"`. It is a string
    accumulator with a gate, the same shape as `shift_by` in section 2, and replaces
    `count_of`. Answer and output come from `hide_letters.py`, checked by crosscheck.
    Where a dictionary key is defined (console step 3, Extras section 1), the page now
    says it is a different key from the cipher's key.
42. New Extras page, `extra_letters.html`, "How letters.py draws a letter" (about 30
    minutes): `SHAPES` as a dictionary of five-string lists, the two indexes of
    `shape[row][col]` on a numbered grid, `draw_letter`'s two loops and gate with each
    part labelled, and `draw_word`'s spacing. `letters_tour.py` (download) prints each
    step; `verify_letters.py` records what the real `draw_letter` and `draw_word` ask
    pygame for, and crosscheck confirms both print the same lines. Linked from session
    3's console step 3 and listed on the hub under Extras. Session 3 step 1 now says
    pygame's own two start-up lines are left out of the page's outputs.
43. Session 3, end of section 2: "Trace shift_by, one pass at a time". The function
    with each part labelled, then five predict-and-reveal steps on
    `shift_by("hi zoe", 3)`: how many passes and gate yeses, pass 1 worked line by
    line, the space on pass 3, the wrap on pass 4, and the return value. Each reveal
    quotes `trace_shift_by.py`, which the build runs and whose `shift_by` it checks
    against `caesar_encode.py`. Section 2 is now 40 minutes and the console 30.
44. Labelled code asks first. In every block split into labelled parts (the
    `shift_by` trace and the console's step 1 in session 3, `draw_letter` on the
    letters Extras page), each label is hidden under a button that reads "What do
    you think this line of code does?" (or "these lines ... do?" for a part with
    more than one line). The finished program in session 3's answer key still shows
    its labels, since the key is already behind a button.
45. Session 3, console step 1: the starter no longer has `import pygame` or
    `BOARD`. It marks three places with comments that start with `# step 1:`, and
    the page shows what to type at each one: `import pygame` near the top,
    `BOARD = (15, 19, 24)` above `TILE`, and the window code at the bottom. Every
    line the window needs is now on the page. The build still checks that the
    starter plus each step gives the answer-key file.
46. Python code is colored the way VS Code colors it. `build/hl.py` splits each
    block into tokens when the pages are built and puts each token in a span:
    keywords, functions, classes and modules, variables, constants, strings,
    numbers, and comments each get VS Code's color. On screen the blocks use VS
    Code's dark theme; in print they use its light theme, since printers leave out
    dark backgrounds. The session 1 trace page and the worksheet are colored too,
    and `wed01_worksheet.pdf` was rendered again. Outputs keep their green
    terminal style, and code inside sentences keeps its plain style.
47. Session 3, section 3 opens with the finished console's screenshot, then "Get
    the files" and a teal box headed "Now open the files": put both files in one
    folder, open the folder in VS Code, open `cipher_console.py`, and run it
    unchanged to see the starter's three lines. The box names the two errors a
    student may hit instead (`No module named 'letters'`, `No module named
    'pygame'`) and what each means; both were checked by real runs. The teacher
    panel says to keep the starter closed until section 3, since it holds the
    answer to section 2, and to do the box together on the projector.
48. Session 3, a short lesson on dictionaries before step 3 of the console
    ("Before step 3: dictionaries", about five minutes of the console's 30). Students
    type `dict_tour.py` in three pieces, predicting before each run: a dictionary of
    code names and a lookup (`otter`), a dictionary whose values are lists, using
    two real entries from `letters.py` (`pictures["l"]`), and a missing key
    (`KeyError: 'dee'`). Step 3 now says `SHAPES` is a dictionary like `pictures`,
    and the MESSAGE rules point back to `code_names["dee"]`. The build checks the
    `pictures` entries match `letters.py`, and crosscheck runs `dict_tour.py`. The
    Extras page on breaking the cipher now builds on this lesson.
49. Session 3, a short lesson on a loop inside a loop, after the dictionary lesson
    and before step 3 ("Before step 3: a loop inside a loop"). Students type
    `grid_tour.py` in two pieces, predicting before each run: a row loop with a col
    loop inside it, printing `row 0 col 0` to `row 1 col 2` (outer and inner loop,
    2 × 3 = 6 lines), then the opener's accumulator inside the outer loop to print
    a 3 by 4 grid of `#`. It ends by saying `draw_letter` uses the same two loops
    over a letter's 5 by 3 grid. Crosscheck runs `grid_tour.py`. The teacher panel
    says both lessons come out of the console's 30 minutes and step 4 is what
    slips; the letters Extras page now points back to `grid_tour.py`.
50. Session 3's dictionary lesson now ends with `.get`, the safe way to look up a key.
    After `print(code_names["dee"])` stops with `KeyError: 'dee'`, students replace
    that line with `print(code_names.get("dee", "no code name"))` and predict the
    run: no error, and `no code name` prints. `dict_tour.py` holds the final
    version; crosscheck runs it and also runs the square-bracket version, so both
    the `KeyError` and the `.get` output are checked.
51. Code blocks are light again, for projection in a lit room. The dark VS Code
    background washed out on the classroom wall, so every Python block is now on
    white, colored with the hues of VS Code's light theme, each darkened to at
    least 7:1 contrast on white (checked in the build notes): keywords purple,
    `def` and `True` blue, functions brown, classes and modules teal, variables dark
    blue, constants mid blue, strings dark red, numbers dark green, comments green.
    Screen and print now use the same colors. The session 1 trace page's line
    highlights are back to their light tints, and `wed01_worksheet.pdf` was
    rendered again.
52. Bigger code for projection. Code blocks and outputs go from 15.5px to 19px, a
    little larger than the 18px prose. The page column widens from 900px to 1080px
    to give them room; paragraphs and list items keep their 72ch cap, so prose lines
    do not get longer. Phones keep 15px code, and print keeps 15.5px, so the
    worksheet PDF is unchanged. At a 1280px-wide screen, 6 of 195 blocks scroll
    sideways (lines of 89 characters or more), about the same as before.
53. Session 4 replaced. "Ciphers that move letters" (rail fence and route cipher) is
    gone; its page is deleted and `transposition.py` moved to `retired/`. The new
    session 4, "Encrypt or decrypt, in one window" (`wed04_two_way.html`), starts from
    session 3's finished console (downloaded as `two_way_console.py`) and teaches:
    - Opener: a negative key undoes a positive one (`undo_tour.py`, run by the build):
      `-1 % 26` is 25, and 7 and -7 are opposites that add to 0.
    - Step 1: a `mode` variable and a question screen, "do you want to encrypt or
      decrypt", drawn in the console's pixel letters with an E square and a D square,
      painted over the console while `mode` is empty.
    - Step 2: key events (`pygame.KEYDOWN`, `event.key`, `pygame.K_e`, `pygame.K_d`).
      The E and D blocks differ only in `KEY` against `-KEY`.
    - Step 3: decrypt session 3's `dwwdfn dw gdzq`, then swap messages with a partner.
    - Stretch: the space bar brings the question back (`two_way_space.py`).
    The typed lines live in `build/twoway_edits.py`; the build checks that session 3's
    console plus each step gives each answer-key file. `verify_two_way.py` runs the
    programs headless with key presses and takes the screenshots. Standards: 6.NS.C.5
    and 7.NS.A.1.b, retrieved from the Learning Commons Knowledge Graph on 18 October
    2026, plus MP7.
    Knock-on changes: session 6 now explains its slice (`CODE[:digits]`) and
    `"".join()`, which session 4 used to teach; sessions 11 and 12 point to session
    3's window coordinates instead of session 4's grid; the hub's session list,
    lifted rows, nested-gates rule, pygame row and programs table, the pagers on
    sessions 3 and 5 and both Extras pages, and the crack-the-cipher teacher note are
    updated.
54. Session 5 replaced, 18 October. The hashing session ("Your seal, and a real one")
    is gone; `avalanche.py` moved to `retired/` and `wed05_hashing.html` was deleted.
    The new session 5, `wed05_objects.html`, "Making your own objects", teaches
    classes with virtual pets, with no opener: a `Pet` class built in six pieces (empty class, `__init__` and `self`,
    attributes, `feed` and `play`, a `report` method that returns, two pets at once);
    three trace rounds and a four-option quick check; six broken pets; and a brief for
    a creature of the student's own. Design points: methods change attributes
    without printing and `report` returns a line, so every predicted output is the
    whole output; every error message is the real one from a run (broken pet 2 is an
    `UnboundLocalError` on Python 3.11 and later, not a `NameError`); one round has
    `b = a` giving one pet two names; a loop round drives hunger to -2, which the
    stretch exit fixes with an `if` gate; broken pet 6 is `__init__` misspelt with
    single underscores. Page code for the pieces, rounds, check, gate and
    broken pets is read from `pets.py` and from `SNIPPETS` in `verify_pets.py`, so it
    cannot drift from what runs; crosscheck runs `pets.py` and `verify_pets.py`. Classes are now lifted in session 5, so session 11 names session
    5's `Pet` where it introduces `Particle`, its panel's fallback is session 5's class,
    and its lifted list is down to a list of objects and `pygame.draw.lines`. The hub's
    session rows, lifted table, open decisions and programs table follow.
54. Dates re-set from 18 October 2026, with session 4 on Wednesday 21 October:
    4 on 21 Oct, 5 on 28 Oct, 6 on 4 Nov, no class 11 Nov, 7 on 18 Nov, 8 on 25 Nov,
    9 on 2 Dec, 10 on 9 Dec, 13 (the demo) on 16 Dec. Sessions 11 and 12 say "Date to
    be set" until Jonathan decides what to cut or merge. Sessions 1 to 3 keep their
    original dates. Notes that depended on dates moved with them: the Veterans Day
    gap note is now on session 7 (and the hub row sits after session 6), the
    Thanksgiving note is now on session 8 (which also gives out the capstone brief),
    session 9's note is now only the capstone reminder, and the capstone deadline
    reads "start of session 11" with no date.
55. Session 6 replaced, 18 October. "What a program costs" (linear and binary search,
    brute force with `itertools.product`, a timed runtime table) is gone;
    `what_it_costs.py` moved to `retired/` and `wed06_what_it_costs.html` was deleted.
    The new session 6, `wed06_rock_paper_scissors.html`, "Rock, paper, scissors, three
    ways", is built from Jonathan's research note on the concise way to decide the game.
    Opener: session 5's `report` returned its line (talked out), then the nine pairings
    as a table on paper, which sections 2, 3 and 5 check against. Section 2: `winner`
    with if lines and `and`, a nested loop over all nine pairings, and a typo (`rokc`)
    that `else` quietly gives to player 2. Section 3: the rules as a dictionary,
    `BEATS[move1] == move2`, the same nine answers, a `KeyError` for a typo in `move1`
    and a wrong answer for a typo in `move2`. Section 4: `input`, `random.choice`,
    `in` and `not in`, and `rps_game.py`, five rounds with a `while` that asks again
    until the answer is a move, counted with three counters (labelled parts). Section
    5: the moves around a circle (an SVG), `.index`, session 4's negative `%` on a
    circle of three, a table of `(spot1 - spot2) % 3` for every pairing, `winner_clock`
    with a `RESULTS` list, the one-line version, a `ValueError` for a typo in either
    move, and `rps_three_ways.py`, which checks the three versions agree on 9 of 9 and
    drops to 7 with a planted mistake in `BEATS` that section 2's three tests miss.
    Stretch: rock paper scissors lizard Spock with lists as dictionary values and
    `in`, then the `% 5` rule (odd steps win) in laddered hints; the order of the moves
    matters, and swapping spock and lizard drops the check to 11 of 25. Standards:
    7.SP.C.8, MP7, MP8, all already retrieved. The page quotes outputs by running the
    programs at build time; `verify_rps.py` runs the short snippets and errors, plays
    one game with six typed answers (seed 2), and fixes the one `random.choice` run
    (seed 6). `crosscheck.py` runs all seven files.
    Knock-on changes: session 7 no longer leans on the old session 6. Its masthead
    and opener now count the lock's codes and brute force's tries themselves (the
    opener first talks out why session 6 checked every pairing), it explains
    `random.randrange` and the slice it uses to replace one digit, and its retouch
    names session 6's every-pairing check. The hub's session row, lifted rows (slices
    move to session 7), programs table, and the machine-specific timings note follow;
    the sessions table above gets the dates from item 54.
56. Review fixes to session 6, 18 October. The typo examples now have a right answer the
    typo spoils: `winner("rokc", "scissors")` and `winner("rock", "sissors")` both
    return player 2 where rock should win (the first versions, against paper, happened
    to give the right answer). Questions now come before runs in sections 2 and 3;
    `rps_three_ways.py` is downloaded before `winner_clock` is shown, and its typo
    question runs one line at a time; the `random.choice` question asks what is
    certain; the stretch names its function `winner_dict` throughout, defines `!=`, and
    its answer opens with the rule. Sections 3 and 5 are now 15 and 25 minutes. US
    spellings (neighbor, around). Session 7 also explains list slices, a slice that
    starts at a position, and returning two values, which the old session 6 taught,
    and no longer mentions the sweep. README open decision 2 matches the hub.
57. Indent guides in the hints, 26 October: thick dark bars down each step of
    indentation inside the Predict first ladders and the function hint sets, the way
    VS Code shows them (see Verification). The ladders' box is now
    `<div class="predict ladder">` so the rule can find it. No content changes: with the
    guide spans removed every page is what it was, apart from the CSS. Checked in
    Chromium at 1280px and 390px with every reveal open: same page heights, same code
    blocks scrolling sideways. The worksheet has no hints, so its PDF was not
    re-rendered. `make.py` and `crosscheck.py` pass.
58. Indent guides on every code block, 26 October, not only in the hints, the door-trace
    program included. Each guide takes its height from its line and never wraps.
    Checked in Chromium at 1280px and 390px with every reveal open: same page heights,
    same code blocks scrolling sideways. `wed01_worksheet.pdf` re-rendered with
    WeasyPrint and the same fallback fonts as before (DejaVu): the same ten pages, and
    against a render of the old page it differs only in the guide strips. `make.py`
    and `crosscheck.py` pass.
59. A forest added to session 5, 28 October, inspired by the trees lesson on the Making
    Virtual Pets site. Turtle does not run in the classroom's VS Code, so the `Tree`
    keeps its own numbers (`x`, `height`, `leaf_size`) and draws itself in pygame: a
    `pygame.draw.rect` trunk and a `pygame.draw.circle` clump of leaves. `forest.py`
    makes seven trees in a list with a `for` loop and `append`; G grows every tree by
    20 and L gives every tree leaves. New section 4, "A forest of trees" (20 minutes):
    download, read in four tree pieces with predict-first questions (parameters to
    attributes, where `self` and `amount` get their values, why the trunk's top is
    `GROUND - self.height`, the starting heights and the heights after G three times
    and L, with two screenshots), the eighth tree (`range(8)` puts it on the right
    edge at x 640), and two forest rounds (`forest[0].grow(80)` changes one tree; a
    list holding one tree three times, round 3's `b = a` again). Section 5 is now
    "Build your own" (15 minutes): the creature brief as it was, or a new forest brief
    (a new attribute, a new method with a parameter, `draw` uses it, 5 or more trees,
    a key that changes every tree). Broken pets drops from 15 to 10 minutes. Exits,
    the panel's timing, what to watch for, retouch, files and lifted lines follow;
    section references that said 4 now say 5. `pygame.draw.circle` and a list of
    objects are now lifted in session 5, so the hub's lifted table and session 11's
    lifted line no longer list a list of objects there. `verify_forest.py` runs
    `forest.py` headless with the key presses, the eighth tree change and both rounds,
    and saves `build/shots/forest_5.png` and `forest_60.png`; the page reads the
    rounds from its `SNIPPETS`. Run on Python 3.13.18 and pygame 2.6.1; the figures
    are whole-number arithmetic. `make.py` and `crosscheck.py` pass.
60. Window pictures in sessions 11 and 12, 18 November. The figures on these two pages
    were diagrams in the page's colours, so nothing showed what the pygame window looks
    like. `verify_plume.py` now saves the window at frames 40, 70 and 240 and
    `verify_orbit.py` at frames 60 and 1200 (to `build/shots`, when `SHOTS` is set),
    the same way `verify_forest.py` does. Session 11 shows the three plume pictures in
    the section 3 answer, with the counts of yellow, orange and brown trails in each
    frame and a line on how the `color` method picks them. Session 12 shows the two
    orbit pictures in the section 2 answer, above the arrows figure. Both teacher
    panels say where the pictures come from. The diagrams, the programs and every
    quoted output are unchanged. Checked in Chromium at 1280px and 390px with every
    reveal open: no sideways scroll. Run on Python 3.13.18 and pygame 2.6.1.
    `make.py` and `crosscheck.py` pass.
61. Two follow-ups from entry 60, 18 November. (a) The trail in `orbit.py` was a
    one-pixel dark teal line, `(14, 107, 98)`, on a dark background and hard to see in
    the window and in the screenshots. `TEAL` is now `(70, 220, 200)`. The page never
    quoted that line, so only the program and the two orbit screenshots changed; the
    path and every quoted number are the same. (b) Session 11's stretch exit asked
    students to colour each particle by its vertical speed, which the downloaded
    `plume.py` already does, and the page never showed `color` or `draw`. Section 3
    now opens with those two methods, read from `plume.py` by the generator, and a
    predict-first question on which colour `color` returns for a `dy` of -5, 0.5 and 3;
    `verify_plume.py` prints the three answers and `crosscheck.py` checks them. The
    stretch exit now asks students to change the `color` method (their own three
    colours and two numbers) before the shock canopy. `plume.py` is unchanged. Reveal
    ids on later pages moved by one. Checked in Chromium at 1280px and 390px: no
    sideways scroll. `make.py` and `crosscheck.py` pass.


25 November 2026: added `advanced_python_review.html`, the Review for Advanced Python
Fall 2026, with its generator `build/review.py`, and a row for it under Extras on the
hub. No other page changed. `make.py` and `crosscheck.py` pass (Python 3.13.18, pygame
2.6.1). Checked in Chromium at 1280px and 390px with every answer open: no sideways
scroll, and no output shows before its button.

25 November 2026: added `extra_codewars.html`, ten problems from Codewars, with its
generator `build/codewars.py`, and a row for it under Extras on the hub. Each problem is
a kata that can be solved with what sessions 1 to 7 taught. The kata titles, ranks and
links were read from codewars.com that day; the task wording, function names, test lines
and answers are this course's own. The build runs every answer with its test lines and
checks each printed line against a value worked out a second way, and `crosscheck.py`
runs them again. No other page changed. `make.py` and `crosscheck.py` pass. Checked in
Chromium at 1280px and 390px with every hint and answer open: no sideways scroll.

25 November 2026, later: every hint on `extra_codewars.html` now shows the function with
blanks to fill in, written `____`, and each hint has fewer blanks than the one before.
Each problem has three hints, and the third has one blank. The blanks are marked inside
the answer in `build/codewars.py`, so a hint is cut from the answer that was run; the
build stops unless the blank counts go down, the last hint has one blank, and every hint
fills back to the answer. Seven hints that spelled out a whole line now say the idea and
leave the code to the blanks. `make.py` and `crosscheck.py` pass.

25 November 2026, later again: the hints on `extra_codewars.html` showed too much of the
method, so the blanks were redone. Hint 1 now shows only the shape of the function, one
blank for every line. Hint 2 fills in the words `for`, `if`, `else` and `return`. Hint 3
fills in the names and the loop line. No hint shows a condition or the value a line
works out; those parts are marked in `build/codewars.py` and stay blank until the
answer. The build stops if a hint shows a marked part, or if a hint does not hide less
than the one before. `make.py` and `crosscheck.py` pass.

25 November 2026, correction: hint captions on `extra_codewars.html` were one fixed
sentence for all ten problems, so problem 1's hints named `for` and "the loop" although
`even_or_odd` has no loop. Each caption is now built from its own function: it lists
only the control words that function has, and counts its own blanks. `build/codewars.py`
also stops the build if a hint sentence or a plan comment says loop, pass or gate about
a function with no `for` or no `if`, or names a control word the function does not use.
All thirty hints were read against their code after the change; one more fault was
found and fixed (problem 9's by-hand question pointed at the wrong pass).

The hint sequence was redone the same day after reading the research listed at the top
of `build/codewars.py` and in the page's teacher panel. Hint 1 gives the idea, then the
plan as comments with a blank for every line of code. Hint 2 says how the idea is used,
then shows only the control words. Hint 3 gives a case to work by hand, then shows the
names; every condition and worked-out value stays blank until the answer. `make.py` and
`crosscheck.py` pass. Checked in Chromium at 1280px and 390px with every hint open.

2 December 2026: added session 14, "Functions that call themselves",
`wed14_recursion.html`, at the end of the course with its date to be set. Generator
`build/day14.py`, built last in `make.py` so the reveal ids on every other page stay as
they were. 90 minutes: opener on `average_of` waiting for `total_of` (10), `countdown.py`
and `countdown_back.py` with the base case and the call order, then the same function
with no base case and its `RecursionError` (20), `circles.py` with one call and
`circles_two.py` with two, 31 circles and the drawing order (25), `tree.py`, a tree of
smaller trees with leaves as the base case and UP and DOWN to change the depth (20),
and `folders.py`, a `Folder` class counted by `count_files`, against a loop that only
reaches two levels (10). Exits, a teacher panel mapped to MP7 and MP8, and the stretch
answer (`count_folders`) in the panel. `verify_recursion.py` runs the code blocks that
are not files, runs the three pygame programs headless while recording every
`pygame.draw` call, presses the keys in `tree.py`, saves the six window pictures in
`build/shots`, and checks the teacher panel's three faults; `crosscheck.py` runs it and
the four terminal programs. The hub gains row 14, a session 14 line under the code rules,
the session 14 files, and "fourteen sessions"; every masthead now reads "of 14", and
session 13's pager links forward to session 14. The Cartridge Ledger text still says
thirteen rows, since session 14 has no date. `make.py` and `crosscheck.py` pass (Python
3.13.18, pygame 2.6.1; `verify_recursion.py` gives the same output on Python 3.12.3).
Checked in Chromium at 1280px and 390px with every answer open: no sideways scroll.

2 December 2026, later: session 14's section 5, "Folders inside folders", is replaced by
"Write your own" (still 10 minutes): `stairs(n)` prints a staircase of stars, with a
short predict on `"*" * 4` first; `add_up(n)` returns the total from 1 to n; and
`draw_bullseye` draws red and white rings by passing its two colours to the next call in
the other order, written into the starter `bullseye_start.py` (finished version
`bullseye.py`). Each has a three-hint ladder ending in a fill-in-the-blanks version; the
generator stops if the blanks no longer fill back to the program file. The paragraph on
why recursive structures are useful moved to the end of section 4. `folders.py` moved to
`retired/`. Exits: middle now includes writing `stairs`, stretch is `add_up` and the
bullseye. The teacher panel gains the missing-`return` `TypeError` and the unswapped
colours (one red disc), both checked by `verify_recursion.py`, and drops the
`count_folders` answer. Hub row 14, code rules and programs table updated. `make.py` and
`crosscheck.py` pass. Checked in Chromium at 1280px and 390px with every hint and answer
open: no sideways scroll.

2 December 2026, later again: section 5's three functions are now written one line at
a time with multiple-choice "What goes next?" questions, in the same style as the
beginner course, in place of the hint ladders. Each question shows the line with one or
two blanks and three choices; a wrong choice says why it does not fit and the right one
shows the finished line and why it is right. The lines that are not asked about are
shown to be typed as they are, so each file reads from the top down, and each function
has a button that shows it whole. New helpers in `build/build.py`: `pick_block` and
`line_picks` (ported from the beginner course's `render.py`), with the matching CSS and
the script change that closes the other choices when one opens. The build stops unless
each right choice fills its blanks to exactly the program's line, at the line number
its label names, and each wrong choice gives something else. Every wrong choice's
explanation was checked by running that version (`verify_recursion.py`). `make.py` and
`crosscheck.py` pass. Checked in Chromium at 1280px and 390px with choices opened: no
sideways scroll, and opening a choice closes the others in its question.

2 December 2026, last: in section 5, `stairs` and `add_up` now show their target output
(labelled "target output", as on the Codewars page) under the description, before the
first question; the bullseye already showed its target picture there. The "Run it"
questions after each function now ask about the calls (how many, and which returns
first) instead of repeating the output. `make.py` and `crosscheck.py` pass.
