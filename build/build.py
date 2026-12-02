"""Generate the Advanced Python GitHub Pages site.

Flat repo, inline CSS and JS, hub as homepage, no index.html.
"""

import html
import os
import re

from hl import highlight

_HERE = os.path.dirname(os.path.abspath(__file__))
# Shipped layout: build/ sits inside the repo and pages go to the repo root.
# Dev layout: pages go to ./site next to this file.
OUT = os.path.join(_HERE, "site") if os.path.isdir(os.path.join(_HERE, "site")) \
    else os.path.dirname(_HERE)

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?'
    "family=Bricolage+Grotesque:opsz,wght@12..96,400..800&"
    "family=DM+Sans:wght@400;500;700&"
    "family=JetBrains+Mono:wght@400;700&display=swap\" rel=\"stylesheet\">"
)

# Lecture Light, shared with the beginner course: built for a projector in a room
# with the lights on. Light ground, near-black text, few accents, no hairlines.
CSS = """
:root{
  --paper:#F4F0E6; --card:#FFFDF7; --ink:#17181B; --ink-soft:#4A4D53; --rule:#D3CBB8;
  --teal:#0E4D52; --teal-deep:#0A3A3E; --clay:#9C2B22;
  --ochre:#8A5A00; --ochre-line:#D99B12; --ochre-tint:#FBF2DC;
  --green:#1D5B39; --green-tint:#E8F1E9; --green-ink:#122B1C;
  --code-bg:#EDE7D9;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:'DM Sans',system-ui,sans-serif; font-size:18px; font-weight:500;
  line-height:1.65;
}
.wrap{max-width:1080px; margin:0 auto}
a{color:var(--teal)}
a:focus-visible,button:focus-visible{outline:3px solid var(--ochre-line); outline-offset:3px}

/* masthead */
header.top{
  background:var(--teal); color:#FFFDF7;
  border-bottom:6px solid var(--ochre-line); padding:30px 22px 26px;
}
.eyebrow{
  font-family:'JetBrains Mono',monospace; font-size:13px; letter-spacing:.14em;
  text-transform:uppercase; color:#F2D89B; margin:0 0 10px; font-weight:700;
}
h1{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:800;
  font-size:clamp(29px,4.8vw,44px); line-height:1.1; margin:0 0 10px;
}
h2{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:700;
  font-size:25px; line-height:1.2; margin:0 0 12px; color:var(--teal-deep);
}
h3{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:700;
  font-size:20px; margin:18px 0 8px; color:var(--teal-deep);
}
h4{
  font-family:'Bricolage Grotesque','DM Sans',sans-serif; font-weight:700;
  font-size:17px; margin:16px 0 6px; color:var(--ink);
}
header.top h1,header.top h2{color:#FFFDF7}
.sub{color:#EAE3D2; margin:0 0 16px; font-size:19px; font-weight:400; max-width:70ch}
.dates{
  display:flex; flex-wrap:wrap; gap:10px; margin-top:16px;
  font-family:'JetBrains Mono',monospace; font-size:13.5px;
}
.pill{
  border:2px solid rgba(255,253,247,.4); border-radius:999px; padding:5px 13px;
  background:rgba(255,253,247,.08);
}
.pill b{color:#F2D89B; font-weight:700}

/* sections */
main{padding:28px 22px 12px}
section{
  background:var(--card); border:2px solid var(--rule); border-radius:6px;
  padding:22px 24px; margin:0 0 20px;
}
section.opener{border-left:8px solid var(--green)}
section.chunk{border-left:8px solid var(--ochre-line)}
section.brief{border-left:8px solid var(--teal)}
.chunk-no{
  font-family:'JetBrains Mono',monospace; font-size:13px; letter-spacing:.12em;
  text-transform:uppercase; color:var(--ochre); margin:0 0 8px; font-weight:700;
}
p{margin:0 0 14px; max-width:72ch}
ul,ol{margin:0 0 14px; padding-left:24px}
li{margin:0 0 8px; max-width:70ch}
ul.tight li{margin:0 0 5px}
.two{display:grid; gap:0 30px; grid-template-columns:1fr}
@media(min-width:760px){.two{grid-template-columns:1fr 1fr}}

/* code and output */
code,pre{
  /* JetBrains Mono ligatures turn != into a slashed equals and <= into a single
     glyph; students then type a character that does not exist. Keep every
     operator as the keys that produce it. */
  font-variant-ligatures:none; font-feature-settings:"liga" 0,"calt" 0,"dlig" 0;
}
code{
  font-family:'JetBrains Mono',monospace; font-size:.9em; font-weight:700;
  background:var(--code-bg); color:#1E2A2B; padding:2px 6px; border-radius:3px;
}
pre{
  font-family:'JetBrains Mono',monospace; font-size:19px; line-height:1.6;
  background:var(--code-bg); color:var(--ink); border:2px solid var(--rule);
  border-left:6px solid #B9AF96; border-radius:4px;
  padding:16px 18px; overflow-x:auto; margin:0 0 16px; font-weight:500;
}
pre code{background:none; padding:0; font-size:inherit; font-weight:inherit; color:inherit}
/* code split into labelled parts: the label says what the part does and when it runs */
.parts{margin:0 0 16px}
.part{border:2px solid var(--rule); border-left:8px solid #B9AF96; border-radius:4px;
  background:var(--code-bg); margin:0 0 6px}
.part .plabel{margin:0; padding:8px 16px 0; font-size:15px; font-weight:700; color:var(--ink-soft)}
.part pre{border:0; border-radius:0; margin:0; padding:4px 16px 10px; background:transparent}
.part.once{border-left-color:var(--teal)} .part.once .plabel{color:var(--teal-deep)}
.part.frame{border-left-color:var(--ochre-line); background:#F6EEDB} .part.frame .plabel{color:var(--ochre)}
.part.after{border-left-color:var(--clay)} .part.after .plabel{color:var(--clay)}
/* a part that asks first: the code, then a button, then the label */
.part.ask pre{padding-top:10px}
.part.ask button.rev{font-size:15px; padding:6px 14px; margin:0 16px 10px}
.part.ask .ans{margin:0 16px; padding:8px 0 10px}
.part.ask .ans .plabel{padding:0}
/* Python code, colored with the hues of VS Code's light theme, each darkened to at
   least 7:1 contrast on white so it reads when projected with the lights on */
pre.py{background:#FFFFFF; color:#1F1F1F; border:2px solid var(--rule);
  border-left:6px solid #B9AF96}
.part pre.py{background:#FFFFFF; border:0; border-radius:0; padding:10px 16px}
.predict > pre.py{background:#FFFFFF}
pre.py .hk{color:#8A00B0} pre.py .hs{color:#0000FF} pre.py .hf{color:#6A4E14}
pre.py .hc{color:#135C70} pre.py .hv{color:#001080} pre.py .hn{color:#00579A}
pre.py .hq{color:#A31515} pre.py .he{color:#B00000} pre.py .hd{color:#035F3E}
pre.py .hm{color:#006400}
/* Indent guides on every code block, the lines VS Code draws down each step of
   indentation, so even a line shown on its own shows how far in it goes. VS Code's
   are 1px and light grey, which vanish on a projector with the lights on, so these are
   6px and #595959, which clears 7:1 on white like the code colors. Each four-space step
   is one box holding its four spaces, or on a blank line one space drawn by the CSS and
   not part of the text, so it is exactly as tall as a line wherever it sits and the
   bars join up. The spaces never wrap, even where the printed worksheet lets code wrap.
   A border rather than a shadow, so the bars print. */
pre.py .ig{
  display:inline-block; width:4ch; vertical-align:top; white-space:pre;
  border-left:6px solid #595959;
}
pre.py .ig:empty::before{content:" "}
.fname{
  font-family:'JetBrains Mono',monospace; font-size:12.5px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--ink-soft); margin:0 0 6px; font-weight:700;
}
.out{margin:0 0 16px}
.out .tag{
  font-family:'JetBrains Mono',monospace; font-size:12.5px; letter-spacing:.1em;
  text-transform:uppercase; color:var(--green); margin:0 0 7px; font-weight:700;
  display:block;
}
.out pre{background:var(--green-tint); border-color:#A9C6B2; border-left:6px solid var(--green); color:var(--green-ink)}
/* a long error line wraps instead of scrolling out of sight */
.out pre.wrap{white-space:pre-wrap; overflow-wrap:anywhere}

/* predict and reveal */
.predict{
  border:2px dashed var(--ochre); border-radius:5px;
  padding:16px 18px; margin:0 0 16px; background:var(--ochre-tint);
}
.predict b{color:var(--ochre)}
.predict > pre{background:var(--card)}
button.rev{
  font-family:'DM Sans',sans-serif; font-size:16px; font-weight:700;
  background:var(--teal); color:#FFFDF7; border:0; border-radius:4px;
  padding:10px 18px; cursor:pointer; margin:4px 0 0;
}
button.rev:hover{background:var(--teal-deep)}
.toolbar{display:flex; gap:12px; flex-wrap:wrap; margin:0 0 20px}
a.btn{
  display:inline-block; font-family:'DM Sans',sans-serif; font-size:17px; font-weight:700;
  background:var(--teal); color:#FFFDF7; text-decoration:none; border-radius:4px;
  padding:12px 20px; border:2px solid var(--teal);
}
a.btn:hover{background:var(--teal-deep)}
a.btn.quiet{background:var(--card); color:var(--teal)}
a.btn.quiet:hover{background:#EFE9DA}
.ans{display:none; margin-top:16px; padding-top:16px; border-top:2px solid var(--rule)}
.ans.show{display:block}
.ans > :last-child{margin-bottom:0}
/* a step everyone does now, before going on */
.now{border:2px solid var(--teal); border-left:8px solid var(--teal); border-radius:5px;
  padding:16px 18px; margin:0 0 18px; background:#E7F0EE}
.now b{color:var(--teal-deep)} .now > :last-child{margin-bottom:0}
.strip{border:2px solid var(--rule); border-radius:5px; background:var(--card); padding:14px 16px; margin:0 0 16px}
.strip-controls{display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin:0 0 12px}
.strip-controls button{font-family:'DM Sans',sans-serif; font-size:17px; font-weight:700; background:var(--teal);
  color:#FFFDF7; border:0; border-radius:4px; padding:9px 16px; cursor:pointer; min-width:56px}
.strip-controls button:hover{background:var(--teal-deep)}
.strip-controls button.quiet{background:var(--card); color:var(--teal); border:2px solid var(--rule)}
.strip-key{font-family:'JetBrains Mono',monospace; font-size:18px; padding:0 6px}
.strip-key b{font-size:26px; color:var(--teal)}
.strip-word{font-size:16px; color:var(--ink-soft); margin-left:auto}
.strip-word input{font-family:'JetBrains Mono',monospace; font-size:17px; width:9em; margin-left:6px;
  padding:6px 8px; border:2px solid var(--rule); border-radius:4px; background:#fff; color:var(--ink)}
.strip-rows{overflow-x:auto; padding-bottom:4px}
.strip-row{display:flex; gap:3px; margin:0 0 3px; min-width:max-content}
.strip-label{font-family:'JetBrains Mono',monospace; font-size:12px; color:var(--ink-soft); width:52px;
  display:flex; align-items:center; text-transform:uppercase; letter-spacing:.08em}
.strip-cell{font-family:'JetBrains Mono',monospace; font-size:20px; font-weight:700; width:30px; height:38px;
  display:flex; align-items:center; justify-content:center; border:2px solid var(--rule); border-radius:3px;
  background:#fff; font-variant-ligatures:none}
.strip-row.top .strip-cell{cursor:pointer}
.strip-row.bottom .strip-cell{background:var(--ochre-tint)}
.strip-cell.on,.strip-row.bottom .strip-cell.on{background:var(--teal); color:#FFFDF7; border-color:var(--teal)}
.strip-say{font-size:18px; margin:10px 0 0; min-height:1.6em}
@media (max-width:760px){.strip-word{margin-left:0}}
@media print{.strip-controls,.strip-say{display:none}}
.hintset{border:2px solid var(--rule); border-radius:5px; padding:12px 16px; margin:0 0 12px;
  background:var(--card)}
.hintset > p:first-child{margin:0 0 8px}
.hintset .ans{margin-top:10px; padding-top:10px}
.hintset .ans pre{margin-bottom:10px}
/* a What goes next? question: the line with a blank, then one button for each
   choice, in the same style as the beginner course */
.predict p.q{font-weight:700}
.predict p.q b{color:var(--clay)}
.choices button.rev{
  display:block; width:100%; text-align:left; margin:0 0 10px;
  background:var(--card); color:var(--ink); border:2px solid var(--teal);
  font-size:18px; padding:12px 16px; white-space:pre-wrap;
}
.choices.code button.rev{font-family:'JetBrains Mono',monospace; font-variant-ligatures:none}
.choices button.rev:hover{background:var(--ochre-tint)}
.choices button.rev[aria-expanded="true"]{border-width:4px}
.choices .ans{margin:0 0 14px; padding:10px 0 2px 14px; border-top:0}
.choices .ans[data-kind="yes"]{border-left:8px solid var(--green)}
.choices .ans[data-kind="no"]{border-left:8px solid var(--clay)}
.choices .ans p{margin:0 0 12px}
.choices .ans b{color:var(--ink)}
.note{font-size:16.5px; color:var(--ink-soft); border-left:4px solid var(--rule);
  padding-left:14px; margin:0 0 14px}
.sofar,.whole{margin:0 0 16px}
.sofar .ans,.whole .ans{margin-top:12px; padding-top:0; border-top:0}
.bug{
  background:#F7E4E1; border:2px solid var(--clay); border-left:8px solid var(--clay);
  border-radius:5px; padding:14px 16px; margin:0 0 18px; color:#3A1512;
}
.bug b{color:var(--clay)}
.flag{
  background:#F7E4E1; border:2px solid var(--clay); border-left:8px solid var(--clay);
  border-radius:5px; padding:14px 16px; margin:0 0 20px; font-size:16.5px; color:#3A1512;
}
.flag b{color:var(--clay)}

/* tables */
table{border-collapse:collapse; width:100%; margin:0 0 16px; font-size:16.5px}
th,td{border:2px solid var(--rule); padding:9px 11px; text-align:left; vertical-align:top;
  overflow-wrap:anywhere}
th{background:#EFE9DA; font-weight:700; font-size:15px; color:var(--teal-deep)}
td code{font-size:.86em}

/* exits */
.exits{display:grid; gap:14px; grid-template-columns:1fr}
@media(min-width:760px){.exits{grid-template-columns:repeat(3,1fr)}}
.exit{border:2px solid var(--rule); border-radius:5px; padding:16px; background:var(--card)}
.exit p{margin:0; font-size:16.5px}
.exit .lab{
  font-family:'JetBrains Mono',monospace; font-size:12.5px; letter-spacing:.1em;
  text-transform:uppercase; margin:0 0 8px; font-weight:700; display:block;
}
.exit:nth-child(1){border-top:6px solid var(--green)}
.exit:nth-child(1) .lab{color:var(--green)}
.exit:nth-child(2){border-top:6px solid var(--ochre-line)}
.exit:nth-child(2) .lab{color:var(--ochre)}
.exit:nth-child(3){border-top:6px solid var(--clay)}
.exit:nth-child(3) .lab{color:var(--clay)}

/* teacher panel and the capstone block */
section.panel{border-left:8px solid var(--clay)}
section.panel > h2{color:var(--clay)}
.panel p,.panel li{font-size:16.5px}
.std{font-family:'JetBrains Mono',monospace; font-weight:700; color:var(--teal); margin-right:6px}
.stdline{max-width:80ch; margin:0 0 10px; padding-left:1.4em; text-indent:-1.4em}
.mapnote{font-size:15px; color:var(--ink-soft); border-left:4px solid var(--rule); padding-left:14px}

/* pager and footer */
nav.pager{
  max-width:1080px; margin:0 auto; padding:8px 22px 34px;
  display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap;
  font-family:'JetBrains Mono',monospace; font-size:14px;
}
nav.pager a,nav.pager .none{
  text-decoration:none; font-weight:700; border:2px solid var(--rule);
  background:var(--card); border-radius:4px; padding:10px 14px;
}
nav.pager a{color:var(--teal)}
nav.pager a:hover{background:#EFE9DA}
nav.pager .none{color:var(--ink-soft); border-style:dashed}
footer{
  background:#EAE4D5; border-top:4px solid var(--teal); padding:22px 22px 36px;
  font-size:15px; color:var(--ink-soft);
}
footer p{margin:0}

/* hub */
.grid{margin:0}
.row{
  border:2px solid var(--rule); border-left:8px solid var(--teal); border-radius:5px;
  margin:0 0 12px; padding:14px 16px; background:var(--card);
  display:grid; grid-template-columns:44px 84px 1fr; gap:6px 14px; align-items:baseline;
}
.row .n{font-family:'JetBrains Mono',monospace; font-size:24px; font-weight:700; color:var(--teal)}
.row .d{font-family:'JetBrains Mono',monospace; font-size:13px; color:var(--ink-soft)}
.row .t{font-weight:700; font-size:19px}
.row .t a{text-decoration:none}
.row .s{display:block; font-weight:400; font-size:16px; color:var(--ink-soft); max-width:62ch}
.row.off{border-left-color:var(--clay); background:#FBF9F3}
.row.extra{border-left-color:var(--ochre-line); background:var(--ochre-tint)}
.row.extra .n{color:var(--ochre)}
.row.off .n{color:var(--clay)}

@media (max-width:760px){
  pre{font-size:15px}
  body{font-size:17px} main{padding:22px 16px 8px} header.top{padding:24px 16px 20px}
  section{padding:18px 16px} .row{grid-template-columns:38px 1fr}
  .row .d{grid-column:2} .row .t{grid-column:2}
  table{table-layout:fixed} th,td{padding:7px 8px}
}
@media print{
  pre{font-size:15.5px}
  body{background:#fff; font-size:11pt}
  header.top{background:#fff; color:#111; border-bottom:3px solid #111}
  header.top h1,header.top .sub,header.top .eyebrow,.pill b{color:#111}
  .pill{border-color:#666}
  button.rev{display:none} .ans{display:block}
  pre.py,.part pre.py,.predict > pre.py{background:#fff; border:1px solid #999}
  nav.pager,footer,.toolbar{display:none}
  section,.exit{background:#fff; break-inside:avoid} pre{border:1px solid #999}
  a{color:#111}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important; animation:none!important}}
"""

JS = """
document.addEventListener('click', function(e){
  var b = e.target.closest('button.rev');
  if(!b) return;
  var box = document.getElementById(b.dataset.target);
  if(!box) return;
  var open = box.classList.toggle('show');
  b.textContent = open ? (b.dataset.hide || 'Hide') : (b.dataset.show || 'Show');
  b.setAttribute('aria-expanded', open ? 'true' : 'false');
  var group = b.closest('.choices');
  if(!group || !open) return;
  group.querySelectorAll('button.rev').forEach(function(o){
    if(o === b) return;
    var ob = document.getElementById(o.dataset.target);
    if(ob){ ob.classList.remove('show'); }
    o.setAttribute('aria-expanded', 'false');
  });
});
"""


def esc(s):
    """Escape text for HTML."""
    return html.escape(s, quote=False)


def code(text, fname=None, context=None):
    """Return a block of Python, colored the way VS Code colors it.

    context is the whole program when text is only part of it, so a name is colored
    by what it is in the whole program.
    """
    out = ""
    if fname:
        out += f'<p class="fname">{esc(fname)}</p>\n'
    out += ('<pre class="py"><code>' + indent_guides(highlight(text.rstrip("\n"), context))
            + "</code></pre>\n")
    return out


def indent_guides(colored):
    """Put each four-space step of indentation in its own guide span.

    colored is code that hl.py has colored, one line of code per line of text. Each
    step's four spaces go inside <span class="ig">, which the CSS draws as a thick
    bar down its left edge: the indent guides VS Code shows. A blank
    line inside an indented block gets empty guide spans, as many steps as the lines
    above and below it share, so the bars run through it unbroken the way they do in
    VS Code. The spaces stay spaces and nothing is added to the text, so code copied
    from a page pastes with its indentation as it was.
    """
    lines = colored.split("\n")
    steps = [(len(ln) - len(ln.lstrip(" "))) // 4 if ln.strip() else None for ln in lines]
    out = []
    for i, ln in enumerate(lines):
        n = steps[i]
        if n is None:
            above = next((s for s in reversed(steps[:i]) if s is not None), 0)
            below = next((s for s in steps[i + 1:] if s is not None), 0)
            out.append('<span class="ig"></span>' * min(above, below) + ln)
        else:
            out.append('<span class="ig">    </span>' * n + ln[4 * n:])
    return "\n".join(out)


def output(text, label="verified output"):
    """Return a verified-output block."""
    return (
        f'<div class="out"><span class="tag">{esc(label)}</span>'
        "<pre><code>" + html.escape(text.rstrip("\n")) + "</code></pre></div>\n"
    )


_rev = [0]


def reveal(question, answer, show="Show the answer", hide="Hide the answer"):
    """Return a predict box plus a reveal button and hidden answer."""
    _rev[0] += 1
    rid = f"a{_rev[0]}"
    return (
        f'<div class="predict"><b>Predict first.</b> {question}\n'
        f'<button class="rev" data-target="{rid}" data-show="{esc(show)}" '
        f'data-hide="{esc(hide)}" aria-expanded="false" aria-controls="{rid}">{esc(show)}</button>\n'
        f'<div class="ans" id="{rid}">{answer}</div></div>\n'
    )


FOOTER = (
    "<footer><div class=\"wrap\"><p>Advanced Python, Robofun Fall 2026. Second printing, "
    "13 September 2026. Built by a generator; the page, not the file, is the source of "
    "truth for output, because every quoted line came from a run.</p></div></footer>\n"
)


def _wrap_h2s(fragment):
    """Wrap each top-level h2 block of fragment in a card section."""
    pieces = re.split(r"(?=<h2)", fragment)
    out = pieces[0]
    for piece in pieces[1:]:
        m = re.match(
            r'<h2><span class="num">(\d+)</span>(.*?)<span class="mins">(.*?)</span></h2>',
            piece,
        )
        if m:
            num, title, mins = m.groups()
            cls = "opener" if num == "1" else "chunk"
            head = (
                f'<section class="{cls}"><p class="chunk-no">Section {num} &middot; '
                f"{mins}</p><h2>{title}</h2>"
            )
            out += head + piece[m.end():] + "</section>\n"
        else:
            out += "<section>" + piece + "</section>\n"
    return out


def sectionize(body):
    """Split a page body into header, sectioned main content, and pager."""
    header, rest = body.split("</header>", 1)
    header += "</header>"
    parts = re.split(
        r'(?=<section class="panel"|<section class="chunk answers"|<div class="exits">|'
        r'<nav class="pager">)',
        rest,
    )
    main = ""
    nav = ""
    for part in parts:
        if part.startswith('<nav class="pager">'):
            nav = part
        elif part.startswith('<section class="panel"') or part.startswith(
            '<section class="chunk answers"'
        ):
            main += part
        elif part.startswith('<div class="exits">'):
            main += '<section class="brief"><h2>Exits</h2>' + part + "</section>\n"
        else:
            main += _wrap_h2s(part)
    return header, main, nav


def laddered(question, hints, answer, slug):
    """Return a predict box with hints that open one inside the other, then the answer.

    Hint 2's button is inside hint 1, hint 3's inside hint 2, and the answer button is
    inside the last hint, so a reader opens them in order.
    """
    aid = f"ladder-{slug}-answer"
    inner = (
        f'<button class="rev" data-target="{aid}" data-show="Show the answer" '
        f'data-hide="Hide the answer" aria-expanded="false" aria-controls="{aid}">'
        "Show the answer</button>\n"
        f'<div class="ans" id="{aid}">{answer}</div>\n'
    )
    for n in range(len(hints), 0, -1):
        hid = f"ladder-{slug}-{n}"
        inner = (
            f'<button class="rev" data-target="{hid}" data-show="Hint {n}" '
            f'data-hide="Hide hint {n}" aria-expanded="false" aria-controls="{hid}">'
            f"Hint {n}</button>\n"
            f'<div class="ans" id="{hid}">{hints[n - 1]}{inner}</div>\n'
        )
    return f'<div class="predict ladder"><b>Predict first.</b> {question}\n{inner}</div>\n'


# ---- What goes next? questions with three choices, as in the beginner course ----

_ORDINALS = ["first", "second"]


def fill_blanks(blank, fills):
    """Put one fill in each ____ of a blanked line, in order."""
    parts = blank.split("____")
    assert len(parts) - 1 == len(fills), f"{blank!r} has {len(parts) - 1} blanks, not {len(fills)}"
    out = parts[0]
    for fill, rest in zip(fills, parts[1:]):
        out += fill + rest
    return out


def pick_block(sid, step, program):
    """Return one What goes next? question: the line with blanks, then three choices.

    step holds label, q, blank (the line with ____ in it), line (the finished line),
    right (the fill, or a tuple of two fills), wrong (two (fill, why) pairs) and why,
    and may hold a note. A wrong choice opens one sentence that says why it does not
    fit. The right choice opens the finished line and why it is right for this program.
    The build stops unless the right choice gives exactly the line and each wrong one
    gives something else. The order of the choices is worked out from sid, so the
    right one is not always in the same place.
    """
    def tup(f):
        return f if isinstance(f, tuple) else (f,)

    right = tup(step["right"])
    wrong = [(tup(f), why) for f, why in step["wrong"]]
    assert len(wrong) == 2 and len({right} | {f for f, _ in wrong}) == 3, f"{sid}: choices repeat"
    for text in [step["why"]] + [why for _, why in wrong]:
        assert text.strip().endswith((".", "!", "?")), f"{sid}: {text}"
    blank = step["blank"]
    n = blank.count("____")
    assert n == len(right) and n <= 2, f"{sid}: one or two blanks, one fill for each"
    assert fill_blanks(blank, right) == step["line"], f"{sid}: the right choice does not give the line"
    for fills, _ in wrong:
        assert fill_blanks(blank, fills) != step["line"], f"{sid}: a wrong choice gives the line"
    yes = "<p><b>Yes.</b></p>" + code(step["line"], context=program) + f"<p>{step['why']}</p>"
    if step.get("note"):
        yes += f"<p>{step['note']}</p>"
    options = [(right, "yes", yes)] + [
        (f, "no", f"<p><b>Not this one.</b> {why}</p>") for f, why in wrong
    ]
    shift = sum(ord(c) for c in sid) % 3
    options = options[shift:] + options[:shift]
    buttons = ""
    for letter, (fills, kind, body) in zip("ABC", options):
        if len(fills) == 1:
            text = f"{letter}.  {fills[0]}"
        else:
            text = f"{letter}.  " + "    ".join(
                f"{_ORDINALS[k]} blank: {f}" for k, f in enumerate(fills)
            )
        cid = f"{sid}-{letter.lower()}"
        shown = html.escape(text, quote=True)
        buttons += (
            f'<button class="rev" data-target="{cid}" aria-controls="{cid}" '
            f'aria-expanded="false" data-show="{shown}" data-hide="{shown}">{shown}</button>'
            f'<div class="ans" id="{cid}" data-kind="{kind}">{body}</div>\n'
        )
    how = "Pick what goes in the blank." if n == 1 else "Pick what goes in the two blanks."
    return (
        f'<div class="predict ladder"><p class="q"><b>{step["label"]}. What goes next?</b> '
        f'{step["q"]}</p>\n' + code(blank, context=program)
        + f'<p>{how}</p>\n<div class="choices code">\n' + buttons + "</div></div>\n"
    )


def _check_step(step, program, tag):
    """A step's line must be in the program at the line number its label names."""
    lines = program.split("\n")
    wanted = [ln for ln in step["line"].split("\n") if ln.strip()]
    nums = [int(x) for x in re.findall(r"\d+", step["label"])]
    m = re.fullmatch(r"Lines (\d+) to (\d+)", step["label"])
    if m:
        nums = list(range(int(m.group(1)), int(m.group(2)) + 1))
    assert nums, f"{tag}: step label needs a line number: {step['label']!r}"
    assert [lines[n - 1] for n in nums] == wanted, f"{tag}: {step['label']} does not match the program"
    return nums


def _typed_lines(program, a, b):
    """Lines a to b of the program, to be typed as they are, as a code block."""
    lines = program.split("\n")[a - 1:b]
    while lines and not lines[0].strip():
        lines, a = lines[1:], a + 1
    while lines and not lines[-1].strip():
        lines, b = lines[:-1], b - 1
    if not lines:
        return ""
    where = (f"Line {a}, type this line as it is." if a == b
             else f"Lines {a} to {b}, type these lines as they are.")
    return f'<p class="note">{where}</p>\n' + code("\n".join(lines), context=program)


def toggle(rid, show, hide, inner):
    """One button that opens one block."""
    return (
        f'<button class="rev" data-target="{rid}" aria-controls="{rid}" aria-expanded="false" '
        f'data-show="{esc(show)}" data-hide="{esc(hide)}">{esc(show)}</button>'
        f'<div class="ans" id="{rid}">{inner}</div>\n'
    )


def line_picks(tag, program, steps, start=None, first=1, whole="Show the whole program"):
    """Write a program one line at a time: a question with three choices for each step.

    program is the finished text from line first on; the lines between the questions
    are shown to be typed as they are, so the file reads from the top down. Every
    step's line is checked against the program at the line its label names, so a
    label cannot drift from the code. start, if given, is the program so far, behind a
    button; the whole program is behind a button after the last question.
    """
    out = ""
    if start:
        out += '<div class="sofar">' + toggle(
            f"{tag}-start", "Show the program so far", "Hide the program so far", code(start)
        ) + "</div>\n"
    lines = program.split("\n")
    full = "\n" * (first - 1) + program
    done = first - 1
    for j, st in enumerate(steps):
        nums = _check_step(st, full, tag)
        if min(nums) > done + 1:
            out += _typed_lines(full, done + 1, min(nums) - 1)
        done = max(done, max(nums))
        out += pick_block(f"{tag}-l{j + 1}", st, full)
    if done < first - 1 + len(lines):
        out += _typed_lines(full, done + 1, first - 1 + len(lines))
    out += '<div class="whole">' + toggle(
        f"{tag}-whole", whole, whole.replace("Show", "Hide", 1), code(program)
    ) + "</div>\n"
    return out


_part = [0]


def labelled_code(source, parts, fname=None, ask=True):
    """Return source split into labelled parts.

    parts is a list of (first line, label, kind). Each part runs from the line that
    starts with its first line up to the next part. kind is "once", "frame", "after",
    or "" and sets the colour. Every non-blank line of source must land in a part.

    With ask, each label is hidden under a button that asks what the code does, so a
    reader says what they think before reading it. An answer key passes ask=False and
    shows every label.
    """
    lines = source.rstrip("\n").split("\n")
    starts = []
    at = 0
    for first, _label, _kind in parts:
        while not lines[at].strip().startswith(first):
            at += 1
        starts.append(at)
        at += 1
    assert all(not ln.strip() for ln in lines[: starts[0]]), "lines before the first part"
    out = f'<p class="fname">{esc(fname)}</p>\n' if fname else ""
    out += '<div class="parts">'
    for k, (_first, label, kind) in enumerate(parts):
        end = starts[k + 1] if k + 1 < len(parts) else len(lines)
        chunk = "\n".join(lines[starts[k]:end]).strip("\n")
        if not ask:
            out += (
                f'<div class="part {kind}"><p class="plabel">{label}</p>'
                f'<pre class="py"><code>{indent_guides(highlight(chunk, source))}</code></pre></div>'
            )
            continue
        _part[0] += 1
        pid = f"part-{_part[0]}"
        many = sum(1 for ln in chunk.split("\n") if ln.strip()) > 1
        q = (
            "What do you think these lines of code do?"
            if many
            else "What do you think this line of code does?"
        )
        out += (
            f'<div class="part ask {kind}"><pre class="py"><code>{indent_guides(highlight(chunk, source))}'
            "</code></pre>"
            f'<button class="rev" data-target="{pid}" data-show="{q}" '
            f'data-hide="Hide the answer" aria-expanded="false" aria-controls="{pid}">'
            f'{q}</button><div class="ans" id="{pid}"><p class="plabel">{label}</p>'
            "</div></div>"
        )
    return out + "</div>\n"


def answer_key(content, slug, intro):
    """Return an answer-key card: one button that shows or hides everything in it."""
    rid = f"key-{slug}"
    return (
        f'<section class="chunk answers"><h2>Answer key</h2><p>{intro}</p>'
        f'<button class="rev" data-target="{rid}" data-show="Show the answer key" '
        f'data-hide="Hide the answer key" aria-expanded="false" aria-controls="{rid}">'
        f'Show the answer key</button>\n<div class="ans" id="{rid}">{content}</div>'
        "</section>\n"
    )


def downloads(*files, extra=""):
    """Return a row of download buttons, one per file, then any extra buttons.

    Each file is a name, or a pair (file on the site, name it saves as).
    """
    out = '<div class="toolbar">'
    for f in files:
        href, save = (f, f) if isinstance(f, str) else f
        out += (
            f'<a class="btn quiet" href="{esc(href)}" download="{esc(save)}">'
            f"Download {esc(save)}</a>"
        )
    return out + extra + "</div>\n"


def page(filename, title, body, head_extra=""):
    """Write one self-contained page."""
    header, main, nav = sectionize(body)
    doc = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n{FONTS}\n<style>{CSS}</style>\n{head_extra}"
        "</head>\n<body>\n"
        f'{header}\n<main><div class="wrap">\n{main}</div></main>\n{nav}{FOOTER}'
        f"<script>{JS}</script>\n</body>\n</html>\n"
    )
    path = os.path.join(OUT, filename)
    with open(path, "w") as f:
        f.write(doc)
    return path


def masthead(serial, title, when, lede, time="4:00 to 5:30", length="90 minutes",
             eyebrow=None):
    """Return the page masthead: the teal band with the eyebrow, title, and pills.

    Pass time=None to leave out the Time pill, for a page used outside class, and
    eyebrow to replace the line above the title.
    """
    if eyebrow is None:
        eyebrow = (
            f"Advanced Python &middot; Robofun &middot; Session {int(serial)} of 14"
            if serial
            else "Robofun &middot; Fall 2026 &middot; 110 West End Avenue"
        )
    return (
        '<header class="top"><div class="wrap">'
        f'<p class="eyebrow">{eyebrow}</p><h1>{esc(title)}</h1>'
        f'<p class="sub">{esc(lede)}</p>'
        f'<div class="dates"><span class="pill"><b>When</b> {esc(when)}</span>'
        + (f'<span class="pill"><b>Time</b> {esc(time)}</span>' if time else "")
        + f'<span class="pill"><b>Length</b> {esc(length)}</span></div>'
        "</div></header>\n"
    )


def pager(prev, nxt):
    """Return the previous/next/hub navigation."""
    p = (
        f'<a href="{prev[0]}">&larr; {esc(prev[1])}</a>'
        if prev
        else '<span class="none">&larr; start of term</span>'
    )
    n = (
        f'<a href="{nxt[0]}">{esc(nxt[1])} &rarr;</a>'
        if nxt
        else '<span class="none">end of term &rarr;</span>'
    )
    return (
        f'<nav class="pager">{p}<a href="advanced_python_hub.html">Course hub</a>{n}</nav>\n'
    )


def validate(paths):
    """Check the generated pages for the usual breakages."""
    problems = []
    names = {os.path.basename(p) for p in paths}
    for p in paths:
        base = os.path.basename(p)
        with open(p) as f:
            doc = f.read()

        for tag in ["div", "pre", "code", "table", "header", "nav", "button", "p",
                    "section", "main", "footer", "h2"]:
            o = len(re.findall(rf"<{tag}[\s>]", doc))
            c = len(re.findall(rf"</{tag}>", doc))
            if o != c:
                problems.append(f"{base}: <{tag}> {o} open vs {c} close")

        btns = re.findall(r'data-target="([^"]+)"', doc)
        ids = re.findall(r'class="ans" id="([^"]+)"', doc)
        if sorted(btns) != sorted(ids):
            problems.append(
                f"{base}: {len(btns)} reveal buttons vs {len(ids)} answer boxes"
            )
        if len(btns) != len(set(btns)):
            problems.append(f"{base}: duplicate reveal ids")

        raw = re.findall(r"<pre(?: class=\"[^\"]*\")?><code>(.*?)</code></pre>", doc, re.S)
        blocks = [re.sub(r'<span class="(?:h\w|ig)">|</span>', "", blk) for blk in raw]
        # every step of indentation in a code block sits in an indent guide span, so
        # the hints can draw VS Code's guides; a guide span holds four spaces or, on a
        # blank line, nothing
        for blk in re.findall(r'<pre class="py"><code>(.*?)</code></pre>', doc, re.S):
            if any(ln.startswith("    ") for ln in blk.split("\n")):
                problems.append(f"{base}: indentation without indent guides in a code block")
                break
            if any(s not in ("    ", "") for s in re.findall(r'<span class="ig">(.*?)</span>', blk)):
                problems.append(f"{base}: an indent guide span that is not four spaces")
                break
        for block in blocks:
            if "<" in block or ">" in block:
                problems.append(f"{base}: unescaped angle bracket in a code block")
                break

        for href in re.findall(r'href="([^"#h][^"]*)"', doc):
            if href.endswith(".html") and href not in names:
                problems.append(f"{base}: link to missing page {href}")
        for href in re.findall(r'href="([^"#:]+)"', doc):
            if not href.endswith(".html") and not os.path.exists(
                os.path.join(os.path.dirname(p), href)
            ):
                problems.append(f"{base}: link to missing file {href}")

        saves = {}
        for m in re.finditer(r'<a [^>]*href="([^"]+)"[^>]*\bdownload(?:="([^"]*)")?', doc):
            saves[m.group(2) or os.path.basename(m.group(1))] = m.group(1)
        shown = "\n".join(
            html.unescape(blk) for blk in blocks
        )
        here = os.path.dirname(p)
        for mod in sorted(set(re.findall(r"^\s*(?:import|from)\s+(\w+)", shown, re.M))):
            if os.path.exists(os.path.join(here, mod + ".py")) and mod + ".py" not in saves:
                problems.append(f"{base}: code imports {mod} but nothing downloads {mod}.py")
        for name in sorted(set(re.findall(r'"([\w-]+\.(?:csv|txt))"', shown))):
            if os.path.exists(os.path.join(here, name)) and name not in saves:
                problems.append(f"{base}: code reads {name} but nothing downloads it")

        if "\u2014" in doc or "\u2013" in doc:
            problems.append(f"{base}: contains an em or en dash")
        if "&mdash;" in doc or "&ndash;" in doc:
            problems.append(f"{base}: contains a dash entity")
        for cell in re.findall(r'<p class="stdline"><span class="std">[^<]*</span>(.*?)</p>', doc, re.S):
            txt = re.sub(r"<[^>]+>", "", cell).strip()
            if txt.endswith((":", ";", "such as", "such as by", "by")):
                problems.append(f"{base}: standard statement is a truncated stem: {txt[-40:]!r}")
        if "localStorage" in doc or "sessionStorage" in doc:
            problems.append(f"{base}: uses blocked browser storage")
        if "index.html" in doc:
            problems.append(f"{base}: references index.html")
    return problems
