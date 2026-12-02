"""Run each program and confirm the lines quoted on its page really appear."""

import html
import os
import re
import subprocess

_HERE = os.path.dirname(os.path.abspath(__file__))
# Shipped layout: programs and pages both sit in the repo root, one level up.
# Dev layout: ./prog and ./site next to this file.
if os.path.isdir(os.path.join(_HERE, "prog")):
    PROG = os.path.join(_HERE, "prog")
    SITE = os.path.join(_HERE, "site")
else:
    PROG = SITE = os.path.dirname(_HERE)

# page -> (command, lines that must appear in the run)
CHECKS = {
    "wed01_cold_read.html#2": ("python3 gate_log.py", [
        "x 7", "y 5", "z 0", "q 3",
    ]),
    "wed11_classes.html#2": ("python3 sparks_parallel.py", [
        "spark 1: x=109 y=485 orange",
        "spark 2: x=100 y=494 red",
        "after removing from four lists but forgetting the fifth:",
    ]),
    "wed01_cold_read.html": ("python3 sweep_report.py", [
        "total 503", "average 50.3", "over 55: 6", "best 77 at index 5",
        "i=1 reading=58 slot=0", "i=9 reading=77 slot=8",
    ]),
    "wed02_return_and_modules.html#print": ("python3 print_the_return.py", ["12"]),
    "wed02_return_and_modules.html#enumerate": ("python3 first_over_enumerate.py", [
        "first over 55 at index 1", "first over 100 at index -1", "0 a", "2 c",
    ]),
    "wed02_return_and_modules.html#5": ("python3 sweep_report3.py", [
        "smallest 12", "largest 77", "spread 65", "under 55: 4",
        "between 30 and 60: 6", "total over 55: 388", "first over 55 at index 1",
    ]),
    "wed02_return_and_modules.html": ("python3 sweep_report2.py", [
        "first best at 5", "last best at 9",
    ]),
    # dict_tour.py ends with the .get line; the page's earlier square-bracket line is
    # run by swapping it back in, so its KeyError is checked too.
    "wed03_counting.html#dict": (
        "python3 dict_tour.py 2>&1; "
        "sed 's/code_names.get(\"dee\", \"no code name\")/code_names[\"dee\"]/' "
        "dict_tour.py | python3 - 2>&1", [
        "otter", "['#..', '#..', '#..', '#..', '###']", "no code name",
        "KeyError: 'dee'",
    ]),
    "wed03_counting.html#grid": ("python3 grid_tour.py", [
        "row 0 col 0", "row 0 col 1", "row 0 col 2", "row 1 col 0", "row 1 col 1",
        "row 1 col 2", "####",
    ]),
    "wed03_counting.html#console": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_console.py", [
        "plain: attack at dawn", "coded: dwwdfn dw gdzq",
        "coded row: defghijklmnopqrstuvwxyzabc",
        "after 419 frames, shown is 13", "after 420 frames, shown is 14",
        "R pressed on frame 600, shown is 3 after frame 700",
        "AttributeError: 'pygame.event.Event' object has no attribute 'key'",
        "IndexError: string index out of range",
        "KeyError: 'A'",
    ]),
    "extra_letters.html": ("python3 letters_tour.py", [
        "['.#.', '#.#', '###', '#.#', '#.#']",
        "row 0 col 1: square at (110, 50)", "row 2 col 1: square at (110, 70)",
        "row 4 col 2: square at (120, 90)", "squares drawn: 10",
        "letter 0 starts at x = 40", "letter 1 starts at x = 56", "letter 2 starts at x = 72",
    ]),
    "extra_letters.html#verify": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_letters.py", [
        "row 0 col 1: square at (110, 50)", "row 1 col 0: square at (100, 60)",
        "row 1 col 2: square at (120, 60)", "row 2 col 0: square at (100, 70)",
        "row 2 col 1: square at (110, 70)", "row 2 col 2: square at (120, 70)",
        "row 3 col 0: square at (100, 80)", "row 3 col 2: square at (120, 80)",
        "row 4 col 0: square at (100, 90)", "row 4 col 2: square at (120, 90)",
        "squares drawn: 10",
        "letter 0 starts at x = 40", "letter 1 starts at x = 56", "letter 2 starts at x = 72",
    ]),
    "wed03_counting.html#trace": ("python3 trace_shift_by.py", [
        "pass 1: ch is 'h', spot 7 then 10, adds 'k', out is 'k'",
        "pass 3: ch is ' ', the gate says yes, out is 'kl '",
        "pass 4: ch is 'z', spot 25 then 2, adds 'c', out is 'kl c'",
        "pass 6: ch is 'e', spot 4 then 7, adds 'h', out is 'kl crh'",
        "shift_by returns 'kl crh'",
    ]),
    "wed03_counting.html#hide": ("python3 hide_letters.py", ["**** ** ****"]),
    "wed03_counting.html#acc": ("python3 accumulators.py", [
        "total 13", "out ccaabb", "backwards bac",
    ]),
    "extra_crack_caesar.html#counter": ("python3 counter_tour.py", [
        "made with Counter: Counter({'a': 3, 'n': 2, 'b': 1})", "[('a', 3), ('n', 2)]",
        "made with Counter: Counter({'a': 6, 'n': 4, 'b': 2, 'd': 1})", "True",
    ]),
    "wed03_counting.html#encode": ("python3 caesar_encode.py", ["gdzq", "cheud", "dawn"]),
    "extra_crack_caesar.html": ("python3 caesar_crack.py", [
        "five most common: [('h', 12), ('u', 5), ('g', 5), ('r', 5), ('w', 4)]",
        "guessed shift 3",
        "plaintext: read the code and trace the code before you ever run the code",
    ]),
    "wed04_two_way.html": ("python3 undo_tour.py", ["gdzq", "dawn", "zab", "25", "hello"]),
    "wed04_two_way.html#console": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_two_way.py", [
        "plain: attack at dawn", "coded: dwwdfn dw gdzq",
        "coded row: defghijklmnopqrstuvwxyzabc",
        "E pressed on pass 30, mode is '' after pass 60",
        "D pressed: mode is 'decrypt', coded is 'xqqxzh xq axtk'",
        "the green row after D: xyzabcdefghijklmnopqrstuvw",
        "message: dwwdfn dw gdzq", "encrypted with key 3: gzzgiq gz jgct",
        "decrypted with key 3: attack at dawn",
        "AttributeError: 'pygame.event.Event' object has no attribute 'key'",
        "D on pass 10, space on pass 200: mode is '' after pass 300",
    ]),
    "wed05_objects.html#pets": ("python3 pets.py", [
        "Rocky: hunger 3, happiness 5", "Luna: hunger 5, happiness 6",
    ]),
    # verify_pets.py runs the pieces, rounds, quick check, gate, and broken pets
    "wed05_objects.html": ("python3 verify_pets.py", [
        "Rocky 5 5",
        "Rocky: hunger 5, happiness 5",
        "Mochi: hunger 2, happiness 5", "Pixel: hunger 5, happiness 7",
        "Mochi: hunger -2, happiness 12",
        "Mochi: hunger 3, happiness 5",
        "Mochi: hunger 0, happiness 12",
        "TypeError: Pet.feed() takes 0 positional arguments but 1 was given",
        "UnboundLocalError: cannot access local variable 'hunger' where it is not "
        "associated with a value",
        "TypeError: Pet.feed() missing 1 required positional argument: 'self'",
        "AttributeError: type object 'Pet' has no attribute 'name'",
        "TypeError: Pet.feed() takes 1 positional argument but 2 were given",
        "TypeError: Pet() takes no arguments",
    ]),
    # verify_forest.py runs forest.py headless with G and L pressed, the eighth tree
    # change, and both forest rounds
    "wed05_objects.html#forest": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_forest.py", [
        "heights [40, 60, 80, 100, 120, 140, 160]",
        "heights [100, 120, 140, 160, 180, 200, 220]",
        "leaf sizes [30, 30, 30, 30, 30, 30, 30]",
        "tallest tree: x 560, height 220, top of trunk at y 120",
        "x positions [80, 160, 240, 320, 400, 480, 560, 640], window width 640",
        "100 170\n300 90\n500 90",
        "190",
    ]),
    "wed06_rock_paper_scissors.html#if": ("python3 rps_if.py", [
        "rock against paper: player 2", "paper against rock: player 1",
        "scissors against scissors: tie",
    ]),
    "wed06_rock_paper_scissors.html#dict": ("python3 rps_dict.py", [
        "rock against scissors: player 1", "paper against scissors: player 2",
    ]),
    "wed06_rock_paper_scissors.html#clock": ("python3 rps_clock.py", [
        "rock against paper: (0 - 1) % 3 = 2", "rock against scissors: (0 - 2) % 3 = 1",
        "scissors against paper: (2 - 1) % 3 = 1",
    ]),
    "wed06_rock_paper_scissors.html#three": ("python3 rps_three_ways.py", [
        "the three versions agree on 9 of the 9 pairings",
    ]),
    "wed06_rock_paper_scissors.html#spock": ("python3 rps_spock.py", [
        "the two versions agree on 25 of the 25 pairings",
    ]),
    "wed06_rock_paper_scissors.html": ("python3 verify_rps.py", [
        "KeyError: 'rokc'", "ValueError: 'rokc' is not in list",
        "ValueError: 'sissors' is not in list",
        "the three versions agree on 7 of the 9 pairings",
        "the two versions agree on 11 of the 25 pairings",
        "rock against lizard: steps 1, player 1", "lizard against spock: steps 1, player 1",
        "type rock, paper, or scissors: paper",
        "the computer played rock, so it is a tie",
        "you won 2, lost 2, and tied 1",
    ]),
    "wed07_heuristics.html": ("python3 smarter_than_brute.py", [
        "brute force        4703917 tries",
        "random guessing    200000 tries (capped at 200000)",
        "run 3: 50 tries", "average 165.8 tries",
        "average 17.0 generations of 40 codes each",
    ]),
    "wed08_monte_carlo.html": ("python3 monty_hall.py", [
        "one hundred games, switching:", "67 wins out of 100",
        "100000    33318        0.3332       66682          0.6668",
        "1/3 = 0.3333", "2/3 = 0.6667",
    ]),
    "wed09_benford.html#read": ("python3 read_ledger.py", [
        "{'source': 'fibonacci', 'amount': '1'}", "rows read: 600",
    ]),
    "wed09_benford.html#try": ("python3 safe_count.py", [
        "no file called honest_ledger.cvs, so there is nothing to count",
        "the program is still running",
    ]),
    "wed09_benford.html": ("python3 benford.py", [
        "largest gap from Benford: 0.004",
        "largest gap from Benford: 0.201",
        "1     182     0.303             0.301",
        "9      27     0.045             0.046",
        "1      60     0.100             0.301",
    ]),
    "wed10_markov.html": ("python3 markov.py", [
        "corpus words: 340", "distinct pairs: 250",
        "['counts', 'does', 'is', 'knows', 'picks', 'reads', 'was']",
    ]),
    "wed11_classes.html": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_plume.py", [
            "frames run: 241",
            "particles: 120, still airborne: 0, landed: 120",
            "highest point reached: y=64.2 (ground is y=560)",
            "trail lengths: shortest 92, longest 183",
            "dy -5: (255, 236, 170)",
            "dy 0.5: (232, 150, 60)",
            "dy 3: (150, 74, 48)",
        ]),
    "wed12_orbits.html": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_orbit.py", [
            "frames: 1201, trail points: 1202",
            "closest approach 60.1 px, farthest 180.0 px",
            "final speed 5.94 px per step",
            "frame  100:   63.9 px",
        ]),
    "wed12_orbits.html#band": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_orbit_band.py", [
            "2.0   0.6        15        190       0",
            "2.8   0.6        29        180       0",
            "6.0   0.6       180        298       0",
            "6.5   0.6       180        490     523",
            "7.6   0.6       180       2132    1077",
            "3.8   3.0        62        180       0",
            "3.8   8.0        66       4139     607",
        ]),
    "wed14_recursion.html#opener": (
        "python3 -c 'from sweep_tools import average_of; print(average_of([2, 4, 6]))'",
        ["4.0"]),
    "wed14_recursion.html#countdown": ("python3 countdown.py", [
        "3\n2\n1\nliftoff",
    ]),
    "wed14_recursion.html#back": ("python3 countdown_back.py", [
        "3 going down\n2 going down\n1 going down\nliftoff\n"
        "1 coming back\n2 coming back\n3 coming back",
    ]),
    "wed14_recursion.html#stairs": ("python3 stairs.py", ["****\n***\n**\n*"]),
    "wed14_recursion.html#add_up": ("python3 add_up.py", [
        "add_up(4) is 10\nadd_up(10) is 55\nadd_up(100) is 5050",
    ]),
    # verify_recursion.py runs the snippets, the three windows headless, and the keys
    "wed14_recursion.html": (
        "SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 verify_recursion.py", [
            "RecursionError: maximum recursion depth exceeded",
            "lines printed before the error: 999\nfirst three: 3, 2, 1\n"
            "last number printed: -995",
            "****",
            "calls to draw_circles in one frame: 6\ncircles drawn in one frame: 5\n"
            "  radius 160, centre (320, 200)\n  radius 80, centre (400, 200)\n"
            "  radius 40, centre (440, 200)\n  radius 20, centre (460, 200)\n"
            "  radius 10, centre (470, 200)",
            "calls to draw_circles in one frame: 63\ncircles drawn in one frame: 31\n"
            "  radius 160: 1 circle\n  radius 80: 2 circles\n  radius 40: 4 circles\n"
            "  radius 20: 8 circles\n  radius 10: 16 circles",
            "the first six circles drawn, in order:\n"
            "  1: radius 160, centre (320, 200)\n  2: radius 80, centre (400, 200)\n"
            "  3: radius 40, centre (440, 200)\n  4: radius 20, centre (460, 200)\n"
            "  5: radius 10, centre (470, 200)\n  6: radius 10, centre (450, 200)\n"
            "the radius 80 circle on the left is circle number 17",
            "  depth  branches  leaves  calls to draw_tree\n"
            "      0         0       1                   1\n"
            "      1         2       2                   3\n"
            "      2         6       4                   7\n"
            "      3        14       8                  15\n"
            "      4        30      16                  31\n"
            "      5        62      32                  63\n"
            "      6       126      64                 127\n"
            "      7       254     128                 255\n"
            "      8       510     256                 511",
            "depth 0\ndepth 1\ndepth 2\ndepth 3\ndepth 4\ndepth 5\ndepth 6\n"
            "depth 7\ndepth 8",
            "calls to draw_bullseye in one frame: 10\ncircles drawn in one frame: 9\n"
            "  radius 180, red\n  radius 160, white\n  radius 140, red\n"
            "  radius 120, white\n  radius 100, red\n  radius 80, white\n"
            "  radius 60, red\n  radius 40, white\n  radius 20, red",
        ]),
}

BROKEN_MONTY = [
    "55 wins out of 100",
    "100000    33318        0.3332       55402          0.5540",
]

fails = []
for pagename, (cmd, lines) in CHECKS.items():
    run = subprocess.run(
        cmd, shell=True, cwd=PROG, capture_output=True, text=True, timeout=600
    )
    real = run.stdout
    with open(os.path.join(SITE, pagename.split("#")[0])) as f:
        doc = f.read()
    blocks = re.findall(r"<pre(?: class=\"[^\"]*\")?><code>(.*?)</code></pre>", doc, re.S)
    page_text = "\n".join(html.unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks)

    for line in lines:
        if line not in real:
            fails.append(f"{pagename}: NOT IN REAL RUN: {line!r}")
        if line not in page_text:
            fails.append(f"{pagename}: on page but claim missing from page: {line!r}")

# The broken Monty figures must come from the broken variant, not the shipped file.
src = open(os.path.join(PROG, "monty_hall.py")).read()
broken_src = src.replace(
    """    if switch:
        target = pick
        for door in range(3):
            if door != pick:
                if door != opened:
                    target = door
        pick = target""",
    """    if switch:
        for door in range(3):
            if door != pick:
                if door != opened:
                    pick = door""",
)
assert broken_src != src, "could not build the broken variant"
with open(os.path.join(PROG, "_broken_monty.py"), "w") as f:
    f.write(broken_src)
run = subprocess.run(
    "python3 _broken_monty.py", shell=True, cwd=PROG,
    capture_output=True, text=True, timeout=600,
)
for line in BROKEN_MONTY:
    if line not in run.stdout:
        fails.append(f"broken monty variant does not produce: {line!r}")
os.remove(os.path.join(PROG, "_broken_monty.py"))

# The review page keeps its programs in build/review.py. verify() runs each one again
# and asserts every output line and error name the page quotes is in the real run.
import review  # noqa: E402

try:
    print(f"review: {review.verify()} programs run again, every quoted line found")
except AssertionError as e:
    fails.append(f"{review.OUT_NAME}: {e}")

# The Codewars page keeps its answers in build/codewars.py. verify() runs each answer
# with its test lines and checks every printed line against a value worked out a
# second way.
import codewars  # noqa: E402

try:
    print(f"codewars: {codewars.verify()} answers run again, every target line matches")
except AssertionError as e:
    fails.append(f"{codewars.OUT_NAME}: {e}")

print(f"checked {len(CHECKS)} pages against live runs")
if fails:
    print(f"\n{len(fails)} FAILURE(S):")
    for f_ in fails:
        print("  " + f_)
else:
    print("every quoted output line reproduced from a real run")
