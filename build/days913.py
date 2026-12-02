"""Sessions 8 to 13."""

import base64
import os

from build import code, downloads, masthead, output, pager, reveal
from days38 import exits
from stds import panel
import figs1112 as figs


_SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots")


def _plume_color_and_draw():
    """Return the color and draw methods of plume.py, exactly as the file has them."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, "plume.py")) as f:
        text = f.read()
    start = text.index("    def color(self):")
    return text[start:text.index("\n\n\ndef make_plume", start)]


def _window_shots(shots):
    """Return screenshots of an 800 by 600 pygame window, side by side, each with a caption.

    shots is a list of (file name in build/shots, alt text, caption).
    """
    cells = []
    for name, alt, caption in shots:
        with open(os.path.join(_SHOTS, name), "rb") as f:
            data = base64.b64encode(f.read()).decode()
        cells.append(
            '<div style="flex:1 1 300px; min-width:0">'
            f'<img src="data:image/png;base64,{data}" alt="{alt}" width="800" height="600" '
            'style="display:block; width:100%; height:auto; border:2px solid var(--rule); '
            'border-radius:6px">'
            f'<p style="margin:8px 0 0">{caption}</p></div>'
        )
    return (
        '<div style="display:flex; flex-wrap:wrap; gap:16px; margin:10px 0 18px">'
        + "".join(cells)
        + "</div>"
    )

CAPSTONE = (
    '<section class="panel" style="border-left-color:var(--ochre-line);background:var(--ochre-tint)">'
    "<h2>Capstone</h2>"
    "<p>The capstone runs from today to 16 December. It is not a session of its own. Before any "
    "code is written, one page on paper is required, and it is the same page for "
    "everyone:</p>"
    '<ul class="tight">'
    "<li>A sketch of the screen, drawn by hand, with the edges marked.</li>"
    "<li>What the player can do. Every key, every click.</li>"
    "<li>What is on screen that is not the player, and what happens when they touch.</li>"
    "<li>How score or state is kept, and where it is displayed.</li>"
    "<li>How it ends. Both ways: winning and losing.</li>"
    "<li>Then pseudocode, in English, before any Python.</li>"
    "</ul>"
    "<p>Sketches are due at the start of session 11. No sketch means no build.</p>"
    "<p>What you build on is fixed, so the sketch describes something real. In sessions "
    "11 and 12 you get two working programs with moving objects and gravity: a plume of "
    "particles, and a ship going round a planet. Your capstone is what you add to one of "
    "them, and the sketch page describes that addition. A fuel budget and a target orbit. "
    "A second planet. A vent that fires when a key is pressed and scores every particle "
    "that clears a line. Anything that gives the player something to do and a way to win "
    "or lose.</p>"
    "<h3>How it is judged</h3>"
    '<ul class="tight">'
    "<li>It runs, and the window closes only when you close it.</li>"
    "<li>At least one thing on screen answers a key or a click, and you can point at the "
    "line that does it.</li>"
    "<li>It can end, at least one way, and the ending prints to the terminal.</li>"
    "<li>Your sixty second demo names one bug you fixed and how you found it.</li>"
    "</ul>"
    "<p>Four items. Each is yes or no. Four yes is a finished capstone.</p>"
    "<h3>Where the time is</h3>"
    "<p>Session 9: the Benford histogram, a window that draws data. Your sketch "
    "describes a window like it, so bring questions about the sketch. Session 11: sketch handed in "
    "at the start. You get the plume, the stretch exit is the first capstone addition, "
    "and in the last five minutes you say which program you are extending and what the "
    "first addition is. Session 12: you get the orbit, and the stretch exit is a fuel "
    "budget and a target. Session 13: the parent demo, in the last 45 minutes. There is "
    "no separate build session, so the addition has to be small enough to finish inside "
    "two stretch exits.</p>"
    "</section>\n"
)


def day08():
    """Session 8: Monte Carlo and Monty Hall."""
    b = masthead(
        "08",
        "Settling an argument by simulation",
        "Wednesday 25 November 2026",
        "There is a probability question that fooled a great many mathematicians in "
        "1990. You are not going to argue about it. You are going to run it a hundred "
        "thousand times and read the answer off the screen.",
    )
    b += (
        '<div class="flag"><b>Day before Thanksgiving.</b> Attendance is usually light. '
        "The capstone brief is on this page, so anyone away today can read it here.</div>"
    )
    b += '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Last week, hill climbing opened a seven digit lock in about 170 tries "
        "where brute force needed 4.7 million. On paper, two things: what information "
        "did <code>score</code> give the climber, and why did we insist on five runs "
        "rather than one?</p>"
    )
    b += reveal(
        "Both answers before you click.",
        "<p>The score said how many positions were right, so each guess told the climber seven things instead of one. And five runs because a method that starts from a random place has "
        "a spread, not a single running time. Ours ran from 50 to 238.</p>"
        "<p>Keep the word spread. Today is about how a spread narrows as you run more trials.</p>",
    )

    b += '<h2><span class="num">2</span>The problem<span class="mins">15 minutes</span></h2>'
    b += (
        "<p>Three doors. One prize. You pick a door. The host, who knows where the prize "
        "is, opens a different door that does not have the prize behind it. You may keep "
        "your door or switch to the remaining one.</p>"
        "<p>Vote as a room, out loud, before any code. Write the vote count on the "
        "board. You will come back to it.</p>"
    )
    b += (
        '<div class="predict"><b>State a model first.</b> Write down the probability you '
        "think staying wins, and the probability switching wins. Two numbers between 0 "
        "and 1. They should add to 1. Everyone commits in writing before the program "
        "runs.</div>"
    )

    b += '<h2><span class="num">3</span>One game, in code<span class="mins">20 minutes</span></h2>'
    b += code(
        '''def one_game(switch):
    """Play one game. Return 1 for a win, 0 for a loss."""
    prize = random.randrange(3)
    pick = random.randrange(3)

    opened = -1
    for door in range(3):
        if door != prize:
            if door != pick:
                opened = door

    if switch:
        for door in range(3):
            if door != pick:
                if door != opened:
                    pick = door

    if pick == prize:
        return 1
    return 0''',
        "monty_hall.py, first draft",
    )
    b += reveal(
        "Why does the host's loop need both gates, and what happens when your first "
        "pick is already the prize?",
        "<p>The host may not open the prize door and may not open your door, so both gates are needed. When your pick is the prize, two doors qualify and "
        "the loop keeps the later one. That is fine, because a real host could open "
        "either.</p>"
        "<p>Read the switch block too. It looks reasonable. Section 5 comes back to it.</p>",
    )

    b += '<h2><span class="num">4</span>Run it until it settles<span class="mins">20 minutes</span></h2>'
    b += reveal(
        "A hundred games, switching. How many wins?",
        output("one hundred games, switching:\n  55 wins out of 100")
        + "<p>55 out of 100. If switching really wins two thirds of the time you would "
        "expect about 67, so either the model is wrong or a hundred games is too few. "
        "Run more. Same seed both ways, so both columns play identical games.</p>"
        + output(
            """does it settle down?
  trials    stay wins    stay rate    switch wins    switch rate
  10        4            0.4000       5              0.5000
  100       33           0.3300       55             0.5500
  1000      327          0.3270       526            0.5260
  10000     3378         0.3378       5537           0.5537
  100000    33318        0.3332       55402          0.5540""",
            "output from the broken version",
        )
        + "<p>Read the last row. Staying settles on 0.3332, which is one third. "
        "Switching settles on 0.5540, which is not two thirds and not one half. It is "
        "not anything. When a number settles on a value that matches nothing you can explain, suspect a bug before you suspect a surprise.</p>",
    )
    b += (
        '<div class="bug"><b>This is the session\'s bug hunt.</b> The program above is '
        "the broken one. It has no traceback, it never crashes, and it produces a steady wrong answer to four decimal places. Your model says switching "
        "wins two thirds of the time, or 0.6667. The program says 0.5540. One of them is "
        "wrong and you have to find out which.</div>"
    )

    b += '<h2><span class="num">5</span>Find it<span class="mins">15 minutes</span></h2>'
    b += (
        "<p>The broken switch block is four lines and looks reasonable:</p>"
    )
    b += code(
        """    if switch:
        for door in range(3):
            if door != pick:
                if door != opened:
                    pick = door"""
    )
    b += reveal(
        "Trace it by hand with prize 0, pick 1, opened 2. Follow <code>pick</code> "
        "through all three passes of the loop.",
        "<p>Pass door=0: 0 is not 1 and 0 is not 2, so <code>pick</code> becomes 0. "
        "Correct so far. Pass door=1: the test is now <code>1 != pick</code>, and "
        "<code>pick</code> is 0, so it passes, and 1 is not 2, so <code>pick</code> "
        "becomes 1 again. Pass door=2: blocked by <code>opened</code>. Final "
        "<code>pick</code> is 1, the door you started on. It never switched.</p>"
        "<p>The loop writes to the variable it is testing. Fix it by working out the "
        "target first and assigning once, after the loop.</p>"
        + code(
            """    if switch:
        target = pick
        for door in range(3):
            if door != pick:
                if door != opened:
                    target = door
        pick = target"""
        )
        + output(
            """one hundred games, switching:
  67 wins out of 100

  trials    stay wins    stay rate    switch wins    switch rate
  10        4            0.4000       6              0.6000
  100       33           0.3300       67             0.6700
  1000      327          0.3270       673            0.6730
  10000     3378         0.3378       6622           0.6622
  100000    33318        0.3332       66682          0.6668

the model says stay 1/3 and switch 2/3:
  1/3 = 0.3333
  2/3 = 0.6667""",
            "verified output, fixed version",
        )
        + "<p>0.3332 and 0.6668, against 0.3333 and 0.6667. Now the two columns add to "
        "exactly 100000, because with the same seed every game that staying lost, "
        "switching won.</p>"
        "<p>Look at the 10-trial row: 0.4 and 0.6. Ten games tells you almost nothing. The answer appears as the number of trials grows, and the model and the measurement agree in the last row.</p>",
    )
    b += CAPSTONE
    b += exits(
        "You committed a written model, ran a hundred games, and can explain why the "
        "host is not allowed to open your door or the prize door.",
        "Floor, plus the convergence table out to 10000 trials, plus you found the "
        "switch bug by tracing rather than by being told.",
        "Middle, plus run it with four doors and then five, work out the switching "
        "probability for each, and state the general rule. Then explain why it converges "
        "to two thirds with three doors but the advantage shrinks as doors are added.",
    )
    b += panel(
        ["7.SP.C.6", "7.SP.C.7", "7.SP.C.5"],
        "<p>10 opener, 15 the problem and the vote, 20 reading the code, 20 running and "
        "the table, 15 the bug hunt, 10 capstone brief. That is 90 with no slack. If "
        "section 3 runs long, take the minutes from section 4 by running the table on "
        "the projector once rather than on every machine. The written model has to happen before any code runs, because the whole session compares the model against the run, and the capstone "
        "brief has to be read aloud, because today is the day before Thanksgiving and "
        "anyone away will only have the page.</p>",
        "<p>Some of the room will refuse the two thirds answer even after the "
        "simulation. That is the correct historical reaction and you should say so. Do "
        "not argue them into it. Have them run 100000 trials themselves.</p>"
        "<p>The bug is the most valuable thing here and it is tempting to skip it for "
        "time. Do not. A silent bug that produces a stable, plausible, wrong number is "
        "exactly what they will hit in their capstones, and 0.5540 is a much better "
        "teacher than any traceback.</p>"
        "<p>Standard <span class=\"std\">7.SP.C.7</span> asks students to explain "
        "sources of discrepancy when a model and the observed frequencies disagree. "
        "This session is that standard almost word for word, with the discrepancy "
        "supplied by a real bug.</p>",
        retouch=(
            "Session 7's five-runs-not-one discipline and the idea of a spread. Also "
            "session 7's fixed seed, which becomes load-bearing here: the same seed is "
            "what makes the stay and switch columns comparable."
        ),
        extras=(
            "<h3>Files</h3><p><code>monty_hall.py</code>, seeded with 1963. Both the "
            "broken and fixed figures on this page were produced by running it, and are "
            "reproducible with that seed.</p>"
            "<h3>Lifted this week</h3><p><code>random.seed</code> for reproducibility, "
            "<code>random.randrange</code>, booleans as function arguments.</p>"
        ),
    )
    b += pager(
        ("wed07_heuristics.html", "Session 7: smarter than brute force"),
        ("wed09_benford.html", "Session 9: the first digit"),
    )
    return b


def read_ledger_source():
    """Return read_ledger.py without its docstring, as shown on the page."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    text = open(os.path.join(root, "read_ledger.py")).read()
    return text[text.find("import csv"):].rstrip("\n")


def safe_count_source():
    """Return safe_count.py without its docstring, as shown on the page."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    text = open(os.path.join(root, "safe_count.py")).read()
    return text[text.find("import csv"):].rstrip("\n")


def safe_count_output():
    """Return what safe_count.py prints, as quoted on the page."""
    return (
        "600\n"
        "no file called honest_ledger.cvs, so there is nothing to count\n"
        "0\n"
        "the program is still running"
    )


def read_ledger_output():
    """Return what read_ledger.py prints, as quoted on the page."""
    return (
        "{'source': 'fibonacci', 'amount': '1'}\n"
        "{'source': 'fibonacci', 'amount': '1'}\n"
        "{'source': 'fibonacci', 'amount': '2'}\n"
        "rows read: 600"
    )


def day09():
    """Session 9: Benford's law on real data."""
    b = masthead(
        "09",
        "The first digit tells on you",
        "Wednesday 2 December 2026",
        "Numbers that grow on their own start with 1 about thirty percent of the time "
        "and with 9 about five percent. Numbers people invent do not. Today you read two "
        "files and work out which one was made up.",
    )
    b += (
        '<div class="flag"><b>Capstone sketches are due at the start of session '
        "11.</b> If you have a question about the sketch, ask it after the histogram: "
        "the histogram is a window, and the sketch describes a window.</div>"
    )
    b += '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Write down a list of ten amounts of money, as if you were filling in an "
        "expenses form and inventing the numbers. Anything from 100 to 9999. Do it "
        "quickly and do not think about it.</p>"
        "<p>Now circle the first digit of each one. As a room, tally how many 1s, how "
        "many 2s, and so on up to 9. Put the tally on the board and leave it there.</p>"
    )

    b += '<h2><span class="num">2</span>Two files<span class="mins">30 minutes</span></h2>'
    b += (
        "<p>Both files hold 600 amounts in a column called <code>amount</code>. One was "
        "built from Fibonacci numbers and powers of two, which are quantities that grow "
        "by multiplying. The other is 600 numbers picked at random between 100 and 9999, "
        "which is what invented figures look like.</p>"
    )
    b += "<h3>Reading a file</h3>"
    b += (
        "<p>This is the first program in the course that reads a file. The file has to "
        "be in the same folder as your program. Download both files into the folder "
        "where you save your programs.</p>"
    )
    b += downloads("honest_ledger.csv", "cooked_ledger.csv")
    b += "<p>Here is the smallest program that opens one and looks inside.</p>"
    b += code(read_ledger_source(), "read_ledger.py")
    b += (
        "<p>Three new pieces:</p>"
        '<ul class="tight">'
        "<li><code>with open(\"honest_ledger.csv\", newline=\"\") as f:</code> opens "
        "the file and names it <code>f</code>. When the indented lines under it are "
        "finished, Python closes the file for you. <code>newline=\"\"</code> is what the "
        "<code>csv</code> module asks for; leave it in.</li>"
        "<li><code>csv.DictReader(f)</code> reads the file one row at a time. The first "
        "line of the file, <code>source,amount</code>, gives the column names.</li>"
        "<li>Each <code>row</code> is a dictionary, the same kind of thing as "
        "<code>SHAPES</code> in session 3's <code>letters.py</code>: it stores each value "
        "under a name called a key. The column name is the key, so "
        "<code>row[\"amount\"]</code> is the amount on that row.</li>"
        "</ul>"
    )
    b += reveal(
        "What does the first <code>print(row)</code> show? Look at the first two lines "
        "of the file: <code>source,amount</code> and then <code>fibonacci,1</code>.",
        output(read_ledger_output())
        + "<p>Each row is a dictionary with two keys. Look at the quotes round the "
        "<code>'1'</code>: every value comes out of the file as text, not as a number. "
        "That is why <code>leading_digit</code> below takes text and looks at its "
        "characters.</p>"
        "<p>If Python stops with <code>FileNotFoundError: [Errno 2] No such file or "
        "directory</code>, the CSV is not in the same folder as your program. Move it "
        "there and run again.</p>",
    )
    b += "<h3>When the file is not there</h3>"
    b += (
        "<p>A missing file, or a misspelled name, stops the whole program with "
        "<code>FileNotFoundError</code>. Python has a way to say what to do instead. "
        "Put the lines that might fail under <code>try:</code>, and put what to do "
        "instead under <code>except</code>, followed by the name of the error.</p>"
    )
    b += code(safe_count_source(), "safe_count.py")
    b += (
        "<p>Python runs the lines under <code>try:</code>. If one of them fails with "
        "<code>FileNotFoundError</code>, Python stops running those lines and runs the "
        "lines under <code>except FileNotFoundError:</code> instead, and the program "
        "keeps going. If nothing fails, the <code>except</code> lines are skipped.</p>"
        "<p>Always write the name of the error after <code>except</code>. A bare "
        "<code>except:</code> with no name catches every error, including mistakes in "
        "your own code, so a bug would be hidden instead of shown. Here, any error other "
        "than <code>FileNotFoundError</code> still stops the program with its "
        "traceback, which is what you want.</p>"
    )
    b += reveal(
        "The second call has a typo: <code>.cvs</code> instead of <code>.csv</code>. "
        "What do the four lines of output say? Would the last line print without the "
        "<code>try</code>?",
        output(safe_count_output())
        + "<p>The first call counts all 600 rows. The second call cannot find the file, "
        "so the <code>except</code> lines print the message and the function returns "
        "0. The program is still running, so the last line prints.</p>"
        "<p>Without the <code>try</code>, the second call stops the program with "
        "<code>FileNotFoundError: [Errno 2] No such file or directory: "
        "'honest_ledger.cvs'</code>, and the last line never prints.</p>",
    )
    b += (
        "<p>Now the real program. It reads each file, pulls the first digit off each "
        "amount, and tallies.</p>"
    )
    b += code(
        '''import csv
import math
from collections import Counter


def leading_digit(text):
    """Return the first digit character in text as an integer."""
    for ch in text:
        if ch in "123456789":
            return int(ch)
    return 0


def tally_file(filename):
    """Return a Counter of leading digits in the amount column."""
    counts = Counter()
    with open(filename, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            counts[leading_digit(row["amount"])] += 1
    return counts


def benford_expected(digit):
    """Return the share of numbers Benford's law predicts start with digit."""
    return math.log10(1 + 1 / digit)''',
        "benford.py",
    )
    b += downloads("benford.py")
    b += (
        "<p><code>tally_file</code> uses a <b>Counter</b>, from <code>collections</code>, "
        "a module that comes with Python. A Counter is a dictionary made for counting. "
        "A key it has not seen counts as 0, so <code>counts[d] += 1</code> works the "
        "first time, where a plain dictionary would stop with <code>KeyError</code>. "
        "<code>+= 1</code> is short for <code>counts[d] = counts[d] + 1</code>. The "
        "Extras page after session 3 shows more of what a Counter can do.</p>"
    )
    b += (
        "<p>One more function in there is probably new. <code>math.log10</code> asks: what power do I raise 10 to, to get this number? <code>log10(100)</code> is 2, because "
        "10 squared is 100. <code>log10(2)</code> is about 0.301, because 10 to the "
        "0.301 is 2. You do not need more than that today, and the calculator does "
        "the work.</p>"
        "<p>Why does a logarithm turn up in a rule about first digits? A quantity that grows by multiplying takes as long to go from 1 to 10 as from 10 to 100. Inside each of those stretches, going from 1 to 2 is a doubling and takes a long time; going from 9 to 10 is a small step and takes a short time. So the quantity spends more of its time with a leading 1 than with a leading 9.</p>"
    )
    b += reveal(
        "<code>benford_expected(1)</code> and <code>benford_expected(9)</code>. Work "
        "both out on a calculator before you click.",
        "<p>log of 2, which is 0.301, and log of one and a ninth, which is 0.046. So 1 "
        "should lead about thirty percent of the time and 9 about five percent: roughly "
        "six times as often.</p>"
        "<p>Check that the nine shares add to 1. They do, exactly. Each share is log of (d+1) minus log of d, so when you add all nine, every middle term cancels and what is left is log of 10 minus log of 1, which is 1.</p>",
    )

    b += '<h2><span class="num">3</span>Which one was invented<span class="mins">20 minutes</span></h2>'
    b += reveal(
        "Predict the largest gap from Benford for each file. Two numbers.",
        output(
            """honest_ledger.csv
  digit   count    actual   benford predicts
      1     182     0.303             0.301
      2     106     0.177             0.176
      3      75     0.125             0.125
      4      56     0.093             0.097
      5      49     0.082             0.079
      6      39     0.065             0.067
      7      34     0.057             0.058
      8      32     0.053             0.051
      9      27     0.045             0.046
  largest gap from Benford: 0.004

cooked_ledger.csv
  digit   count    actual   benford predicts
      1      60     0.100             0.301
      2      67     0.112             0.176
      3      54     0.090             0.125
      4      73     0.122             0.097
      5      74     0.123             0.079
      6      82     0.137             0.067
      7      71     0.118             0.058
      8      52     0.087             0.051
      9      67     0.112             0.046
  largest gap from Benford: 0.201"""
        )
        + "<p>0.004 against 0.201. The grown numbers track Benford to within half a "
        "percentage point on every digit. The invented numbers sit near 0.11 everywhere, "
        "because a random pick between 100 and 9999 treats every leading digit alike.</p>"
        "<p>Go back to the tally on the board from the opener. Compare it to the second "
        "table. It usually looks a lot like the cooked file. People invent numbers the same way the random generator does.</p>",
    )

    b += '<h2><span class="num">4</span>Draw it<span class="mins">25 minutes</span></h2>'
    b += (
        "<p>A table of nine numbers is hard to judge by eye. A histogram is not. Draw "
        "nine bars with <code>pygame.draw.rect</code>, one per digit, height "
        "proportional to the count, and draw the Benford expectation as a line across "
        "the top of where each bar should reach.</p>"
    )
    b += (
        "<p>Here is the whole program. Its loop has the same shape as the cipher "
        "console's loop in session 3, and every window in this course has that shape: "
        "read the events, draw, show. Read the loop before the drawing.</p>"
    )
    b += code(
        '''import pygame

FILENAME = "honest_ledger.csv"

WIDTH = 800
HEIGHT = 600
BLACK = (14, 36, 48)
TEAL = (14, 107, 98)
AMBER = (232, 150, 60)

counts = tally_file(FILENAME)
total = sum(counts.values())
print(f"{FILENAME}: {total} amounts tallied, window open, close it to finish")

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BLACK)
    for d in range(1, 10):
        share = counts[d] / total
        height = int(share * 900)
        x = 60 + (d - 1) * 80
        pygame.draw.rect(screen, TEAL, (x, 520 - height, 54, height))
        expected = int(benford_expected(d) * 900)
        pygame.draw.line(screen, AMBER, (x, 520 - expected), (x + 54, 520 - expected), 3)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()''',
        "benford_histogram.py, after the same three functions as benford.py",
    )
    b += downloads("benford_histogram.py")
    b += reveal(
        "The loop runs sixty times a second and draws the same nine bars every time. "
        "What happens if you take the <code>for event</code> loop out?",
        "<p>The window stops answering. Nothing reads the close button, so the program "
        "never learns you clicked it, and you have to kill it from the terminal. That loop is how the window finds out what you did.</p>"
        "<p>Four things in this loop will be in every window you write in this course: "
        "<code>while running:</code>, the <code>event.get()</code> loop with its QUIT "
        "check, <code>display.flip()</code>, and <code>clock.tick(60)</code>. A window "
        "never closes itself. You close it.</p>",
    )
    b += (
        "<p>The rule from the cipher console holds for the rest of the course: words go "
        "in the terminal, pictures go in the window. Change "
        "<code>FILENAME</code>, run again, and put the two windows side by side. The "
        "honest one has its bars touching the amber lines. The cooked one does not.</p>"
    )
    b += exits(
        "You tallied the room's invented numbers and ran the program on both files, and "
        "can say which file was made up and how you know.",
        "Floor, plus you computed the Benford shares yourself and checked they sum to 1, "
        "plus a working histogram of one file.",
        "Middle, plus both histograms with the expectation line drawn, plus tally the "
        "room's own invented numbers from the opener into a third CSV and test it. Then decide: does one class's worth of numbers give you enough to conclude anything?",
    )
    b += panel(
        ["6.SP.B.4", "7.SP.A.1", "MP4"],
        "<p>10 opener, 30 the two files (five on reading a file, five on "
        "<code>try</code> and <code>except</code>), 20 the comparison, 25 the "
        "histogram, 5 exits. "
        "If the room is behind, run the histogram as a whole-room build on the projector "
        "rather than individually. Have <code>benford_histogram.py</code> on the "
        "machines: the point of the section is reading the loop, not typing it.</p>",
        "<p>Be careful with the fraud framing. Benford is a reason to look harder, not "
        "proof of anything, and a great many honest datasets fail it: anything with a "
        "fixed range, anything assigned rather than grown, anything in a narrow band. "
        "Ask them for a list of honest data that would fail, and expect good answers "
        "like shoe sizes and house numbers.</p>"
        "<p>The stretch question about the class's own numbers is the real statistics "
        "lesson. Thirty invented numbers from ten students is a small and unrepresentative "
        "sample, and <span class=\"std\">7.SP.A.1</span> is exactly about that.</p>"
        "<p>Watch for students reading <code>counts[leading_digit(...)] += 1</code> and "
        "asking why it does not raise <code>KeyError</code> the way a plain dictionary "
        "would. Good question. A Counter supplies the zero.</p>"
        "<p>Students will write a bare <code>except:</code> because it is shorter. Do "
        "not allow it. The hub's code rules say to catch one named error.</p>",
        retouch=(
            "Session 3's dictionary, <code>SHAPES</code>, and its KeyError. Also session "
            "8's habit of "
            "writing the model down before measuring anything."
        ),
        extras=(
            "<h3>Files</h3><p><code>make_data.py</code> builds "
            "<code>honest_ledger.csv</code> and <code>cooked_ledger.csv</code>, seeded "
            "with 20261125. <code>benford.py</code> prints the tables and "
            "<code>benford_histogram.py</code> draws one file, chosen by the "
            "<code>FILENAME</code> line at the top. Put all four on the machines "
            "beforehand, or have students download them: the two CSVs and "
            "<code>benford.py</code> in section 2, <code>benford_histogram.py</code> in "
            "section 4. All figures verified on Python 3.12.3; the histogram was run "
            "headless on both CSVs with pygame 2.6.1.</p>"
            "<h3>Lifted this week</h3><p><code>collections.Counter</code> and "
            "<code>+=</code>. Reading a file with <code>with open(...) as "
            "f:</code>, <code>try</code> and <code>except</code> with a named error, "
            "<code>csv.DictReader</code>, <code>math.log10</code>, "
            "<code>pygame.draw.line</code>. <code>read_ledger.py</code> and "
            "<code>safe_count.py</code> are the two short examples in section 2.</p>"
            "<h3>Honesty note for the room</h3><p>The cooked file was generated by "
            "<code>random.randint(100, 9999)</code>, not taken from a real fraud case. "
            "Say so. It stands in for invented figures, and the comparison is real even "
            "though the crime is not.</p>"
        ),
    )
    b += pager(
        ("wed08_monte_carlo.html", "Session 8: settling it by simulation"),
        ("wed10_markov.html", "Session 10: machines that write"),
    )
    return b


def day10():
    """Session 10: Markov chains and the LLM conversation."""
    b = masthead(
        "10",
        "Machines that write, and what they are actually doing",
        "Wednesday 9 December 2026",
        "You are going to build a small version of the program behind a chatbot, out of a list, a loop, and a dictionary. It takes about forty lines. Once you have built it, you will know what that program is doing.",
    )
    b += '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Last week the first digit told you which ledger was invented. On paper: what "
        "share of grown numbers start with 1, and why does a random pick between 100 and "
        "9999 not match it?</p>"
    )
    b += reveal(
        "Both answers first.",
        "<p>About 0.301. And a uniform pick gives every leading digit roughly the same "
        "share, near 0.11, because nothing in the process favours small leading digits "
        "the way repeated multiplying does.</p>",
    )

    b += '<h2><span class="num">2</span>The table<span class="mins">30 minutes</span></h2>'
    b += (
        "<p>Read a text file. Walk through it a word at a time. For every pair of words that sit next to each other, record which word came next. That record is the model.</p>"
        "<p>The text file is <code>corpus.txt</code>. Download it into the same folder "
        "as <code>markov.py</code>.</p>"
    )
    b += downloads("corpus.txt")
    b += code(
        '''def build_model(words):
    """Return a table mapping each word pair to the words that followed it."""
    model = defaultdict(list)
    for i in range(len(words) - 2):
        pair = (words[i], words[i + 1])
        model[pair].append(words[i + 2])
    return model''',
        "markov.py",
    )
    b += reveal(
        "The corpus is a short passage about how these models work. In it, the pair "
        "<code>(\"the\", \"machine\")</code> appears eleven times. What do you expect the "
        "table to hold for that key?",
        output(
            """corpus words: 340
distinct pairs: 250

what followed ('the', 'machine'):
  ['counts', 'does', 'is', 'knows', 'picks', 'reads', 'was']"""
        )
        + "<p>Seven different words, each one recorded because it actually followed "
        "those two words somewhere in the text. The program prints each word once, "
        "with the repeats removed. The table itself holds all eleven: <code>does</code>, "
        "<code>is</code>, <code>knows</code>, and <code>was</code> twice each, and "
        "the other three once. Nothing in that list is a guess. It is a record of what happened in the text.</p>"
        "<p>340 words produced 250 distinct pairs. Most pairs occur once, which is why "
        "a small corpus generates text that quotes itself in long stretches.</p>",
    )
    b += (
        "<p><code>defaultdict(list)</code> gives you an empty list for a key you have "
        "not seen, so <code>.append</code> works the first time. Compare that to a plain "
        "dictionary, which stops with <code>KeyError</code> for a key it has not seen, "
        "and to session 9's Counter, which starts a new key at 0.</p>"
    )

    b += '<h2><span class="num">3</span>Let it write<span class="mins">25 minutes</span></h2>'
    b += code(
        '''def generate(model, seed_pair, length):
    """Return a sentence of the given length, starting from seed_pair."""
    first, second = seed_pair
    out = [first, second]
    for step in range(length):
        options = model[(first, second)]
        if len(options) == 0:
            return " ".join(out)

        nxt = random.choice(options)
        out.append(nxt)

        first, second = second, nxt
    return " ".join(out)'''
    )
    b += reveal(
        "Starting from <code>(\"the\", \"machine\")</code>, twenty two words. Will the "
        "output be grammatical? Will it make sense? Those are two separate questions.",
        output(
            """1. the machine reads a great deal of text. the machine is often followed by the word machine, and that the word not. you are

2. the machine knows which word followed which other word. then the machine reads a great deal of text. the machine does not know what

3. the machine picks a word, looks at what followed that word before, and picks one of those. it does this again, and again, until

4. the machine is broken. neither reader is right, because the machine knows which word followed which other word. then the machine was doing the"""
        )
        + "<p>Mostly grammatical, because every three word window came from real text. "
        "Sentence 3 reads almost perfectly. Sentence 1 falls apart at "
        "<code>the word not. you are</code>, because the chain walked into a pair that "
        "only occurred once and had nowhere sensible to go.</p>"
        "<p>Which of those four sentences did the program understand? None. It looked up two words and picked from a list. That is all it does.</p>",
    )

    b += '<h2><span class="num">4</span>What the big ones do<span class="mins">20 minutes</span></h2>'
    b += (
        "<p>The programs that write text for people are built on a much bigger version "
        "of what you just wrote. Three things are different:</p>"
        '<ul class="tight">'
        "<li>They look back over hundreds or thousands of words, not two.</li>"
        "<li>They do not store a list per pair. They learn a function that scores every "
        "possible next word, so they can respond to word sequences they never saw.</li>"
        "<li>They are trained on an enormous amount of text, then adjusted further using "
        "human feedback about which answers are wanted.</li>"
        "</ul>"
        "<p>What does not change: look at what came before, work out which words might come next and how likely each is, pick one. When one of those systems says something confident and wrong, this is why. Nothing in it checks the world. It checks what usually follows.</p>"
        '<div class="predict"><b>Your model gives probabilities.</b> Seven options '
        "for <code>(\"the\", \"machine\")</code> does not mean one in seven each. The "
        "table holds eleven entries, so <code>does</code> gets two chances in eleven "
        "and <code>reads</code> gets one. Session 8 had you write a model down and then "
        "test it against what actually happened. Do the same here: pick a pair, predict "
        "the share for each option, generate 200 continuations, and count.</div>"
    )
    b += exits(
        "The table builds and you can read off what followed a pair you choose.",
        "Floor, plus generation running on the supplied corpus, plus you can explain what "
        "<code>defaultdict</code> saves you compared with a plain dictionary.",
        "Middle, plus swap in your own corpus, at least 2000 words, and compare the "
        "output quality. Then change the pair to a single word and to three words, and "
        "report what happens at each: one word wanders badly, three words quotes the "
        "source almost verbatim. Explain why.",
    )
    b += panel(
        ["7.SP.C.7", "7.SP.C.6", "MP4"],
        "<p>10 opener, 30 building the table, 25 generation, 20 the conversation, 5 "
        "exits. The conversation in section 4 is the reason this session is in the "
        "course. Protect the time for it.</p>",
        "<p>Students will want a bigger corpus immediately, and they are right that it "
        "helps. Have a 2000 word text file ready. Write it yourself or use something "
        "clearly out of copyright, and do not let them paste in a book they do not have "
        "the right to use.</p>"
        "<p>The three word window is the best stretch result: it produces text that is "
        "almost exactly the original, which shows memorisation and generalisation "
        "trading off. That conversation transfers directly to the real systems.</p>"
        "<p>One code note. <code>model[(first, second)]</code> on a "
        "<code>defaultdict</code> silently inserts an empty list for a missing key, so generating adds keys to the model without telling you. Harmless here, worth pointing at, and a "
        "good stretch fix using <code>.get</code> instead.</p>",
        retouch=(
            "Session 9's Counter and the KeyError it avoids, now solved a second way with "
            "<code>defaultdict</code>. Session 8's discipline of stating a probability "
            "model and then measuring against it."
        ),
        extras=(
            "<h3>Files</h3><p><code>markov.py</code> and <code>corpus.txt</code>, "
            "seeded with 20261202. The four sentences above came from running it and are "
            "reproducible with that seed. The corpus was written for this lesson, so "
            "there is no copyright question.</p>"
            "<h3>Lifted this week</h3><p><code>collections.defaultdict</code>, tuples as "
            "dictionary keys, <code>.split()</code>, <code>\" \".join()</code>, "
            "multiple assignment.</p>"
        ),
    )
    b += pager(
        ("wed09_benford.html", "Session 9: the first digit"),
        ("wed11_classes.html", "Session 11: objects that remember"),
    )
    return b


def day11():
    """Session 11: classes and particles."""
    b = masthead(
        "11",
        "Objects that remember their own history",
        "Date to be set",
        "Tracking four moving sparks takes five lists kept in step by hand, and the "
        "lists are held together by nothing but your attention. Today each spark is one "
        "object that carries its own position, its own speed, and its own trail.",
    )
    b += '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Here are five lists kept in step: item 0 of every list belongs to the first "
        "spark, item 1 to the second, and so on. They track four sparks that are being "
        "pulled downward one frame at a time.</p>"
    )
    b += code(
        """xs = [100, 100, 100, 100]
ys = [500, 500, 500, 500]
dxs = [2, -1, 3, 0]
dys = [-6, -5, -7, -4]
colors = ["gold", "orange", "red", "gold"]""",
        "sparks_parallel.py",
    )
    b += downloads("sparks_parallel.py")
    b += figs.fig_lists_before()
    b += (
        "<p>Spark 1 lands, so it has to come out of every list. Someone removes it from "
        "four of them and misses the fifth.</p>"
    )
    b += code(
        """xs.pop(1)
ys.pop(1)
dxs.pop(1)
dys.pop(1)
# colors.pop(1) is missing on purpose"""
    )
    b += reveal(
        "Before the removal, spark 2 was red. What colour is it afterwards, and what "
        "else is now wrong?",
        output(
            """frame 2
  spark 0: x=106 y=488 dy=-3 gold
  spark 1: x=97 y=491 dy=-2 orange
  spark 2: x=109 y=485 dy=-4 red
  spark 3: x=100 y=494 dy=-1 gold

now remove spark 1, which has landed
after removing from four lists but forgetting the fifth:
  spark 0: x=106 y=488 gold
  spark 1: x=109 y=485 orange
  spark 2: x=100 y=494 red"""
        )
        + figs.fig_lists_after()
        + "<p>The spark that was at x=109 was red and is now orange. Every colour after "
        "the removal point is off by one, and the program does not complain, because "
        "nothing in it knows those five lists were ever related.</p>"
        "<p>There is a second problem. You cannot pass one spark to a function. You have to pass five lists and an index, and trust that whoever calls the function keeps them together.</p>",
    )

    b += '<h2><span class="num">2</span>One spark, one object<span class="mins">30 minutes</span></h2>'
    b += (
        "<p>The class below has the same shape as session 5's <code>Pet</code>: "
        "<code>__init__</code> sets up each new spark's own attributes, and a method, "
        "<code>step</code>, changes them, the way <code>feed</code> changed a pet's "
        "hunger.</p>"
        "<p>One line in the class below needs explaining first. A spark is launched "
        "with a speed and an angle, but the program has to move it in two separate "
        "directions each frame: some amount across, and some amount up. Splitting one "
        "speed-and-angle into those two amounts is what <code>cos</code> and "
        "<code>sin</code> do.</p>"
        "<p>Speed 10 at 60 degrees gives 5.0 across and 8.66 up. You can check those "
        "two numbers are right without knowing any trigonometry: 5.0 squared plus "
        "8.66 squared is 100, and the speed squared is also 100. The across-amount "
        "and the up-amount always fit the original speed exactly.</p>"
        "<p><code>math.radians</code> is a unit change, nothing more. Python's "
        "<code>cos</code> and <code>sin</code> want radians and you are thinking in "
        "degrees, so you convert. Treat all three as tools for today. You do not need to know how they work inside.</p>"
    )
    b += figs.fig_speed_split()
    b += code(
        '''class Particle:
    """One thrown speck that keeps a trail of where it has been."""

    def __init__(self, x, y, speed, angle):
        self.x = x
        self.y = y
        self.dx = speed * math.cos(math.radians(angle))
        self.dy = -speed * math.sin(math.radians(angle))
        self.trail = [(x, y)]
        self.alive = 1

    def step(self):
        """Move one frame forward and record the new position."""
        self.dy = self.dy + GRAVITY
        self.x = self.x + self.dx
        self.y = self.y + self.dy

        self.trail.append((self.x, self.y))

        if self.y > HEIGHT - 40:
            self.alive = 0''',
        "plume.py",
    )
    b += downloads("plume.py")
    b += reveal(
        "Why is there a minus sign on <code>self.dy</code> in <code>__init__</code> but "
        "a plus on <code>GRAVITY</code> in <code>step</code>?",
        "<p>Because the screen's y axis points down. <code>dy</code> is how much "
        "<code>y</code> changes each frame, so a positive <code>dy</code> moves the "
        "particle down the screen and a negative <code>dy</code> moves it up. An angle "
        "of 90 degrees means straight up, which on screen means y decreasing, so the "
        "initial dy has to be negative. Gravity pulls down the screen, which is y "
        "increasing, so it adds.</p>"
        "<p>This is the coordinate system from the cipher console in session 3, where y "
        "counts down from the top, the opposite of the one you use in math class. It causes bugs in every program that draws, so say it out loud each time it comes up.</p>"
        + figs.fig_one_path(),
    )
    b += (
        "<p><code>self</code> is the particular spark this call is about. "
        "<code>self.x</code> is that spark's own x, not shared with any other. That one idea replaces all five lists and the comment that was holding them together.</p>"
    )
    b += figs.fig_three_objects()

    b += '<h2><span class="num">3</span>A list of objects<span class="mins">25 minutes</span></h2>'
    b += (
        "<p>The loop in this section calls <code>p.draw(screen)</code> for every "
        "particle. <code>draw</code> and <code>color</code> are the last two methods "
        "of the <code>Particle</code> class in <code>plume.py</code>. "
        "<code>pygame.draw.lines</code> takes a list of points and draws a line from "
        "each point to the next one.</p>"
    )
    b += code(_plume_color_and_draw(), "plume.py")
    b += reveal(
        "Three particles have a <code>dy</code> of -5, 0.5 and 3. Which colour does "
        "<code>color</code> return for each one? Which of the three is moving up?",
        output(
            """dy -5: (255, 236, 170)
dy 0.5: (232, 150, 60)
dy 3: (150, 74, 48)""",
            "verified from a headless run",
        )
        + "<p>-5 is below -2, so the first <code>if</code> returns pale yellow. 0.5 is "
        "not below -2 but it is below 2, so the second <code>if</code> returns orange. "
        "3 fails both checks, so the last line returns brown.</p>"
        "<p>Only the first particle is moving up. A negative <code>dy</code> moves a "
        "particle up the screen. The other two have a positive <code>dy</code>, so "
        "they are moving down.</p>"
        "<p><code>draw</code> calls <code>self.color()</code> once and uses that one "
        "colour for the whole trail. So a trail changes colour all at once: pale "
        "yellow while the particle rises fast, orange near the top of its path, and "
        "brown while it falls fast.</p>",
    )
    b += code(
        """running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BLACK)
    pygame.draw.rect(screen, (90, 108, 116), (0, HEIGHT - 40, WIDTH, 40))
    for p in particles:
        if p.alive == 1:
            p.step()
        p.draw(screen)

    pygame.display.flip()
    clock.tick(60)"""
    )
    b += reveal(
        "120 particles launched from the vent at speeds 6 to 11 and angles 60 to 120 "
        "degrees. After 240 frames, how many are still in the air, and how high did the "
        "highest one get?",
        output(
            """frames run: 241
particles: 120, still airborne: 0, landed: 120
highest point reached: y=64.2 (ground is y=560)
trail lengths: shortest 92, longest 183""",
            "verified from a headless run",
        )
        + "<p>All 120 have landed within four seconds. The highest reached y=64.2, which "
        "is near the top of an 800 by 600 window, about 500 pixels above the vent.</p>"
        "<p>Look at the trail lengths: 92 frames for the shortest flight and 183 for the longest. A range of launch speeds and angles gives a range of flight times. Every one of those trails lives inside its own object, "
        "and no list is keeping them in step.</p>"
        "<p>The three pictures below are the window from that run, saved at frames 40, "
        "70 and 240. The white dots are the particles and the lines are their trails. "
        "Each trail's colour comes from the <code>color</code> method above.</p>"
        + _window_shots([
            (
                "plume_40.png",
                "A dark window with grey ground along the bottom. 120 thin trails fan "
                "upward from one point on the ground, most of them pale yellow, each "
                "ending in a white dot.",
                "<b>Frame 40.</b> All 120 particles are still going up. 94 trails are "
                "pale yellow and 26 are orange.",
            ),
            (
                "plume_70.png",
                "The same window. The trails are longer and curve over at their ends. "
                "Most are orange and a few low ones are brown.",
                "<b>Frame 70.</b> All 120 are still in the air. 103 are near the top "
                "of their path and orange, 15 are falling and brown, and 2 are still "
                "pale yellow.",
            ),
        ])
        + _window_shots([
            (
                "plume_240.png",
                "The same window. 120 brown arcs rise from one point on the ground and "
                "come back down to the ground on both sides, with a white dot where "
                "each one landed.",
                "<b>Frame 240.</b> All 120 have landed. Every trail is brown, because "
                "each particle was falling when it stopped. <code>step</code> is no "
                "longer called on a landed particle, but <code>draw</code> still is, "
                "so its whole trail stays on screen.",
            ),
        ]),
    )
    b += (
        "<p>The loop has the same shape as the histogram in session 9: "
        "<code>while running:</code>, the QUIT listener, <code>clock.tick(60)</code>, "
        "and a window that never closes itself. The objects changed what is inside the loop. The loop itself is the same.</p>"
    )
    b += exits(
        "You can say what went wrong in the opener, and a <code>Particle</code> class "
        "exists with <code>__init__</code> and <code>step</code>, and one particle "
        "moves and falls on screen.",
        "Floor, plus a list of 120 particles all stepping in one loop, plus trails "
        "drawn, plus you can explain the minus sign on the initial dy.",
        "Middle, plus change the <code>color</code> method: choose your own three "
        "colours and your own two numbers in place of -2 and 2, and say what changing "
        "each number does to the picture. Then add the shock canopy: make the trail "
        "brighter near the top of the arc, where dy passes through zero.",
    )
    b += panel(
        ["6.NS.C.8", "5.G.A.1", "6.EE.A.2"],
        "<p>10 opener, 30 the class, 25 the list of objects, 20 colour and exits. "
        "Typing a class from scratch takes longer than you expect. Have the file on the "
        "machines, or have students download it from the button under the code in "
        "section 2, and read it before extending it.</p>"
        "<h3>Capstone checkpoint</h3><p>Sketches are due at the start of today. The "
        "histogram window (session 9) and the light attendance day (session 10) both come "
        "before the deadline on purpose. Read each sketch for the four checks before "
        "section 2. In the last five minutes, each student says in one sentence which "
        "program they are extending, the plume or the orbit, and what the first "
        "addition is. Write the answers down. A student with no answer gets one "
        "assigned: a key that fires the vent.</p><p>Students extending the plume start "
        "their addition in the stretch exit today. Check each one against the first rubric "
        "line before they leave: it runs, and the window closes only when they close "
        "it. Students extending the orbit do the stretch exit as written and start "
        "next week.</p>",
        "<p>The predictable error is forgetting <code>self</code> on an attribute inside "
        "a method, which gives <code>NameError</code> rather than anything helpful. "
        "Second is writing <code>def step(self)</code> and then calling "
        "<code>step(p)</code> instead of <code>p.step()</code>. Both are broken pets "
        "in session 5, so ask which broken pet it is before you fix it.</p>"
        "<p>Keep <code>pygame.font</code> out of it. Words in the terminal, visuals in "
        "the window, the rule set in session 9. If they want a readout, print it.</p>"
        "<p>If the room has lost session 5, put its <code>Pet</code> class on the "
        "board first: a name, a hunger level, and one method that feeds it. Five "
        "minutes, then come back to the particle.</p>",
        retouch=(
            "Session 5's <code>Pet</code> class: <code>__init__</code>, "
            "<code>self</code>, and a method that changes an attribute. "
            "Parallel lists, shown going wrong in the opener, now solved properly. Also "
            "the window coordinates from session 3's cipher console, with the y axis "
            "pointing down."
        ),
        extras=(
            "<h3>Files</h3><p><code>sparks_parallel.py</code> for the opener, then "
            "<code>plume.py</code>, seeded with 20261209. Verified "
            "headless with <code>SDL_VIDEODRIVER=dummy</code> over 240 frames on pygame "
            "2.6.1. Confirm pygame is installed on the classroom machines before this "
            "session.</p>"
            "<p>The three window pictures in section 3 are screenshots that "
            "<code>verify_plume.py</code> saved from that headless run. A student "
            "whose machine cannot open the window can read the section from them. The "
            "exits still need the window.</p>"
            "<h3>Lifted this week</h3><p><code>pygame.draw.lines</code>. "
            "<code>class</code>, <code>__init__</code>, <code>self</code>, methods, and "
            "a list of objects were lifted in session 5.</p>"
        ),
    )
    b += pager(
        ("wed10_markov.html", "Session 10: machines that write"),
        ("wed12_orbits.html", "Session 12: orbits"),
    )
    return b


def day12():
    """Session 12: orbits and the parent demo."""
    b = masthead(
        "12",
        "Orbits",
        "Date to be set",
        "Gravity is one line of arithmetic applied over and over. A ship that only ever "
        "falls toward a planet, and never stops falling, is in orbit.",
    )
    b += '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Last week gravity was <code>self.dy = self.dy + GRAVITY</code>, always "
        "straight down. Today it points at a planet that can be anywhere. On paper: if "
        "the planet is at (400, 300) and the ship is at (400, 120), which way does "
        "gravity point, and how do you compute the distance?</p>"
    )
    b += reveal(
        "Both, before you click.",
        "<p>Straight down the screen, because the ship is directly above the planet, "
        "and the distance is 180.</p>"
        "<p>The general rule, in case you have not met it: if two points are "
        "<code>a</code> apart across and <code>b</code> apart up, the straight-line "
        "distance between them is the square root of <code>a</code> squared plus "
        "<code>b</code> squared. That is the Pythagorean theorem, and it is the one piece of geometry this session needs. Here the across gap is 0, so the distance is just 300 minus 120.</p>"
        "<p>With gaps of 100 across and 80 up you need the whole rule: the distance is the square root of 10000 plus 6400, which is about 128.</p>"
        "<p>When the ship is off to one side, both differences matter and you need the "
        "full calculation.</p>"
        + figs.fig_distance(),
    )

    b += '<h2><span class="num">2</span>Falling sideways<span class="mins">30 minutes</span></h2>'
    b += code(
        '''    def distance(self):
        """Return the distance from this ship to the planet centre."""
        gap_x = PLANET_X - self.x
        gap_y = PLANET_Y - self.y
        return math.sqrt(gap_x * gap_x + gap_y * gap_y)

    def step(self):
        """Apply one time slice of gravity, then move."""
        gap_x = PLANET_X - self.x
        gap_y = PLANET_Y - self.y
        r = self.distance()
        pull = PULL / (r * r)

        self.dx = self.dx + pull * (gap_x / r) * DT
        self.dy = self.dy + pull * (gap_y / r) * DT

        self.x = self.x + self.dx * DT
        self.y = self.y + self.dy * DT

        self.trail.append((self.x, self.y))''',
        "orbit.py",
    )
    b += downloads("orbit.py")
    b += (
        "<p>Three things are happening. <code>PULL / (r * r)</code> makes gravity weaker "
        "further out. <code>gap_x / r</code> and <code>gap_y / r</code> split that pull "
        "into its across and down parts, in proportion to how much of the gap lies along "
        "each axis. And <code>DT</code> is how big a slice of time each frame stands "
        "for.</p>"
    )
    b += figs.fig_pull_split()
    b += figs.fig_pull_bars()
    b += reveal(
        "The ship starts at (400, 120) with <code>dx = 3.8</code> and "
        "<code>dy = 0</code>, so it is moving sideways at 180 pixels out. Does it fall "
        "into the planet, fly away, or go round?",
        output(
            """frames: 1201, trail points: 1202
closest approach 60.1 px, farthest 180.0 px
start distance 180.0 px, end distance 131.5 px
final speed 5.94 px per step
distance at a few frames:
  frame    0:  180.0 px
  frame   50:  141.2 px
  frame  100:   63.9 px
  frame  200:  178.5 px
  frame  400:  174.6 px
  frame  800:  159.3 px
  frame 1200:  133.2 px""",
            "verified from a headless run",
        )
        + "<p>Round. The distance falls from 180 to about 60, climbs back to 178, and "
        "keeps cycling for all 1200 frames, which is twenty seconds at sixty frames a "
        "second. The planet's radius is 26, so a closest approach of 60 clears it.</p>"
        "<p>The ship is falling the whole time. It never stops falling. It keeps missing, "
        "because it also has sideways speed, and the two together make a closed "
        "path.</p>"
        "<p>The two pictures below are the window from that run. The white dot is the "
        "ship and the thin line is its trail.</p>"
        + _window_shots([
            (
                "orbit_60.png",
                "A dark window with an orange planet in the middle. A thin curved line "
                "starts above the planet and bends down its right side, ending in a "
                "white dot.",
                "<b>Frame 60.</b> The ship started above the planet moving right. The "
                "pull has bent its path down the right side.",
            ),
            (
                "orbit_1200.png",
                "The same window. The line is now a closed oval around the planet, "
                "with the planet near the bottom of the oval and the white dot on the "
                "right side.",
                "<b>Frame 1200.</b> The ship has gone round six times. Each loop "
                "lands almost on top of the last one, so the trail looks like one "
                "oval.",
            ),
        ])
        + figs.fig_orbit_arrows(),
    )
    b += (
        "<p>Change <code>dx</code> to 2.0 and the ship falls through the planet. Change "
        "it to 6.5 and it leaves the window. There is a band of starting speeds that "
        "stay on screen and clear the planet. Find both edges of the band by trying "
        "values, and write both numbers down before you look.</p>"
    )
    b += reveal(
        "Both edges, to one decimal place. Then a harder one: at what <code>dx</code> "
        "does the ship stop coming back at all?",
        output(
            """1200 frames each. planet radius 26. window 800 by 600.
  dx    DT    closest   farthest   frames off screen
  2.0   0.6        15        190       0
  2.8   0.6        29        180       0
  3.8   0.6        60        180       0
  6.0   0.6       180        298       0
  6.5   0.6       180        490     523
  7.6   0.6       180       2132    1077
  3.8   3.0        62        180       0
  3.8   8.0        66       4139     607""",
            "verified from headless runs of orbit.py with those values",
        )
        + "<p>About 2.8 to 6.0. Below 2.8 the closest approach drops inside the planet's "
        "radius of 26, and above 6.0 the far end of the loop goes off the top of the "
        "window. At 6.5 it goes off screen and comes back, on a much longer loop. At "
        "7.6 it does not come back: the farthest distance is still climbing when the "
        "run ends. That is the escape speed for this planet at this height, and the "
        "band from crash to escape is 2.8 to 7.6, which is wider than most people "
        "guess.</p>"
        + figs.fig_four_speeds(),
    )
    b += (
        '<div class="predict"><b>DT is a shortcut.</b> Real gravity acts all the time, without gaps. This program applies it in jumps of 0.6. Set <code>DT</code> '
        "to 3.0 and the arithmetic is unchanged but the loop stops closing on itself: "
        "each pass lands a little to one side of the last, and the trail becomes a set of "
        "overlapping loops. The two rows at the bottom of the table show it. At 3.0 the ship "
        "still holds between 62 and 180, and it takes a DT of about 8 before a single jump is big enough to send it off screen.</div>"
    )
    b += figs.fig_two_dts()

    b += exits(
        "Your orbit program runs and the ship goes round at least once without crashing "
        "or escaping, and you can point at the line that makes gravity weaker further "
        "out.",
        "Floor, plus you found the band of starting speeds that produce an orbit and "
        "recorded both edges.",
        "Middle, plus add a fuel budget: each key press spends fuel and changes dx or dy, "
        "and the readout prints to the terminal. Then set a target orbit and see whether "
        "you can reach it before the fuel runs out.",
    )
    b += panel(
        ["8.G.B.7", "7.RP.A.2", "8.F.B.4"],
        "<p>10 opener, 30 the orbit, 5 close. The other 45 minutes are open: they held "
        "the demo, which is now in session 13 on 16 December. Have the orbit file working "
        "on the machines beforehand, or have students download it from the button under "
        "the code in section 2. If time is short, the band reveal is the first thing "
        "to cut from section 2: the table is on the page for anyone who wants it.</p>",
        "<p>A ship that spirals out or flies off is almost always a bug, not "
        "<code>DT</code>. The step order in <code>step</code> updates speed first and "
        "position second, and that order holds an orbit steady even at a DT of 6. Two "
        "bugs produce the fly-off: moving the position lines above the speed lines, "
        "and the double division by <code>r</code> below. Check those before anything "
        "else.</p>"
        "<p>Watch for students who normalise by dividing by <code>r</code> twice, or who "
        "forget it entirely. Forgetting it gives a pull that grows with distance and a "
        "ship that flies off immediately, which at least fails loudly.</p>",
        retouch=(
            "Session 11's class and its <code>step</code> method, with gravity changed "
            "from a constant to something that depends on position. Also session 11's "
            "flipped y axis, which still applies."
        ),
        extras=(
            "<h3>Files</h3><p><code>orbit.py</code>. Verified headless over 1200 frames "
            "on pygame 2.6.1. The orbit is stable for at least twenty seconds of "
            "runtime. The two window pictures in section 2 are screenshots that "
            "<code>verify_orbit.py</code> saved from that run. <code>verify_orbit_band.py</code> produced the table of other "
            "starting speeds and time steps by running <code>orbit.py</code> with those "
            "values, with the frame clock switched off.</p>"
            "<h3>Lifted this week</h3><p><code>math.sqrt</code> for distance, vector "
            "components by proportion, a time step.</p>"
        ),
    )
    b += pager(
        ("wed11_classes.html", "Session 11: objects that remember"),
        ("wed13_demo_day.html", "Session 13: the demo"),
    )
    return b


def day13():
    """Session 13: not written yet, then the parent demo."""
    b = masthead(
        "13",
        "To be written, then the demo",
        "Wednesday 16 December 2026",
        "The first half of this session is not written yet. The second half is the "
        "parent demo.",
    )
    b += '<h2><span class="num">1</span>Not written yet<span class="mins">45 minutes</span></h2>'
    b += "<p>This section is left blank for now.</p>"
    b += '<h2><span class="num">2</span>The demo<span class="mins">45 minutes</span></h2>'
    b += (
        "<p>Parents arrive. Each student gets sixty seconds, and the shape is fixed:</p>"
        '<ul class="tight">'
        "<li><b>Run it.</b> Start the program. Say nothing while it loads.</li>"
        "<li><b>Point at it.</b> Name one thing on screen and say what line of your code "
        "makes it happen.</li>"
        "<li><b>Tell them.</b> One sentence on the hardest bug you fixed and how you "
        "found it.</li>"
        "</ul>"
        "<p>Rehearse the third part most. Anybody can run a program. Explaining how you found a bug shows that you wrote it.</p>"
        "<p>Rehearse in pairs first, twice through, with a timer. Sixty seconds goes quickly.</p>"
    )
    b += panel(
        [],
        "<p>45 open, 45 rehearsal and demo. On demo day the timings slip, so if parents "
        "arrive early, start the demo early.</p>",
        "<p>Do not let the demo become a slideshow about what they meant to build. Run, "
        "point, tell. Sixty seconds each. Hold the timer yourself.</p>",
        extras=(
            "<h3>Capstone checkpoint</h3><p>Before parents arrive, walk the room with "
            "the four yes-or-no checks from session 8. Any student with two or fewer yes "
            "answers demos the session 11 or 12 program as shipped and names the bug "
            "they fixed in their own addition, however far it got. Nobody demos a "
            "sketch.</p>"
            "<h3>After the demo</h3><p>Collect the Cartridge Ledger cards. Thirteen "
            "stamps is a full card and worth something to a twelve year old. Ask each "
            "student which session they would keep if they could only keep one, and "
            "write the answers down: that is your best data for next term.</p>"
        ),
    )
    b += pager(
        ("wed12_orbits.html", "Session 12: orbits"),
        ("wed14_recursion.html", "Session 14: functions that call themselves"),
    )
    return b
