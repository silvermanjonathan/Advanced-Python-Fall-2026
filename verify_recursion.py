"""Check every output quoted on the session 14 page.

The terminal programs run as they are. The code blocks that are not files of their own
are the strings in SNIPPETS below; the page generator reads them from this file, so the
code on the page and the code run here cannot drift apart. The pygame programs run
without a screen: every pygame.draw call in a frame is recorded, key presses are sent
as pygame events on chosen passes through the loop, and screenshots go to the folder
named in SHOTS, if set.
"""

import os
import subprocess
import sys

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame

SHOTS = os.environ.get("SHOTS", "")

SNIPPETS = {
    "no_base_case": '''def countdown(n):
    """Print n, then count down from n - 1. This version has no base case."""
    print(n)
    countdown(n - 1)


countdown(3)''',
    "repeat": 'print("*" * 4)',
}


def run_source(source):
    """Run source in a fresh Python. Return its printed lines and its last error line."""
    done = subprocess.run(
        [sys.executable, "-c", source], capture_output=True, text=True, timeout=60
    )
    errors = done.stderr.strip().splitlines()
    return done.stdout.splitlines(), (errors[-1] if errors else "no error")


def after_function(source, name, new_def):
    """Return source with new_def placed after the function called name."""
    start = source.index(f"def {name}(")
    end = source.index("\n\n\n", start)
    return source[:end] + "\n\n\n" + new_def + source[end:]


# ---- the terminal programs ----

print("--- countdown with no base case ---")
lines, last = run_source(SNIPPETS["no_base_case"])
print(f"lines printed before the error: {len(lines)}")
print(f"first three: {', '.join(lines[:3])}")
print(f"last number printed: {lines[-1]}")
print(f"last line of the error: {last}")

print("--- a string times a whole number ---")
lines, last = run_source(SNIPPETS["repeat"])
print("\n".join(lines))

print("--- add_up.py with no return in the else part (for the teacher panel) ---")
src = open("add_up.py").read()
assert src.count("        return n + add_up(n - 1)") == 1, "add_up.py has changed"
lines, last = run_source(src.replace("        return n + add_up(n - 1)", "        n + add_up(n - 1)"))
print(f"last line of the error: {last}")


print("--- the wrong choices in section 5's stairs and add_up questions ---")
for name, line, wrong in [
    ("stairs.py", "    if n > 0:", "    if n >= 0:"),
    ("stairs.py", "    if n > 0:", "    if n == 0:"),
    ("stairs.py", 'print("*" * n)', 'print("*" * 4)'),
    ("stairs.py", 'print("*" * n)', 'print("*" * "n")'),
    ("stairs.py", "        stairs(n - 1)", "        stairs(n)"),
    ("stairs.py", "        stairs(n - 1)", "        stairs(0)"),
    ("add_up.py", "    if n == 0:", "    if n == 1:"),
    ("add_up.py", "    if n == 0:", "    if n == n:"),
    ("add_up.py", "        return 0", "        return 1"),
    ("add_up.py", "        return 0", "        return add_up(n - 1)"),
    ("add_up.py", "        return n + add_up(n - 1)", "        return n + add_up(n)"),
    ("add_up.py", "        return n + add_up(n - 1)", "        return n + n - 1"),
]:
    src = open(name).read()
    assert src.count(line) == 1, line
    lines, last = run_source(src.replace(line, wrong))
    shown = repr(lines[:6]) + (" ..." if len(lines) > 6 else "")
    print(f"{name} with {wrong.strip()}: {len(lines)} lines {shown}; error: {last}")


# ---- the pygame programs ----

def key(k):
    """Return a key press event for key k."""
    return pygame.event.Event(pygame.KEYDOWN, key=k)


def run_window(filename, frames, shot_at=None, events_at=None, watch=None, track=None,
               source=None):
    """Run filename (or source, if given) for frames passes through its loop, headless.

    Return the program's variables, the pygame.draw calls made in each frame (a list
    per frame of (kind, arguments)), how many times the function called watch ran in
    each frame, and the value of the variable called track in each frame. shot_at maps
    a pass number to the name of a screenshot to save.
    """
    count = {"n": 0}
    drawn = []
    calls = []
    this_frame = []
    watched = {"n": 0}
    tracked = []
    ns = {"__name__": "__main__"}
    real_get = pygame.event.get
    real_flip = pygame.display.flip
    real_circle = pygame.draw.circle
    real_line = pygame.draw.line
    events_at = events_at or {}
    shot_at = shot_at or {}

    def fake_get(*a, **k):
        count["n"] += 1
        events = list(real_get(*a, **k))
        if count["n"] in events_at:
            events.append(events_at[count["n"]])
        if count["n"] >= frames:
            events.append(pygame.event.Event(pygame.QUIT))
        return events

    def fake_flip(*a, **k):
        real_flip(*a, **k)
        drawn.append(list(this_frame))
        calls.append(watched["n"])
        tracked.append(ns.get(track))
        this_frame.clear()
        watched["n"] = 0
        if SHOTS and count["n"] in shot_at:
            path = os.path.join(SHOTS, shot_at[count["n"]])
            pygame.image.save(pygame.display.get_surface(), path)

    def fake_circle(*a, **k):
        this_frame.append(("circle", a))
        return real_circle(*a, **k)

    def fake_line(*a, **k):
        this_frame.append(("line", a))
        return real_line(*a, **k)

    def profile(frame, event, arg):
        if event == "call" and frame.f_code.co_name == watch:
            watched["n"] += 1

    pygame.event.get = fake_get
    pygame.display.flip = fake_flip
    pygame.draw.circle = fake_circle
    pygame.draw.line = fake_line
    sys.setprofile(profile)
    try:
        exec(compile(source or open(filename).read(), filename, "exec"), ns)
    finally:
        sys.setprofile(None)
        pygame.event.get = real_get
        pygame.display.flip = real_flip
        pygame.draw.circle = real_circle
        pygame.draw.line = real_line
    return ns, drawn, calls, tracked


def num(v):
    """Write a number without a .0 on the end when it is whole."""
    return f"{v:g}"


print("--- circles.py, 5 frames ---")
ns, drawn, calls, _ = run_window("circles.py", 5, {5: "recursion_circles.png"}, watch="draw_circles")
frame = drawn[-1]
print(f"calls to draw_circles in one frame: {calls[-1]}")
print(f"circles drawn in one frame: {len(frame)}")
for kind, a in frame:
    print(f"  radius {num(a[3])}, centre ({num(a[2][0])}, {num(a[2][1])})")

print("--- circles_two.py, 5 frames ---")
ns, drawn, calls, _ = run_window("circles_two.py", 5, {5: "recursion_circles_two.png"},
                              watch="draw_circles")
frame = drawn[-1]
print(f"calls to draw_circles in one frame: {calls[-1]}")
print(f"circles drawn in one frame: {len(frame)}")
sizes = {}
for kind, a in frame:
    sizes[a[3]] = sizes.get(a[3], 0) + 1
for r in sorted(sizes, reverse=True):
    print(f"  radius {num(r)}: {sizes[r]} {'circle' if sizes[r] == 1 else 'circles'}")
print("the first six circles drawn, in order:")
for i, (kind, a) in enumerate(frame[:6]):
    print(f"  {i + 1}: radius {num(a[3])}, centre ({num(a[2][0])}, {num(a[2][1])})")
for i, (kind, a) in enumerate(frame):
    if a[3] == 80 and a[2][0] < 320:
        print(f"the radius 80 circle on the left is circle number {i + 1}")

print("--- tree.py, DOWN on passes 10 and 20, then UP on passes 30 to 110 ---")
presses = {10: key(pygame.K_DOWN), 20: key(pygame.K_DOWN)}
for i in range(9):
    presses[30 + 10 * i] = key(pygame.K_UP)
ns, drawn, calls, depths = run_window(
    "tree.py", 120,
    {15: "recursion_tree_0.png", 55: "recursion_tree_3.png",
     105: "recursion_tree_8.png"},
    events_at=presses, watch="draw_tree", track="depth",
)
rows = {}
for frame, n, d in zip(drawn, calls, depths):
    branches = sum(1 for kind, a in frame if kind == "line") - 1
    leaves = sum(1 for kind, a in frame if kind == "circle")
    rows.setdefault(d, (branches, leaves, n))
print("one frame at each depth:")
print("  depth  branches  leaves  calls to draw_tree")
for d in sorted(rows):
    branches, leaves, n = rows[d]
    print(f"  {d:>5}  {branches:>8}  {leaves:>6}  {n:>18}")
widths = sorted({a[4] for kind, a in drawn[104] if kind == "line"}, reverse=True)
print(f"line thicknesses at depth 8, trunk first: {', '.join(str(w) for w in widths)}")
print(f"depth when the window closed: {ns['depth']}")

NAMES = {(190, 40, 40): "red", (255, 255, 255): "white"}

print("--- bullseye.py, 5 frames ---")
ns, drawn, calls, _ = run_window("bullseye.py", 5, {5: "recursion_bullseye.png"},
                                 watch="draw_bullseye")
frame = drawn[-1]
print(f"calls to draw_bullseye in one frame: {calls[-1]}")
print(f"circles drawn in one frame: {len(frame)}")
for kind, a in frame:
    print(f"  radius {a[3]}, {NAMES[a[1]]}")

print("--- bullseye.py with the two colours not swapped (for the teacher panel) ---")
src = open("bullseye.py").read()
assert src.count("radius - STEP, other, colour)") == 1, "bullseye.py has changed"
ns, drawn, calls, _ = run_window(
    "bullseye.py", 5, source=src.replace("radius - STEP, other, colour)", "radius - STEP, colour, other)")
)
used = sorted({NAMES[a[1]] for kind, a in drawn[-1]})
print(f"circles drawn: {len(drawn[-1])}, colours used: {', '.join(used)}")

print("--- the wrong choices in section 5's bullseye questions ---")
for line, wrong in [
    ("    if radius > 0:", "    if radius < 0:"),
    ("    if radius > 0:", "    if radius == 0:"),
    ("pygame.draw.circle(screen, colour,", "pygame.draw.circle(screen, RED,"),
    ("pygame.draw.circle(screen, colour,", "pygame.draw.circle(screen, other,"),
    ("radius - STEP, other, colour)", "radius - STEP, colour, other)"),
    ("radius - STEP, other, colour)", "radius - STEP, WHITE, RED)"),
]:
    assert src.count(line) == 1, line
    ns, drawn, calls, _ = run_window("bullseye.py", 3, source=src.replace(line, wrong))
    rings = [NAMES[a[1]] for kind, a in drawn[-1]]
    print(f"{wrong.strip()}: {len(rings)} circles, outside to middle: {', '.join(rings) or 'none'}")
pygame.quit()

# ---- for the teacher panel: a base case that is never reached, and the second call
# added at the wrong indentation level ----

lines, last = run_source(open("countdown.py").read().replace("countdown(n - 1)", "countdown(n + 1)"))
print(f"countdown.py calling countdown(n + 1): {last}")

TWO = open("circles_two.py").read()
CALL = "        draw_circles(screen, x - radius / 2, y, radius / 2)\n"
assert TWO.count(CALL) == 1, "circles_two.py has changed; update the misplaced-call check"
for label, moved in [
    ("one level in, outside the gate", "    draw_circles(screen, x - radius / 2, y, radius / 2)\n"),
    ("at the left edge, under the function", "draw_circles(screen, x - radius / 2, y, radius / 2)\n"),
]:
    src = TWO.replace(CALL, "", 1)
    end = src.index("\n\n\nscreen =")
    src = src[:end] + "\n" + moved.rstrip("\n") + src[end:]
    done = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True,
                          timeout=60, env=dict(os.environ))
    errors = done.stderr.strip().splitlines()
    print(f"second call {label}: {errors[-1] if errors else 'no error'}")
