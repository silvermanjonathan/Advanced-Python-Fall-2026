"""The course hub, which serves as the site homepage."""

from build import esc
from stds import MAPNOTE, STD

SESSIONS = [
    ("01", "16 Sep", "wed01_cold_read.html", "Cold read, then a style pass",
     "Trace 60 lines of an unfamiliar working program, then rename everything in it. Session 1 also shows where the room is."),
    ("02", "23 Sep", "wed02_return_and_modules.html", "Functions that return a value",
     "return, composition, and splitting a program into your own importable module."),
    ("03", "30 Sep", "wed03_counting.html", "A cipher in a window",
     "The accumulator pattern again, then write a Caesar cipher and put it in a pygame "
     "window."),
    ("04", "21 Oct", "wed04_two_way.html", "Encrypt or decrypt",
     "The session 3 console learns to go both ways: the window asks whether to encrypt "
     "or decrypt, and pressing E or D answers it."),
    ("05", "28 Oct", "wed05_objects.html", "Making your own objects",
     "Write a class, make virtual pets from it, and show that each pet keeps its own "
     "attributes. Then six broken pets to fix, a forest of trees drawn from one class "
     "in a pygame window, and a creature or a forest of your own."),
    ("06", "4 Nov", "wed06_rock_paper_scissors.html", "Rock, paper, scissors, three ways",
     "Decide who wins with if lines and with a dictionary, play the computer, then "
     "decide it by counting steps around a circle with % and check all three versions "
     "on every pairing."),
    ("07", "18 Nov", "wed07_heuristics.html", "Smarter than brute force",
     "Fitness, mutation, selection. Hill climbing, then a small genetic algorithm, then a fair comparison of the two."),
    ("08", "25 Nov", "wed08_monte_carlo.html", "Settling an argument by simulation",
     "Monty Hall: trials, tally, convergence, and a silent bug that produces a stable "
     "wrong answer. Capstone brief issued."),
    ("09", "2 Dec", "wed09_benford.html", "The first digit tells on you",
     "Benford's law on two CSV files, one grown and one invented, with a histogram drawn "
     "in pygame."),
    ("10", "9 Dec", "wed10_markov.html", "Machines that write",
     "A word-pair model trained on a text file, then what the big language models do differently, and what they do the same."),
    ("11", "to be set", "wed11_classes.html", "Objects that remember their own history",
     "Session 5's classes put to work: a list of objects stepped in one loop. A "
     "particle plume with gravity and trails. Capstone sketches due."),
    ("12", "to be set", "wed12_orbits.html", "Orbits",
     "Gravity as acceleration toward a body, and time steps."),
    ("13", "16 Dec", "wed13_demo_day.html", "To be written, then the demo",
     "The first half is not written yet. The second half is the sixty second parent "
     "demo."),
    ("14", "to be set", "wed14_recursion.html", "Functions that call themselves",
     "Recursion: a function that calls itself, and the base case that stops it. "
     "Circles inside circles and a tree made of smaller trees, drawn in pygame, then "
     "three to write: a staircase of stars, a total, and a bullseye."),
]

LIFTED = [
    ("Session 2", "<code>return</code> values, <code>len()</code>, <code>import</code> "
     "of your own module, <code>and</code> to join two comparisons"),
    ("Session 3", "the word accumulator, the empty string, <code>+</code> to join strings, "
     "<code>ord</code> and <code>chr</code>, indexing a string, dictionaries (looking "
     "up a key, <code>KeyError</code>, <code>.get</code>), a loop inside a loop, tuples, and a pygame "
     "window: the event loop, frames, <code>pygame.draw.rect</code>"),
    ("Session 4", "key events (<code>pygame.KEYDOWN</code>, <code>event.key</code>), a "
     "variable that remembers a choice, <code>%</code> with a negative number"),
    ("Session 5", "<code>class</code>, <code>__init__</code>, <code>self</code>, "
     "attributes, methods, <code>pass</code>, a list of objects, "
     "<code>pygame.draw.circle</code>"),
    ("Session 6", "<code>input</code>, <code>import random</code> and "
     "<code>random.choice</code>, <code>in</code> and <code>not in</code> with a list, "
     "<code>.index</code> on a list, <code>ValueError</code>"),
    ("Session 7", "<code>random.randrange</code>, <code>random.random</code>, "
     "<code>sort</code> with a <code>key</code>, a slice of a string"),
    ("Session 8", "<code>random.seed</code> for reproducibility"),
    ("Session 9", "<code>collections.Counter</code>, <code>+=</code>, reading a file "
     "with <code>with open(...) as f:</code>, "
     "<code>try</code> and <code>except</code> with a named error, "
     "<code>csv.DictReader</code>, <code>math.log10</code>, "
     "<code>pygame.draw.line</code>, and a histogram drawn from data"),
    ("Session 10", "<code>collections.defaultdict</code>, tuples as dictionary keys, "
     "<code>.split()</code>, multiple assignment"),
    ("Session 11", "<code>pygame.draw.lines</code>"),
    ("Session 12", "<code>math.sqrt</code> for distance, vector components, a time step"),
    ("Session 14", "recursion: a function that calls itself, the base case, "
     "<code>RecursionError</code>, a fifth value in <code>pygame.draw.circle</code> "
     "for an outline, and a comparison stored in a variable as <code>True</code> or "
     "<code>False</code>, and a string times a whole number (<code>\"*\" * n</code>)"),
]

HELD = [
    ("Nested gates", "Flat <code>if</code> / <code>elif</code> / <code>else</code> "
     "only, all term. Two flat gates in a row beat one nested pair."),
    ("<code>break</code>", "Lifted, but only in session 6 and after, and only where the "
     "loop exit is itself the topic. Before that, every <code>while</code> names its "
     "exit condition."),
    ("Bare <code>except:</code>", "Never. Catch one named error. A bare except hides "
     "bugs you have not met."),
    ("<code>pygame.font</code>", "Not used. Words go in the terminal, visuals go in the "
     "window. The session 3 cipher console draws its letters from squares, because "
     "there the letters are the picture."),
    ("Self-closing windows", "A pygame window never closes itself. "
     "<code>while running:</code>, an <code>event.get()</code> loop, a QUIT listener, "
     "and <code>clock.tick(60)</code>. The same loop in every window."),
    ("A module that prints", "Never. A module holds functions. The program that imports "
     "it does the printing."),
    ("turtle", "Not available in our VS Code setup, so every graphic on this course is "
     "pygame."),
]


def hub():
    """Return the hub page body."""
    b = (
        '<header class="top"><div class="wrap">'
        '<p class="eyebrow">Robofun &middot; Fall 2026 &middot; 110 West End Avenue</p>'
        "<h1>Advanced Python</h1>"
        '<p class="sub">A course about the machine underneath. You will read code '
        "before you run it, measure what a program costs instead of guessing, and build three things that look hard from the outside: a cipher you can watch in a window, a simulation that settles an argument, a program that writes sentences.</p>"
        '<div class="dates"><span class="pill"><b>Wednesdays</b> 16 Sep to 16 Dec 2026, '
        '14 sessions</span><span class="pill"><b>Time</b> 4:00 to 5:30</span>'
        '<span class="pill"><b>Grades</b> 5 to 8</span>'
        '<span class="pill"><b>Demo day</b> 16 December</span></div>'
        "</div></header>\n"
    )

    b += "<h2>The fourteen sessions</h2>"
    b += '<div class="grid">'
    for n, d, href, title, sub in SESSIONS:
        b += (
            f'<div class="row"><span class="n">{esc(n)}</span>'
            f'<span class="d">{esc(d)}</span>'
            f'<span class="t"><a href="{href}">{esc(title)}</a>'
            f'<span class="s">{esc(sub)}</span></span></div>'
        )
        if n == "06":
            b += (
                '<div class="row off"><span class="n">&middot;</span>'
                '<span class="d">11 Nov</span>'
                '<span class="t">No class, Veterans Day'
                '<span class="s">Fourteen Wednesdays fall in the term. This is the one '
                "that comes out. Session 7 comes straight after the two week gap.</span>"
                "</span></div>"
            )
    b += "</div>"
    b += (
        '<div class="flag"><b>Two dates to confirm against Robofun\'s closure list '
        "before this syllabus goes to parents.</b> 30 September falls in the "
        "intermediate days of Sukkot, which some Upper West Side programs skip. "
        "25 November, session 8, is the day before Thanksgiving, and attendance is "
        "usually light. Session 8 gives out the capstone brief, so anyone away needs to "
        "read it from that page.</div>"
    )
    b += (
        "<h2>Extras</h2>"
        "<p>Pages outside the fourteen sessions, for any time after the session they "
        "build on.</p>"
        '<div class="grid"><div class="row extra"><span class="n">+</span>'
        '<span class="d">after session 3</span>'
        '<span class="t"><a href="extra_crack_caesar.html">Break a Caesar cipher by '
        "counting letters</a>"
        '<span class="s">Count the letters of a coded message, turn the most common one '
        "into a key, and decode it without trying every key. Teaches building a dictionary "
        "one key at a time and <code>collections.Counter</code> first, then uses them with "
        "<code>shift_by</code> from session 3. About 40 minutes.</span></span></div>"
        '<div class="row extra"><span class="n">+</span>'
        '<span class="d">after session 3</span>'
        '<span class="t"><a href="extra_letters.html">How letters.py draws a letter</a>'
        '<span class="s">The dictionary of letter pictures from the cipher console, '
        "read line by line: two indexes, two loops one inside the other, and a gate. "
        "About 30 minutes.</span></span></div>"
        '<div class="row extra"><span class="n">+</span>'
        '<span class="d">after session 6</span>'
        '<span class="t"><a href="extra_codewars.html">Ten problems from Codewars</a>'
        '<span class="s">Ten short functions to write, each one a kata from '
        "codewars.com that can be solved with what sessions 1 to 7 taught: remainders, "
        "accumulators, string building, dictionaries, rock paper scissors, and a Caesar "
        "cipher with the key 13. Each has test lines, a target output, three hints "
        "that go from the idea to a part-written function with blanks to work out, and "
        "an answer.</span></span></div>"
        '<div class="row extra"><span class="n">+</span>'
        '<span class="d">two openers</span>'
        '<span class="t"><a href="advanced_python_review.html">Review for Advanced '
        "Python Fall 2026</a>"
        '<span class="s">A short review in two parts, for the first 10 minutes of two '
        "class sessions. Read a short program, say what it will print, then check. "
        "Most of the questions are on dictionaries, remainders, functions and "
        "strings.</span></span></div>"
        "</div>"
    )

    b += "<h2>What this course is for</h2>"
    b += (
        "<p>A model can write code for you. What it cannot do is tell you whether the code is right, what it "
        "will cost to run, or why it produced the number it produced. Those are the "
        "skills this course is about.</p>"
        "<p>So the order is always the same. Read it, trace it, then run it. Every page "
        "asks you to predict the output before you see it, because a prediction you got "
        "wrong teaches you something and a program you watched run does not.</p>"
        "<p>Three sessions are built around a wrong answer. In session 7 the fancier method loses. In session 11 five lists fall out of step. In session 8 a program settles on 0.5540 when the true value is 0.6667, with no error message anywhere, and finding out why is the point of that session.</p>"
    )

    b += "<h2>What this course assumes</h2>"
    b += (
        "<p>This course assumes the list below and teaches everything else in class. It does not assume you took any particular class before "
        "this one. Where a session needs an idea from an earlier session, that session "
        "says which one and re-derives it.</p>"
        "<p>You should already be able to read and write these. You do not need to be "
        "fast at them.</p>"
        '<ul class="tight">'
        "<li>Variables, and reassigning one.</li>"
        "<li><code>print</code>, and an f-string like <code>f\"total {n}\"</code>.</li>"
        "<li><code>if</code>, <code>elif</code>, <code>else</code>, and comparisons.</li>"
        "<li><code>for i in range(n):</code>, and a counter or a running total inside "
        "a loop.</li>"
        "<li>A list, and reading one item out of it with <code>values[i]</code>.</li>"
        "<li><code>def</code> with parameters, even if your functions have only ever "
        "printed.</li>"
        "</ul>"
        "<p>Everything else is taught during the term and is listed below. "
        "<code>return</code> values, dictionaries, files, and classes are all treated "
        "as new.</p>"
        "<p>No mathematics beyond grade 5 arithmetic is assumed either. Four things the "
        "course needs are taught in the session that first uses them, and none of them "
        "is assumed on the way in:</p>"
        "<table><tr><th>Introduced in</th><th>What, and how far it goes</th></tr>"
        "<tr><td>Session 3</td><td>Ciphers, taught from the start: what a Caesar cipher does, "
        "and the words plaintext, ciphertext, and key. Students encode by hand before "
        "any code.</td></tr>"
        "<tr><td>Session 9</td><td>Logarithms, only as far as \"what power of ten "
        "gives this number\". The calculator does the arithmetic.</td></tr>"
        "<tr><td>Session 11</td><td>Splitting a speed and an angle into an across "
        "amount and an up amount. Presented as a tool, with a squares check students "
        "can verify themselves.</td></tr>"
        "<tr><td>Session 12</td><td>The Pythagorean theorem, stated plainly as the "
        "distance rule.</td></tr>"
        "</table>"
        '<div class="flag"><b>If session 1 goes badly for a third of the room, the '
        "course is mispaced, not the room.</b> Advanced enrollment at an after-school "
        "program is usually chosen by a parent rather than verified against a skill "
        "check, and the grade band here is 5 to 8. Session 1 is built as a diagnostic "
        "for exactly this reason: it uses only the list above, so what it measures is "
        "tracing. Slow sessions 2 and 3 if the tracing is not there.</div>"
    )

    b += "<h2>Code rules</h2>"
    b += (
        "<p>Version 1, dated 12 September 2026. If you are holding a page that "
        "contradicts this list, this list wins.</p>"
    )
    b += "<h3>Opened this term, session by session</h3>"
    b += "<table><tr><th>From</th><th>Now allowed</th></tr>"
    for when, what in LIFTED:
        b += f"<tr><td>{esc(when)}</td><td>{what}</td></tr>"
    b += "</table>"
    b += (
        "<p>Session 1 uses nothing beyond the prerequisites above, on purpose, so the "
        "cold read measures tracing rather than new syntax.</p>"
    )
    b += "<h3>Still closed, or closed on purpose</h3>"
    b += "<table><tr><th>Rule</th><th>Why</th></tr>"
    for rule, why in HELD:
        b += f"<tr><td>{rule}</td><td>{why}</td></tr>"
    b += "</table>"

    b += "<h2>The Cartridge Ledger</h2>"
    b += (
        "<p>One printed card for the whole term, not one per session. Thirteen rows, one "
        "per Wednesday, each with room for the date, the thing you built, and one line in "
        "your own handwriting on what you would tell someone else about it.</p>"
        "<p>There are seven days between sessions and nothing survives on the machines, "
        "so the card is the only thing that carries from week to week. Bring it every "
        "time. It gets stamped at the door.</p>"
        "<p>Thirteen stamps is a full card. Bring the full card to the demo on "
        "16 December.</p>"
    )

    b += "<h2>Capstone</h2>"
    b += (
        "<p>The capstone runs from session 8 to the demo, not as a session of its own. "
        "The brief goes out in session 8, on 25 November, and the sketch is due at the "
        "start of session 11, whose date is still to be set. There "
        "is no separate build session: the capstone is an addition to one of the two "
        "programs the course gives you in sessions 11 and 12, the particle plume or the "
        "orbit, and it is built inside those two sessions' stretch exits and shown at "
        "the demo on 16 December.</p>"
        "<p>Before any code: one page on paper with a hand drawn screen, every player "
        "action, everything on screen that is not the player, how score is kept, both "
        "ways the program can end, and then pseudocode in English. No sketch means no "
        "build. Session 8's page carries the four yes-or-no checks it is judged by.</p>"
    )

    b += "<h2>Standards</h2>"
    b += (
        "<p>All 29 codes below were retrieved from the CASE Network through the Learning "
        "Commons Knowledge Graph, 27 of them on 12 September 2026 and 6.NS.C.5 and "
        "7.NS.A.1.b on 18 October 2026, and each statement is quoted in "
        "full apart from the two deviations named under the table. Each session maps to "
        "at most three.</p>"
    )
    b += "<table><tr><th>Code</th><th>Statement</th></tr>"
    for c in sorted(STD, key=lambda k: (k.startswith("MP"), k)):
        b += f'<tr><td class="std">{esc(c)}</td><td>{esc(STD[c])}</td></tr>'
    b += "</table>"
    b += MAPNOTE
    b += (
        '<div class="flag"><b>On New York and CSTA.</b> The Learning Commons graph '
        "carries Common Core and state-adopted frameworks. It returned nothing for New "
        "York's Computer Science and Digital Fluency codes, and it rejects CSTA as a "
        "jurisdiction outright. So the anchor here is the Common Core mathematics "
        "framework, which is the national option. No CSTA or New York code appears "
        "anywhere on this site, because none could be verified. Paste the codes you want "
        "and they can be added with the usual verification flags.</div>"
    )

    b += "<h2>Open decisions</h2>"
    b += (
        "<p>These are built one way and can be built the other. Each one is a real "
        "choice, not an oversight.</p>"
        "<table><tr><th>Decision</th><th>Built as</th><th>If you change it</th></tr>"
        "<tr><td>Are classes lifted?</td><td>Yes, from session 5</td>"
        "<td>Session 5 goes, and sessions 11 and 12 restructure around functions plus "
        "parallel lists, so the plume and the orbit both go. All three sessions would "
        "need replacing.</td>"
        "</tr>"
        "<tr><td>Environment</td><td>VS Code throughout, pygame for all graphics</td>"
        "<td>Sessions 3, 4, 9, 11, 12, and 14 need pygame on the machines. Sessions 1, 2, 5 to "
        "8, and 10 are terminal only and run anywhere.</td></tr>"
        "<tr><td>Theme</td><td>None.</td>"
        "<td>Sessions 3 and 4 are both about ciphers and could share one theme. Sessions 5 to 12 would not.</td></tr>"
        "<tr><td>Data files</td><td>Three needed on disk</td>"
        "<td><code>honest_ledger.csv</code>, "
        "<code>cooked_ledger.csv</code>, <code>corpus.txt</code>. All three are generated "
        "by scripts in the repo, so nothing needs fetching over the network. Each has a "
        "download button on the page of the session that uses it.</td></tr>"
        "<tr><td>Capstone sketch deadline</td><td>Session 11, date to be set</td>"
        "<td>It comes after session 9, the histogram window, because the sketch "
        "describes a window. The build lives in the session 11 and 12 stretch "
        "exits.</td></tr>"
        "</table>"
    )

    b += "<h2>Programs in this repo</h2>"
    b += (
        "<p>Every output printed on these pages came from running these files on Python "
        "3.12.3, with pygame 2.6.1 for the sessions that open a window, verified headless.</p>"
        "<table><tr><th>File</th><th>Session</th></tr>"
        "<tr><td><code>sweep_report.py</code>, <code>gate_log.py</code></td>"
        "<td>1</td></tr>"
        "<tr><td><code>sweep_tools.py</code>, <code>sweep_report2.py</code>, "
        "<code>print_the_return.py</code>, <code>sweep_tools_more.py</code>, "
        "<code>sweep_report3.py</code>, <code>first_over_enumerate.py</code></td>"
        "<td>2</td></tr>"
        "<tr><td><code>accumulators.py</code>, "
        "<code>hide_letters.py</code>, <code>caesar_encode.py</code>, <code>trace_shift_by.py</code>, <code>dict_tour.py</code>, <code>grid_tour.py</code>, <code>letters.py</code>, "
        "<code>cipher_console_starter.py</code>, <code>cipher_console_step1.py</code>, "
        "<code>cipher_console_step2.py</code>, <code>cipher_console_step3.py</code>, "
        "<code>cipher_console.py</code>, "
        "<code>cipher_console_replay.py</code>, <code>verify_console.py</code></td>"
        "<td>3</td></tr>"
        "<tr><td><code>counter_tour.py</code>, <code>caesar_crack.py</code>, "
        "<code>letters_tour.py</code>, <code>verify_letters.py</code></td>"
        "<td>Extras, after 3</td></tr>"
        "<tr><td><code>undo_tour.py</code>, <code>two_way_step1.py</code>, "
        "<code>two_way_step2.py</code>, <code>two_way_console.py</code>, "
        "<code>two_way_space.py</code>, <code>verify_two_way.py</code></td><td>4</td></tr>"
        "<tr><td><code>pets.py</code>, <code>verify_pets.py</code>, <code>forest.py</code>, "
        "<code>verify_forest.py</code></td><td>5</td></tr>"
        "<tr><td><code>rps_if.py</code>, <code>rps_dict.py</code>, <code>rps_game.py</code>, "
        "<code>rps_clock.py</code>, <code>rps_three_ways.py</code>, <code>rps_spock.py</code>, "
        "<code>verify_rps.py</code></td><td>6</td></tr>"
        "<tr><td><code>smarter_than_brute.py</code></td><td>7</td></tr>"
        "<tr><td><code>monty_hall.py</code></td><td>8</td></tr>"
        "<tr><td><code>make_data.py</code>, <code>read_ledger.py</code>, <code>safe_count.py</code>, "
        "<code>benford.py</code>, <code>benford_histogram.py</code></td><td>9</td></tr>"
        "<tr><td><code>markov.py</code>, <code>corpus.txt</code></td><td>10</td></tr>"
        "<tr><td><code>sparks_parallel.py</code>, <code>plume.py</code>, "
        "<code>verify_plume.py</code></td><td>11</td></tr>"
        "<tr><td><code>orbit.py</code>, <code>verify_orbit.py</code>, "
        "<code>verify_orbit_band.py</code></td><td>12</td></tr>"
        "<tr><td><code>countdown.py</code>, <code>countdown_back.py</code>, "
        "<code>circles.py</code>, <code>circles_two.py</code>, <code>tree.py</code>, "
        "<code>stairs.py</code>, <code>add_up.py</code>, <code>bullseye_start.py</code>, "
        "<code>bullseye.py</code>, <code>verify_recursion.py</code></td><td>14</td></tr>"
        "</table>"
    )

    b += (
        '<nav class="pager"><span class="none">&nbsp;</span>'
        '<a href="wed01_cold_read.html">Start with session 1 &rarr;</a></nav>\n'
    )
    return b
