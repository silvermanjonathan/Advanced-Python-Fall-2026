"""Write every page, then validate."""

import os

from build import OUT, page, validate
from days12 import day01, day02
from ws01 import WS_CSS, worksheet01, worksheet01_key
from trace01 import TRACE_CSS, trace01
from extras import extra_crack, extra_letters
from days38 import day03, day04, day05, day06, day07
from days913 import day08, day09, day10, day11, day12, day13
from day14 import OUT_NAME as DAY14_PAGE, TITLE as DAY14_TITLE, day14
from codewars import OUT_NAME as CODEWARS_PAGE, TITLE as CODEWARS_TITLE, extra_codewars
from hub import hub
from review import OUT_NAME as REVIEW_PAGE, TITLE as REVIEW_TITLE, review

os.makedirs(OUT, exist_ok=True)

PAGES = [
    ("advanced_python_hub.html", "Advanced Python, Fall 2026, Robofun", hub),
    ("wed01_cold_read.html", "Session 1: cold read, then a style pass", day01),
    ("wed01_worksheet.html", "Session 1 worksheet: trace it before you run it", worksheet01),
    ("wed01_worksheet_key.html", "Session 1 worksheet: teacher's answer key", worksheet01_key),
    ("wed01_doors_trace.html", "Session 1: watch the door trace fill in", trace01),
    ("wed02_return_and_modules.html", "Session 2: functions that return a value", day02),
    ("wed03_counting.html", "Session 3: a cipher in a window", day03),
    ("wed04_two_way.html", "Session 4: encrypt or decrypt", day04),
    ("wed05_objects.html", "Session 5: making your own objects", day05),
    ("wed06_rock_paper_scissors.html", "Session 6: rock, paper, scissors, three ways", day06),
    ("wed07_heuristics.html", "Session 7: smarter than brute force", day07),
    ("wed08_monte_carlo.html", "Session 8: settling an argument by simulation", day08),
    ("wed09_benford.html", "Session 9: the first digit tells on you", day09),
    ("wed10_markov.html", "Session 10: machines that write", day10),
    ("wed11_classes.html", "Session 11: objects that remember", day11),
    ("wed12_orbits.html", "Session 12: orbits", day12),
    ("wed13_demo_day.html", "Session 13: to be written, then the demo", day13),
    ("extra_crack_caesar.html", "Extra: break a Caesar cipher by counting letters", extra_crack),
    ("extra_letters.html", "Extra: how letters.py draws a letter", extra_letters),
    (REVIEW_PAGE, REVIEW_TITLE, review),
    (CODEWARS_PAGE, "Extra: " + CODEWARS_TITLE[0].lower() + CODEWARS_TITLE[1:], extra_codewars),
    # built last so the reveal numbering on the pages above does not shift
    (DAY14_PAGE, "Session 14: " + DAY14_TITLE.lower(), day14),
]

written = []
for filename, title, fn in PAGES:
    extra = {"wed01_worksheet.html": WS_CSS, "wed01_worksheet_key.html": WS_CSS, "wed01_doors_trace.html": TRACE_CSS}.get(filename, "")
    written.append(page(filename, title, fn(), head_extra=extra))
    print(f"wrote {filename}")

print()
problems = validate(written)
if problems:
    print(f"{len(problems)} PROBLEM(S):")
    for p in problems:
        print("  " + p)
else:
    print("validation clean: tags balanced, reveals paired, links resolve, no dashes")

total = sum(os.path.getsize(p) for p in written)
print(f"\n{len(written)} pages, {total // 1024} KB total")
