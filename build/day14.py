"""Session 14: functions that call themselves."""

import ast
import base64
import os

from build import code, downloads, line_picks, masthead, output, pager, reveal
from days38 import exits
from stds import panel

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
_SHOTS = os.path.join(_HERE, "shots")

OUT_NAME = "wed14_recursion.html"
TITLE = "Functions that call themselves"

RUN = "verified from a headless run"


def _root_file(name):
    """Return the text of a program in the repo root."""
    with open(os.path.join(_ROOT, name)) as f:
        return f.read()


def _part(name, start, end=None):
    """Return the lines of a program from the one beginning start, up to end."""
    text = _root_file(name)
    i = text.index(start)
    if end is None:
        return text[i:].rstrip("\n")
    return text[i:text.index(end, i)].rstrip("\n")


def _snippets():
    """Return the SNIPPETS dictionary from verify_recursion.py, the code that was run."""
    tree = ast.parse(_root_file("verify_recursion.py"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SNIPPETS":
            return ast.literal_eval(node.value)
    raise ValueError("verify_recursion.py has no SNIPPETS")


def _img(name, alt):
    """Return one 640 by 400 window screenshot from build/shots as an inline image."""
    with open(os.path.join(_SHOTS, name), "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return (
        f'<img src="data:image/png;base64,{data}" alt="{alt}" width="640" height="400" '
        'style="display:block; width:100%; height:auto; border:2px solid var(--rule); '
        'border-radius:6px">'
    )


def _shots(shots):
    """Return window screenshots side by side, each with a caption under it.

    shots is a list of (file name in build/shots, alt text, caption).
    """
    cells = "".join(
        '<div style="flex:1 1 300px; min-width:0; max-width:640px">'
        + _img(name, alt)
        + f'<p style="margin:8px 0 0">{caption}</p></div>'
        for name, alt, caption in shots
    )
    return (
        '<div style="display:flex; flex-wrap:wrap; gap:16px; margin:10px 0 18px">'
        + cells
        + "</div>"
    )


def _calls_figure():
    """Return the diagram of countdown(3): four calls, each waiting for the one below."""
    rows = [
        ("countdown(3)", "3 going down", "3 coming back"),
        ("countdown(2)", "2 going down", "2 coming back"),
        ("countdown(1)", "1 going down", "1 coming back"),
        ("countdown(0)", "liftoff", ""),
    ]
    w, h = 700, 350
    out = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" style="max-width:100%; height:auto; '
        'display:block; margin:6px 0 18px" role="img" aria-label="Four boxes in a '
        "staircase: countdown(3), countdown(2), countdown(1), countdown(0). A down arrow "
        "labelled calls goes from each box to the next. An up arrow labelled returns goes "
        "back from each box to the one above. Left of each box is what it prints before "
        "its call, right of each box what it prints after.\">"
        '<defs><marker id="dn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#0E4D52"/></marker>'
        '<marker id="up" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#1D5B39"/></marker>'
        "</defs>"
        '<text x="10" y="22" font-size="15" font-weight="700" fill="#4A4D53" '
        "font-family=\"'DM Sans',sans-serif\">printed before the call</text>"
        '<text x="690" y="22" text-anchor="end" font-size="15" font-weight="700" '
        "fill=\"#4A4D53\" font-family=\"'DM Sans',sans-serif\">printed after it returns</text>"
    )
    for i, (name, before, after) in enumerate(rows):
        x = 200 + 30 * i
        y = 40 + 84 * i
        base = i == len(rows) - 1
        edge = "#9C2B22" if base else "#0E4D52"
        fill = "#F7E4E1" if base else "#FFFDF7"
        out += (
            f'<rect x="{x}" y="{y}" width="190" height="42" rx="4" fill="{fill}" '
            f'stroke="{edge}" stroke-width="3"/>'
            f'<text x="{x + 95}" y="{y + 27}" text-anchor="middle" font-size="18" '
            f"font-weight=\"700\" fill=\"#17181B\" font-family=\"'JetBrains Mono',monospace\">"
            f"{name}</text>"
            f'<text x="{x - 12}" y="{y + 27}" text-anchor="end" font-size="16" '
            f"fill=\"#17181B\" font-family=\"'JetBrains Mono',monospace\">{before}</text>"
        )
        if after:
            out += (
                f'<text x="{x + 202}" y="{y + 27}" font-size="16" fill="#17181B" '
                f"font-family=\"'JetBrains Mono',monospace\">{after}</text>"
            )
        if base:
            out += (
                f'<text x="{x + 202}" y="{y + 27}" font-size="16" font-weight="700" '
                f"fill=\"#9C2B22\" font-family=\"'DM Sans',sans-serif\">base case: no call</text>"
            )
        else:
            out += (
                f'<line x1="{x + 50}" y1="{y + 45}" x2="{x + 50}" y2="{y + 80}" '
                'stroke="#0E4D52" stroke-width="3" marker-end="url(#dn)"/>'
                f'<line x1="{x + 160}" y1="{y + 82}" x2="{x + 160}" y2="{y + 47}" '
                'stroke="#1D5B39" stroke-width="3" marker-end="url(#up)"/>'
            )
            if i == 0:
                out += (
                    f'<text x="{x + 38}" y="{y + 69}" text-anchor="end" font-size="15" '
                    "font-weight=\"700\" fill=\"#0E4D52\" "
                    "font-family=\"'DM Sans',sans-serif\">calls</text>"
                    f'<text x="{x + 172}" y="{y + 69}" font-size="15" '
                    "font-weight=\"700\" fill=\"#1D5B39\" "
                    "font-family=\"'DM Sans',sans-serif\">returns</text>"
                )
    return out + "</svg>"


def _opener():
    b = '<h2><span class="num">1</span>Opener<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>In session 2, <code>average_of</code> called another function, "
        "<code>total_of</code>. Here are both of them, from <code>sweep_tools.py</code>. "
        "Talk the two questions through with the person next to you before you open the "
        "answers.</p>"
    )
    b += code(_part("sweep_tools.py", "def total_of", "\n\n\ndef count_over"), "sweep_tools.py")
    b += reveal(
        "A program runs <code>print(average_of([2, 4, 6]))</code>. Say in order which "
        "function runs, what it returns, and what is printed.",
        "<p><code>average_of</code> starts first. Its only line divides "
        "<code>total_of(values)</code> by <code>len(values)</code>, so before it can "
        "divide, Python calls <code>total_of</code> with the same list.</p>"
        "<p><code>total_of</code> runs from its first line to its <code>return</code> "
        "line. <code>running</code> goes 0, 2, 6, 12, and <code>total_of</code> returns "
        "12.</p>"
        "<p>The 12 goes in the place where <code>total_of(values)</code> was written, so "
        "the line becomes 12 divided by 3. <code>average_of</code> returns 4.0, and "
        "<code>print</code> shows it.</p>"
        + output("4.0", "verified from a run"),
    )
    b += reveal(
        "While <code>total_of</code> is running, has <code>average_of</code> finished? "
        "Say yes or no, and what <code>average_of</code> does while it waits.",
        "<p>No. <code>average_of</code> has stopped partway through its line, at the "
        "call. It waits there. When <code>total_of</code> returns, "
        "<code>average_of</code> carries on from the same place, with the same "
        "<code>values</code> it had before.</p>"
        "<p>Python keeps track of every function that is waiting like this, and where "
        "it stopped. That is what lets a function call itself, which is what this "
        "session is about.</p>",
    )
    return b


def _countdown(s):
    b = '<h2><span class="num">2</span>A function that calls itself<span class="mins">20 minutes</span></h2>'
    b += (
        "<p>A function can call itself. This is called <b>recursion</b>, and a function "
        "that calls itself is a <b>recursive function</b>. Each call is a new call of "
        "the same function, with its own value for each parameter, the same as two "
        "calls of <code>total_of</code> with two different lists.</p>"
    )
    b += code(_part("countdown.py", "def countdown"), "countdown.py")
    b += downloads("countdown.py")
    b += (
        "<p>The gate <code>if n == 0:</code> splits the function into two cases. When "
        "<code>n</code> is 0, the function prints <code>liftoff</code> and makes no "
        "call. This case is called the <b>base case</b>: it is where the calls "
        "stop.</p>"
        "<p>In every other case, the <code>else</code> part prints <code>n</code> and "
        "then calls <code>countdown</code> with <code>n - 1</code>, a number one "
        "smaller. Each call is one step closer to the base case.</p>"
    )
    b += reveal(
        "Two parts. First: what does <code>countdown(3)</code> print? Second: how many "
        "times is <code>countdown</code> called, and which call takes the base case?",
        output("3\n2\n1\nliftoff", "verified from a run")
        + "<p>The first part: 3, then 2, then 1, then <code>liftoff</code>.</p>"
        "<p>The second part: four calls. <code>countdown(3)</code> calls "
        "<code>countdown(2)</code>, which calls <code>countdown(1)</code>, which calls "
        "<code>countdown(0)</code>. Only <code>countdown(0)</code> takes the base case, "
        "so it prints <code>liftoff</code> and calls nothing.</p>",
    )

    b += "<h3>A line after the call</h3>"
    b += (
        "<p>This version has one more line in the <code>else</code> part, after the "
        "call. The rest is the same, apart from the words each line prints.</p>"
    )
    b += code(_part("countdown_back.py", "def countdown"), "countdown_back.py")
    b += downloads("countdown_back.py")
    b += reveal(
        "It prints seven lines. Write all seven, in order, before you run it. Look at "
        "the line after the call: when does it run for <code>countdown(3)</code>?",
        output(
            """3 going down
2 going down
1 going down
liftoff
1 coming back
2 coming back
3 coming back""",
            "verified from a run",
        )
        + "<p>Each call stops at the line <code>countdown(n - 1)</code> and waits for "
        "that call to finish, the way <code>average_of</code> waited for "
        "<code>total_of</code>. So no <code>coming back</code> line can run until "
        "<code>countdown(0)</code> has printed <code>liftoff</code>.</p>"
        "<p>Then the calls finish in the opposite order to the one they started in. "
        "<code>countdown(1)</code> was the last call to start waiting, so it prints "
        "<code>1 coming back</code> first. <code>countdown(3)</code> started first and "
        "waited longest, so <code>3 coming back</code> is the last line.</p>"
        + _calls_figure(),
    )

    b += "<h3>No base case</h3>"
    b += (
        "<p>Here is the first <code>countdown</code> with the base case taken out. There "
        "is no <code>if</code> and no <code>else</code>: the function prints "
        "<code>n</code> and calls itself, every time.</p>"
    )
    b += code(s["no_base_case"])
    b += reveal(
        "Is there any call to <code>countdown</code> here that does not call "
        "<code>countdown</code> again? Say yes or no, and what you think happens when "
        "it runs.",
        output("RecursionError: maximum recursion depth exceeded", "last line of the error")
        + output(
            """lines printed before the error: 999
first three: 3, 2, 1
last number printed: -995""",
            "counted from the same run",
        )
        + "<p>No. Nothing stops the calls: <code>n</code> goes "
        "past 0 to -1, -2, -3, and keeps going down, and every call makes another "
        "call.</p>"
        "<p>Python has a limit on how many calls can be waiting at the same time. This "
        "program reached that limit after printing 999 numbers, from 3 down to -995, "
        "and Python stopped it with a <code>RecursionError</code>.</p>"
        "<p>So a recursive function needs two things: a base case, and calls that get "
        "closer to the base case each time. A countdown that called "
        "<code>countdown(n + 1)</code> would have a base case and would never reach it, "
        "because <code>n</code> would go up from 3 and never be 0.</p>",
    )
    return b


def _circles():
    b = '<h2><span class="num">3</span>Circles inside circles<span class="mins">25 minutes</span></h2>'
    b += (
        "<p>A recursive function can draw. The function below draws a circle, then calls "
        "itself to draw a smaller circle inside it.</p>"
        '<div class="now"><p><b>Do this now.</b> Download <code>circles.py</code> with '
        "the button below, but do not run it yet. Read <code>draw_circles</code> first, "
        "and answer the question under it before you run the program.</p></div>"
    )
    b += downloads("circles.py")
    b += (
        "<p>The top of the file names every number the program uses. "
        "<code>PAPER</code> and <code>INK</code> are the two colours.</p>"
    )
    b += code(_part("circles.py", "import pygame", "\n\n\ndef draw_circles"), "circles.py")
    b += code(_part("circles.py", "def draw_circles", "\n\n\nscreen ="))
    b += (
        "<p><code>pygame.draw.circle</code> is the one from session 5: the window, a "
        "colour, the centre as an (x, y) pair, and the radius. Here it has a fifth "
        "value, <code>THICK</code>, which is 3. With a fifth value, pygame draws only "
        "the edge of the circle, that many pixels thick, and leaves the inside empty. "
        "Without it, the circle would be filled in.</p>"
        "<p><code>radius / 2</code> is half the radius. The new centre is "
        "<code>x + radius / 2</code>, half a radius to the right. The smaller circle's "
        "right edge is then half its own radius further on, which is "
        "<code>x + radius</code>: the same place as the bigger circle's right edge. So "
        "the smaller circle sits inside the right side of the bigger one and touches "
        "it.</p>"
        "<p>The base case is a call where <code>radius</code> is less than "
        "<code>SMALLEST</code>, which is 10. In that call the gate "
        "<code>if radius &gt;= SMALLEST:</code> says no, and there is no "
        "<code>else</code>, so the call draws nothing and makes no call.</p>"
        "<p>This is the bottom of the file. It is the window loop from session 3, and "
        "every frame it calls <code>draw_circles</code> once, with the centre of the "
        "window and <code>BIGGEST</code>, which is 160.</p>"
    )
    b += code(_part("circles.py", "screen ="))
    b += reveal(
        "Work out two things before you run it. First: how many circles does the "
        "window show, and what is the radius of each one? Second: how many times is "
        "<code>draw_circles</code> called in one frame, counting the call that draws "
        "nothing? Then run <code>circles.py</code> and count the circles.",
        output(
            """calls to draw_circles in one frame: 6
circles drawn in one frame: 5
  radius 160, centre (320, 200)
  radius 80, centre (400, 200)
  radius 40, centre (440, 200)
  radius 20, centre (460, 200)
  radius 10, centre (470, 200)""",
            RUN,
        )
        + _shots([(
            "recursion_circles.png",
            "Five circle outlines on a cream background. Each one is half the size of "
            "the last and touches the right edge of the biggest circle.",
            "<b>circles.py.</b> Five circles, all touching at the right.",
        )])
        + "<p>The first part: five circles. The radius halves on each call: 160, 80, "
        "40, 20, 10.</p>"
        "<p>The second part: six calls. The call with radius 10 still draws, because 10 "
        "is not less than 10, and it calls <code>draw_circles</code> with radius 5. "
        "That sixth call is the base case: 5 is less than 10, so it draws nothing.</p>",
    )

    b += "<h3>Two circles inside every circle</h3>"
    b += (
        "<p>Every call so far has made one call. Add a second call and each circle gets "
        "two smaller circles inside it, one on each side, and each of those gets "
        "two.</p>"
        '<div class="now"><p><b>Do this now.</b> In your <code>circles.py</code>, add '
        "this line on the line under <code>draw_circles(screen, x + radius / 2, y, "
        "radius / 2)</code>, two indentation levels in, the same as the line above it. "
        "Do not run it yet.</p></div>"
    )
    b += code("        draw_circles(screen, x - radius / 2, y, radius / 2)")
    b += (
        "<p>The new call puts a circle half the size inside the left side, half a "
        "radius to the left. Here is the function with the line added. "
        "<code>circles_two.py</code> is <code>circles.py</code> with this line added "
        "and the docstrings changed to match.</p>"
    )
    b += code(_part("circles_two.py", "def draw_circles", "\n\n\nscreen ="), "circles_two.py")
    b += downloads("circles_two.py")
    b += reveal(
        "How many circles does the window show now? How many of them have each radius: "
        "160, 80, 40, 20, and 10?",
        output(
            """calls to draw_circles in one frame: 63
circles drawn in one frame: 31
  radius 160: 1 circle
  radius 80: 2 circles
  radius 40: 4 circles
  radius 20: 8 circles
  radius 10: 16 circles""",
            RUN,
        )
        + _shots([(
            "recursion_circles_two.png",
            "One big circle outline. Inside it, two circles side by side, each with two "
            "circles inside it, down to a row of sixteen small circles across the middle.",
            "<b>circles_two.py.</b> 31 circles. The smallest ones make a row across the "
            "middle.",
        )])
        + "<p>31 circles. Every circle that is drawn now makes two calls, so each "
        "radius has twice as many circles as the radius before it: 1, 2, 4, 8, 16. "
        "1 + 2 + 4 + 8 + 16 is 31.</p>"
        "<p>The 16 circles of radius 10 each make two calls with radius 5. That is 32 "
        "calls that take the base case, so <code>draw_circles</code> runs 31 + 32 = 63 "
        "times in every frame.</p>",
    )
    b += (
        "<p>All 31 circles are drawn before the window shows the frame, so you cannot "
        "see the order they are drawn in. The program that checked this page recorded "
        "each circle as it was drawn.</p>"
    )
    b += reveal(
        "The right call comes before the left call in the function. After the circle of "
        "radius 160, which circle is drawn next? Is the left circle of radius 80 drawn "
        "second, or later?",
        output(
            """the first six circles drawn, in order:
  1: radius 160, centre (320, 200)
  2: radius 80, centre (400, 200)
  3: radius 40, centre (440, 200)
  4: radius 20, centre (460, 200)
  5: radius 10, centre (470, 200)
  6: radius 10, centre (450, 200)
the radius 80 circle on the left is circle number 17""",
            RUN,
        )
        + "<p>Next is the right circle of radius 80. That call makes its own right call "
        "before anything else, and so does the next one, so circles 2 to 5 run down the "
        "right side: 80, 40, 20, 10.</p>"
        "<p>The left circle of radius 80 is drawn later, as circle 17. Its call has to "
        "wait until the call for the right circle of radius 80 has finished, and that "
        "call draws 15 circles: itself, 2 of radius 40, 4 of radius 20, and 8 of radius "
        "10. The big circle, then those 15, then the left circle of radius 80, makes it "
        "number 17. This is the order from <code>countdown_back.py</code>: a call waits "
        "until the call it made has finished.</p>",
    )
    return b


def _tree():
    b = '<h2><span class="num">4</span>A tree made of smaller trees<span class="mins">20 minutes</span></h2>'
    b += (
        "<p>In session 5, each tree was a trunk with a round clump of leaves. This tree "
        "is drawn a different way. A tree is two branches with a smaller tree on the "
        "end of each branch, and the smallest tree of all is one leaf. That description "
        "of a tree has a smaller tree inside it, the same way <code>draw_tree</code> "
        "calls <code>draw_tree</code>.</p>"
        '<div class="now"><p><b>Do this now.</b> Download <code>tree.py</code> with the '
        "button below. Read <code>draw_tree</code> and answer the first question before "
        "you run it.</p></div>"
    )
    b += downloads("tree.py")
    b += (
        "<p>The top of the file. <code>MIDDLE</code>, <code>GROUND</code>, and "
        "<code>TRUNK_TOP</code> place the trunk: it goes up the middle of the window "
        "from y = 390 to y = 300, and the first two branches start at its top.</p>"
    )
    b += code(_part("tree.py", "import pygame", "\n\n\ndef draw_tree"), "tree.py")
    b += code(_part("tree.py", "def draw_tree", "\n\n\nscreen ="))
    b += (
        "<p><code>depth</code> is how many levels of branches the tree has. The base "
        "case is depth 0: a tree with no levels is a leaf, a small green circle. Any "
        "other depth draws two branches, one up to the left and one up to the right, "
        "then calls <code>draw_tree</code> at the end of each branch with "
        "<code>depth - 1</code>. Each call is one level closer to a leaf.</p>"
        "<p>The smaller trees are smaller in two ways. <code>spread / 2</code> makes "
        "each one half as wide. <code>rise * 0.7</code> makes its branches 0.7 times as "
        "tall, which is a bit more than half, so the branches get steeper as they go "
        "up.</p>"
        "<p><code>pygame.draw.line</code> is the one from session 9: the window, a "
        "colour, the start point, the end point, and the thickness. The thickness here "
        "is <code>depth + 1</code>. Each call has its own <code>depth</code>, and the "
        "calls nearest the trunk have the biggest depth, so the lowest branches are the "
        "thickest.</p>"
    )
    b += reveal(
        "The tree starts at depth 1: two branches with a leaf on the end of each. Work "
        "out the branches and the leaves at depth 2 and at depth 3. Then: how many "
        "leaves at depth 8?",
        output(
            """one frame at each depth:
  depth  branches  leaves  calls to draw_tree
      0         0       1                   1
      1         2       2                   3
      2         6       4                   7
      3        14       8                  15
      4        30      16                  31
      5        62      32                  63
      6       126      64                 127
      7       254     128                 255
      8       510     256                 511""",
            RUN,
        )
        + "<p>The first part: depth 2 has 6 branches and 4 leaves, and depth 3 has 14 "
        "branches and 8 leaves. Each new level puts two branches where each leaf was, "
        "so the number of leaves doubles, and the new branches are twice as many as the "
        "old leaves: 2, then 2 + 4, then 2 + 4 + 8.</p>"
        "<p>The second part: 256 leaves at depth 8. The leaves double eight times from "
        "1: 2, 4, 8, 16, 32, 64, 128, 256.</p>"
        "<p><code>draw_tree</code> is called once for every leaf and once for every "
        "place where two branches start. At depth 3 that is 8 leaves and 7 places, so "
        "15 calls.</p>",
    )
    b += (
        "<p>This is the bottom of <code>tree.py</code>. The window loop is the one from "
        "<code>circles.py</code>, with two keys, as in session 4.</p>"
        "<p>For each event, <code>up</code> holds <code>True</code> if the event is a "
        "press of the UP key, and <code>False</code> if it is anything else. A "
        "comparison gives <code>True</code> or <code>False</code>, and a variable can "
        "store that value like any other. <code>up</code> stores two comparisons "
        "joined with <code>and</code>, so it is <code>True</code> only when both are. "
        "<code>down</code> does the same for the DOWN key.</p>"
        "<p>UP adds a level, but only while <code>depth</code> is under "
        "<code>MOST_DEPTH</code>, which is 8. DOWN takes a level away, but only while "
        "<code>depth</code> is over 0. The terminal prints the new depth after each "
        "change. The trunk is drawn first, one pixel thicker than the lowest "
        "branches.</p>"
    )
    b += code(_part("tree.py", "screen ="))
    b += reveal(
        "Run <code>tree.py</code>. Before you press anything, say what the terminal "
        "prints when you press DOWN twice, then UP nine times. Then do it and watch the "
        "window.",
        output(
            """depth 0
depth 1
depth 2
depth 3
depth 4
depth 5
depth 6
depth 7
depth 8""",
            "verified from a headless run: DOWN twice, then UP nine times",
        )
        + "<p>The first DOWN takes the depth from 1 to 0 and prints <code>depth 0</code>. "
        "The second DOWN prints nothing: the gate needs <code>depth &gt; 0</code>, and "
        "0 is not more than 0. At depth 0 the window shows the base case on its own: "
        "the trunk with one leaf on top.</p>"
        "<p>The first eight UP presses take the depth from 0 to 8, one line each. The "
        "ninth prints nothing, because 8 is not under <code>MOST_DEPTH</code>.</p>"
        + _shots([
            (
                "recursion_tree_0.png",
                "A thin brown trunk with one small green dot on top.",
                "<b>Depth 0.</b> The base case: one leaf on the trunk.",
            ),
            (
                "recursion_tree_3.png",
                "A brown trunk that splits in two, then each branch splits in two, "
                "then again, with eight green dots at the ends.",
                "<b>Depth 3.</b> 14 branches and 8 leaves.",
            ),
        ])
        + _shots([(
            "recursion_tree_8.png",
            "A thick trunk that splits again and again into thinner branches, with a "
            "solid band of green dots across the top.",
            "<b>Depth 8.</b> 510 branches and 256 leaves. The leaves are so close "
            "together that they make a green band.",
        )]),
    )
    b += "<h3>Why shapes like these are useful</h3>"
    b += (
        "<p>The circles and the tree are each made of smaller copies of themselves. A "
        "shape like this is called a <b>recursive structure</b>. Programs meet "
        "recursive structures in many places: the folders on a computer, which hold "
        "files and other folders; a web page, which is made of boxes inside boxes; a "
        "menu whose items open smaller menus; and a game that looks at every move it "
        "could make, then at every reply to each move, then at every reply to "
        "those.</p>"
        "<p>With the loops from this course, each level of folders inside folders "
        "would need its own loop, written inside the loop for the level above, so the "
        "program would have to know how deep the folders go. A recursive function calls "
        "itself for each smaller part, so the same few lines work for any number of "
        "levels.</p>"
    )
    return b


def _your_turn(s):
    b = '<h2><span class="num">5</span>Write your own<span class="mins">10 minutes</span></h2>'
    b += (
        "<p>Three short recursive functions to write, one line at a time. Each question "
        "shows a line with a blank and three choices. Ask the room to pick before you "
        "click. A wrong choice says why it does not fit, and the right choice shows the "
        "finished line and why it is right.</p>"
        "<p>Each function needs the two things from section 2: a base case, and a call "
        "that gets closer to the base case. Write <code>stairs</code> and "
        "<code>add_up</code> in new files of their own. The bullseye has a starter file "
        "with the window already written.</p>"
    )

    # ---- stairs ----
    stairs = _root_file("stairs.py").rstrip("\n")
    b += "<h3>A staircase of stars</h3>"
    b += (
        "<p><code>stairs(n)</code> prints a row of <code>n</code> stars, then a row of "
        "<code>n - 1</code> stars, and so on, down to a row of 1 star. When it is "
        "finished, <code>stairs(4)</code> prints this:</p>"
    )
    b += output("****\n***\n**\n*", "target output")
    b += (
        "<p>To make a row, multiply a string by a whole number: Python repeats the "
        "string that many times.</p>"
    )
    b += code(s["repeat"])
    b += reveal(
        "What does this line print?",
        output("****", "verified from a run")
        + '<p>Four stars: the string <code>"*"</code> four times.</p>',
    )
    b += line_picks("s14-stairs", stairs, [
        {"label": "Line 6",
         "q": "The base case is <code>n</code> equal to 0: there is no row to print, so "
              "the call does nothing. As in <code>draw_circles</code>, that needs only a "
              "gate and no <code>else</code>. Which gate?",
         "blank": "    if n ____ 0:",
         "line": "    if n > 0:",
         "right": ">",
         "wrong": [(">=", "Then the call with <code>n</code> equal to 0 passes the gate "
                          "too, and prints an empty row under the staircase."),
                   ("==", "The gate says yes only when <code>n</code> is 0. 4 is not 0, "
                          "so <code>stairs(4)</code> prints nothing at all.")],
         "why": "The gate says yes for 4, 3, 2, and 1, so each of those calls prints a row. "
                "For 0 it says no, and with no <code>else</code> that call does nothing. "
                "That is the base case."},
        {"label": "Line 7",
         "q": "Inside the gate, print this call's row. How many stars does the row have?",
         "blank": '        print("*" * ____)',
         "line": '        print("*" * n)',
         "right": "n",
         "wrong": [("4", "Every row would have 4 stars, so the staircase would be four "
                         "rows of 4."),
                   ('"n"', "<code>\"n\"</code> is a string, not a number. Python stops "
                           "with <code>TypeError: can't multiply sequence by non-int of "
                           "type 'str'</code>.")],
         "why": "Each call has its own <code>n</code>: 4 in the first call, 3 in the next, "
                "and so on. So each row has one star fewer than the row above it."},
        {"label": "Line 8",
         "q": "Now the rows under this one. Which call prints them, and gets one step "
              "closer to the base case?",
         "blank": "        stairs(____)",
         "line": "        stairs(n - 1)",
         "right": "n - 1",
         "wrong": [("n", "The call gets the same number every time, so it never reaches "
                         "0. It prints rows of 4 stars until Python stops it with "
                         "<code>RecursionError</code>."),
                   ("0", "The next call is the base case straight away, so only the first "
                         "row is printed.")],
         "why": "<code>n - 1</code> is one smaller each time: 4, 3, 2, 1, then 0, which is "
                "the base case. The calls stop there."},
    ])
    b += reveal(
        "Run it and check it matches the target output. For <code>stairs(4)</code>, "
        "how many times is <code>stairs</code> called, counting the call that prints "
        "nothing?",
        "<p>Five calls. <code>stairs(4)</code>, <code>stairs(3)</code>, "
        "<code>stairs(2)</code>, and <code>stairs(1)</code> print a row each. "
        "<code>stairs(0)</code> is the base case and prints nothing.</p>",
    )

    # ---- add_up ----
    add_up = _root_file("add_up.py").rstrip("\n")
    steps = []
    total = 0
    for n in range(0, 5):
        if n == 0:
            steps.append("add_up(0) returns 0")
        else:
            steps.append(f"add_up({n}) returns {n} + {total} = {n + total}")
        total += n
    b += "<h3>A total</h3>"
    b += (
        "<p><code>add_up(n)</code> returns the total of the whole numbers from 1 to "
        "<code>n</code>. <code>add_up(4)</code> is 1 + 2 + 3 + 4, which is 10. This "
        "function returns a value, like <code>total_of</code> in the opener, so the "
        "base case and the other case each need a <code>return</code> line. The total "
        "up to 4 is 4 plus the total up to 3.</p>"
        "<p>When it is finished, these three lines at the bottom of the file print "
        "this:</p>"
    )
    b += code(_part("add_up.py", "print("))
    b += output(
        """add_up(4) is 10
add_up(10) is 55
add_up(100) is 5050""",
        "target output",
    )
    b += line_picks("s14-add-up", add_up, [
        {"label": "Line 6",
         "q": "The base case is the call with nothing left to add. Which gate finds "
              "it?",
         "blank": "    if n == ____:",
         "line": "    if n == 0:",
         "right": "0",
         "wrong": [("1", "Then <code>add_up(1)</code> is the base case and returns 0, "
                         "so the 1 is never added. <code>add_up(4)</code> would be 9."),
                   ("n", "<code>n == n</code> is True for every <code>n</code>, so the "
                         "first call would take the base case. <code>add_up(4)</code> "
                         "would be 0.")],
         "why": "When <code>n</code> is 0 there are no numbers left to add. Every call "
                "makes <code>n</code> one smaller, so the calls always reach 0."},
        {"label": "Line 7",
         "q": "What does the base case return?",
         "blank": "        return ____",
         "line": "        return 0",
         "right": "0",
         "wrong": [("1", "Then every total is 1 too big. <code>add_up(4)</code> would "
                         "be 11."),
                   ("add_up(n - 1)", "The base case would make a call, to "
                                     "<code>add_up(-1)</code>, and the numbers would "
                                     "never reach 0 again. The run ends in "
                                     "<code>RecursionError</code>.")],
         "why": "The total of no numbers is 0. The base case returns it without making a "
                "call, so the calls stop here."},
        {"label": "Line 9",
         "q": "Every other case: the total up to <code>n</code> is <code>n</code> plus "
              "the total up to one less. What goes after the plus sign?",
         "blank": "        return n + ____",
         "line": "        return n + add_up(n - 1)",
         "right": "add_up(n - 1)",
         "wrong": [("add_up(n)", "The call gets the same number every time, so it never "
                                 "reaches 0. The run ends in "
                                 "<code>RecursionError</code>."),
                   ("n - 1", "There is no call, so only two numbers are added. "
                             "<code>add_up(4)</code> would be 4 + 3, which is 7.")],
         "why": "<code>add_up(n - 1)</code> returns the total up to one less. Adding "
                "<code>n</code> to it gives the total up to <code>n</code>, and this "
                "line returns it."},
    ])
    b += reveal(
        "Run it and check it matches the target output. For <code>add_up(4)</code>, "
        "how many calls are made, and which one returns first?",
        "<p>Five calls, from <code>add_up(4)</code> down to <code>add_up(0)</code>. "
        "<code>add_up(0)</code> returns first, because it is the base case and makes no "
        "call. Each other call waits for the value of the call it made, the way "
        "<code>average_of</code> waited for <code>total_of</code>, then adds its own "
        "<code>n</code> and returns the result. The calls finish in this order:</p>"
        "<pre><code>" + "\n".join(steps) + "</code></pre>",
    )

    # ---- bullseye ----
    bull = _root_file("bullseye.py")
    first = bull[: bull.index("def draw_bullseye")].count("\n") + 1
    func = _part("bullseye.py", "def draw_bullseye", "\n\n\nscreen =")
    b += "<h3>A bullseye</h3>"
    b += (
        "<p>This is the target: a red circle, a white circle on top of it, then red, "
        "then white, each one 20 pixels smaller in radius, down to a small red circle in "
        "the middle.</p>"
    )
    b += _shots([(
        "recursion_bullseye.png",
        "A target of red and white rings on a cream background, with a small red circle "
        "in the middle.",
        "<b>The target.</b> Your <code>bullseye_start.py</code> should draw this once "
        "<code>draw_bullseye</code> is written.",
    )])
    b += (
        '<div class="now"><p><b>Do this now.</b> Download <code>bullseye_start.py</code> '
        "with the button below. Write <code>draw_bullseye</code> in place of the comment "
        f"<code># this function goes here</code>, which is line {first}.</p></div>"
    )
    b += downloads("bullseye_start.py")
    b += code(_part("bullseye_start.py", "import pygame"), "bullseye_start.py")
    b += (
        "<p>The window loop already calls "
        "<code>draw_bullseye(screen, BIGGEST, RED, WHITE)</code>. <code>colour</code> "
        "is the colour of the circle this call draws, and <code>other</code> is the "
        "colour of the next one. With no fifth value, <code>pygame.draw.circle</code> "
        "fills the circle in, which is what a bullseye needs.</p>"
    )
    b += line_picks("s14-bullseye", func, [
        {"label": f"Line {first + 2}",
         "q": "The base case: when <code>radius</code> is 0, there is no circle left to "
              "draw. Which gate lets every other call through?",
         "blank": "    if radius ____ 0:",
         "line": "    if radius > 0:",
         "right": ">",
         "wrong": [("<", "The gate asks whether 180 is less than 0. It is not, so the "
                         "first call draws nothing and makes no call. The window stays "
                         "empty."),
                   ("==", "The gate asks whether the radius is exactly 0. 180 is not, so "
                          "the first call draws nothing, and the window stays empty.")],
         "why": "Every radius from 180 down to 20 is more than 0, so those calls draw. "
                "The call with radius 0 is the base case: the gate says no, and it draws "
                "nothing."},
        {"label": f"Line {first + 3}",
         "q": "Draw this call's circle. Which colour does it use?",
         "blank": "        pygame.draw.circle(screen, ____, (CENTRE_X, CENTRE_Y), radius)",
         "line": "        pygame.draw.circle(screen, colour, (CENTRE_X, CENTRE_Y), radius)",
         "right": "colour",
         "wrong": [("RED", "Every call would draw red, whatever colour it was given. The "
                           "window would show one red disc."),
                   ("other", "The colours would be the wrong way round: the biggest "
                             "circle white, and the middle one white too.")],
         "why": "<code>colour</code> is the colour this call was given. The first call "
                "gets <code>RED</code>, so the biggest circle is red."},
        {"label": f"Line {first + 4}",
         "q": "Now the smaller bullseye on top: <code>STEP</code> smaller, with the "
              "colours taking turns. What goes in the two blanks?",
         "blank": "        draw_bullseye(screen, radius - STEP, ____, ____)",
         "line": "        draw_bullseye(screen, radius - STEP, other, colour)",
         "right": ("other", "colour"),
         "wrong": [(("colour", "other"), "The next call gets the same colour first, so "
                                         "every circle is red. The window shows one red "
                                         "disc."),
                   (("WHITE", "RED"), "Every call after the first gets "
                                      "<code>WHITE</code> first, so only the biggest "
                                      "circle is red: a red ring around a white disc.")],
         "why": "The next call gets the two colours in the other order, so it draws in "
                "<code>other</code>, and passes <code>colour</code> on for the call after "
                "it. The colours take turns: red, white, red, and so on."},
    ], first=first, whole="Show the whole function")
    b += reveal(
        "Run it. How many times is <code>draw_bullseye</code> called in each frame, "
        "counting the call that draws nothing? What colour is the circle in the "
        "middle?",
        output(
            """calls to draw_bullseye in one frame: 10
circles drawn in one frame: 9
  radius 180, red
  radius 160, white
  radius 140, red
  radius 120, white
  radius 100, red
  radius 80, white
  radius 60, red
  radius 40, white
  radius 20, red""",
            RUN,
        )
        + "<p>Ten calls. The radius goes down by 20 each time, from 180 to 20, which is "
        "nine circles. The tenth call has radius 0, the base case, and draws "
        "nothing.</p>"
        "<p>The middle circle is red. The colours swap on every call, so the first, "
        "third, fifth, seventh, and ninth circles are red, and the ninth is the one in "
        "the middle.</p>",
    )
    return b


def day14():
    """Session 14: recursion, drawn in pygame, then three functions to write."""
    s = _snippets()
    b = masthead(
        "14",
        TITLE,
        "Date to be set",
        "A function can call itself. Today that draws circles inside circles and a "
        "tree made of smaller trees, and then you write three of your own.",
    )
    b += _opener()
    b += _countdown(s)
    b += _circles()
    b += _tree()
    b += _your_turn(s)
    b += exits(
        "You can point at the base case in <code>countdown.py</code> and in "
        "<code>circles.py</code>, and say why the calls stop. You worked out how many "
        "circles <code>circles.py</code> draws before you ran it.",
        "Floor, plus you added the second call to <code>draw_circles</code>, worked "
        "out 31 circles before you ran it, and can say why <code>1 coming back</code> "
        "is printed before <code>3 coming back</code>. You wrote <code>stairs</code> "
        "in section 5.",
        "Middle, plus you wrote <code>add_up</code> and <code>draw_bullseye</code> in "
        "section 5, and each one matches its target.",
    )
    b += panel(
        ["MP7", "MP8"],
        "<p>10 opener, 20 countdown, 25 circles, 20 tree, 10 write your own, 5 close. "
        "If time is short, cut the drawing-order question in section 3 first. Keep "
        "<code>stairs</code> in section 5: the middle exit uses it.</p>",
        "<p>The common fault is a base case that is never reached. "
        "<code>countdown.py</code> with <code>countdown(n + 1)</code> in place of "
        "<code>countdown(n - 1)</code> ends in <code>RecursionError</code>. Ask the "
        "student what the parameter does on each call and whether it gets closer to "
        "the base case.</p>"
        "<p>Watch where students put the second call in section 3. Two indentation "
        "levels in, under the first call, is right. One level in puts it outside the "
        "gate, so every call makes a call, and the run ends in "
        "<code>RecursionError: maximum recursion depth exceeded</code>. At the left "
        "edge it runs once, before the window exists, and ends in "
        "<code>NameError: name 'screen' is not defined</code>.</p>"
        "<p>In section 5, an <code>add_up</code> with <code>n + add_up(n - 1)</code> "
        "but no <code>return</code> in front of it returns <code>None</code>, and the "
        "run ends in <code>TypeError: unsupported operand type(s) for +: 'int' and "
        "'NoneType'</code>. A <code>draw_bullseye</code> that passes "
        "<code>colour, other</code> without swapping them draws all nine circles red, "
        "so the window shows one red disc. Every fault on this panel was checked by "
        "running it.</p>"
        "<p>Students often expect to see the circles or branches appear one at a time. "
        "Everything is drawn inside one frame before <code>pygame.display.flip()</code>, "
        "which is why the drawing order in section 3 is given as recorded output.</p>",
        retouch=(
            "Session 2's functions that call other functions: the caller waits for the "
            "return value, then carries on. Also session 9's "
            "<code>pygame.draw.line</code> with a thickness, and session 4's key events."
        ),
        extras=(
            "<h3>Files</h3><p><code>countdown.py</code>, <code>countdown_back.py</code>, "
            "<code>circles.py</code>, <code>circles_two.py</code>, <code>tree.py</code>, "
            "and for section 5 <code>stairs.py</code>, <code>add_up.py</code>, "
            "<code>bullseye_start.py</code> (the download) and <code>bullseye.py</code> "
            "(finished). <code>verify_recursion.py</code> runs the code "
            "blocks that are not files of their own, runs the four pygame programs "
            "headless while recording every <code>pygame.draw</code> call, presses the "
            "keys in <code>tree.py</code>, and saved the window pictures on this page. "
            "The drawing order and the counts per frame come from it.</p>"
            "<h3>Lifted this week</h3><p>Recursion: a function that calls itself, the "
            "base case, <code>RecursionError</code>. A fifth value in "
            "<code>pygame.draw.circle</code> draws an outline that many pixels thick. A "
            "comparison stored in a variable as <code>True</code> or <code>False</code> "
            "(<code>up</code> and <code>down</code> in <code>tree.py</code>). A string "
            "times a whole number, <code>\"*\" * n</code>, repeats the string.</p>"
            "<p>The answers to section 5 are on the page: each question's right choice "
            "shows its line, and each function has a button that shows it whole.</p>"
        ),
    )
    b += pager(("wed13_demo_day.html", "Session 13: the demo"), None)
    return b
