#!/usr/bin/env python3
"""
Devonport Treasure Hunt — print-ready card generator.

Builds one A4 PDF per stop, with cut lines and fold lines.
Re-run after editing any puzzle:  python3 game/build_pdfs.py
"""
import math, os, subprocess, shutil, pathlib

OUT = pathlib.Path(__file__).parent / "print"
OUT.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4 portrait; margin: 9mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin:0; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color:#111; }
.sheet { page-break-after: always; }
.sheet:last-child { page-break-after: auto; }
h1.title { font-size: 10.5pt; letter-spacing:.12em; text-transform:uppercase;
  border-bottom:1.5px solid #111; padding-bottom:3mm; margin:0 0 5mm; font-weight:700;
  display:flex; justify-content:space-between; align-items:baseline; gap:8mm; }
h1.title small { font-weight:400; letter-spacing:.04em; text-transform:none; color:#555;
  white-space:nowrap; font-size:8.5pt; }
.note { font-size:8.5pt; color:#444; margin:0 0 4mm; line-height:1.4; }

/* ---- cards ---- */
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:4mm; }
.card { border:1.2px dashed #999; border-radius:1.5mm; padding:4mm;
  height:58mm; display:flex; flex-direction:column; justify-content:center; align-items:center;
  text-align:center; overflow:hidden; }
.card .who { position:absolute; }
.tag { font-size:7.5pt; letter-spacing:.12em; text-transform:uppercase; color:#777;
  align-self:flex-start; margin-bottom:auto; }
.big { font-size:30pt; font-weight:700; letter-spacing:.22em; font-family:Georgia,serif; }
.huge { font-size:52pt; font-weight:700; font-family:Georgia,serif; letter-spacing:.04em; }
.mid { font-size:15pt; font-weight:700; letter-spacing:.05em; }
.sub { font-size:8.5pt; color:#555; margin-top:2mm; }

/* fold-over strip: front | back, mountain-fold down the middle */
.strip { display:grid; grid-template-columns:1fr 1fr; height:56mm; margin-bottom:4mm;
  border:1.2px dashed #999; border-radius:1.5mm; position:relative; }
.strip > div { display:flex; flex-direction:column; justify-content:center; align-items:center;
  text-align:center; padding:3mm; }
.strip .back { border-left:1.2px dotted #c00; background:#fafafa; }
.strip .tag { position:absolute; top:2.5mm; left:3.5mm; margin:0; }
.foldnote { position:absolute; left:50%; top:1mm; transform:translateX(-50%);
  font-size:6pt; color:#c00; letter-spacing:.1em; }

/* dad cards */
.dad { border:1.2px dashed #999; border-radius:1.5mm; padding:4mm 5mm; margin-bottom:3.5mm;
  min-height:34mm; display:flex; flex-direction:column; justify-content:center; }
.dad .name { font-size:8pt; letter-spacing:.16em; text-transform:uppercase; color:#777; margin-bottom:1.5mm; }
.dad .body { font-size:11.5pt; line-height:1.45; }
.dad .body b { font-size:13pt; }

.scrap { font-family:Georgia,serif; font-weight:700; letter-spacing:.26em; white-space:nowrap; }
.aged { background:#fbf7ec; }
"""

def page(title, sub, inner, note=""):
    n = f'<p class="note">{note}</p>' if note else ""
    return (f'<section class="sheet"><h1 class="title">{title}<small>{sub}</small></h1>{n}{inner}</section>')

def html(doc_title, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>{doc_title}</title><style>{CSS}</style></head><body>{body}</body></html>"

def card(tag, inner, extra=""):
    return f'<div class="card {extra}"><div class="tag">{tag}</div>{inner}<div style="margin-top:auto"></div></div>'

def strip(tag, front, back):
    return (f'<div class="strip"><span class="foldnote">▲ MOUNTAIN-FOLD HERE — PRINT FACING OUT ▲</span>'
            f'<div><div class="tag">{tag}</div>{front}</div><div class="back">{back}</div></div>')

def dad(name, body):
    return f'<div class="dad"><div class="name">{name}</div><div class="body">{body}</div></div>'

# ---------------- SVG helpers ----------------
def clock(h, m, size=34):
    cx = cy = 50; r = 44
    ma = math.radians(m*6 - 90); ha = math.radians((h % 12 + m/60)*30 - 90)
    mx, my = cx + 34*math.cos(ma), cy + 34*math.sin(ma)
    hx, hy = cx + 23*math.cos(ha), cy + 23*math.sin(ha)
    ticks = "".join(
        f'<line x1="{cx+r*math.cos(math.radians(a-90)):.1f}" y1="{cy+r*math.sin(math.radians(a-90)):.1f}" '
        f'x2="{cx+(r-6)*math.cos(math.radians(a-90)):.1f}" y2="{cy+(r-6)*math.sin(math.radians(a-90)):.1f}" '
        f'stroke="#111" stroke-width="2.5"/>' for a in range(0, 360, 30))
    return (f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 100 100">'
            f'<circle cx="50" cy="50" r="47" fill="#fff" stroke="#111" stroke-width="3"/>{ticks}'
            f'<line x1="50" y1="50" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#111" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="50" y1="50" x2="{mx:.1f}" y2="{my:.1f}" stroke="#111" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="50" cy="50" r="4" fill="#111"/></svg>')

def blank_clock(size=34):
    cx = cy = 50; r = 44
    ticks = "".join(
        f'<line x1="{cx+r*math.cos(math.radians(a-90)):.1f}" y1="{cy+r*math.sin(math.radians(a-90)):.1f}" '
        f'x2="{cx+(r-6)*math.cos(math.radians(a-90)):.1f}" y2="{cy+(r-6)*math.sin(math.radians(a-90)):.1f}" '
        f'stroke="#111" stroke-width="2.5"/>' for a in range(0, 360, 30))
    return (f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 100 100">'
            f'<circle cx="50" cy="50" r="47" fill="#fff" stroke="#111" stroke-width="3"/>{ticks}'
            f'<circle cx="50" cy="50" r="4" fill="#111"/></svg>')

W, H = 120, 80  # flag viewbox
def _svg(inner, w=46):
    return f'<svg width="{w}mm" height="{w*H/W:.1f}mm" viewBox="0 0 {W} {H}">{inner}<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#111" stroke-width="2"/></svg>'
def _swallow(inner, w=46):
    clip = f'<clipPath id="sw"><polygon points="0,0 {W},0 {W*0.72},{H/2} {W},{H} 0,{H}"/></clipPath>'
    return (f'<svg width="{w}mm" height="{w*H/W:.1f}mm" viewBox="0 0 {W} {H}">{clip}'
            f'<g clip-path="url(#sw)">{inner}</g>'
            f'<polygon points="0,0 {W},0 {W*0.72},{H/2} {W},{H} 0,{H}" fill="none" stroke="#111" stroke-width="2"/></svg>')

FLAGS = {
 "Echo":  lambda: _svg(f'<rect width="{W}" height="{H/2}" fill="#0057b8"/><rect y="{H/2}" width="{W}" height="{H/2}" fill="#d00"/>'),
 "Lima":  lambda: _svg(f'<rect width="{W/2}" height="{H/2}" fill="#f5c400"/><rect x="{W/2}" width="{W/2}" height="{H/2}" fill="#111"/>'
                       f'<rect y="{H/2}" width="{W/2}" height="{H/2}" fill="#111"/><rect x="{W/2}" y="{H/2}" width="{W/2}" height="{H/2}" fill="#f5c400"/>'),
 "India": lambda: _svg(f'<rect width="{W}" height="{H}" fill="#f5c400"/><circle cx="{W/2}" cy="{H/2}" r="22" fill="#111"/>'),
 "Alfa":  lambda: _swallow(f'<rect width="{W/2}" height="{H}" fill="#fff"/><rect x="{W/2}" width="{W/2}" height="{H}" fill="#0057b8"/>'),
 "Bravo": lambda: _swallow(f'<rect width="{W}" height="{H}" fill="#d00"/>'),
 "Tango": lambda: _svg(f'<rect width="{W/3}" height="{H}" fill="#d00"/><rect x="{W/3}" width="{W/3}" height="{H}" fill="#fff"/><rect x="{2*W/3}" width="{W/3}" height="{H}" fill="#0057b8"/>'),
 "Hotel": lambda: _svg(f'<rect width="{W/2}" height="{H}" fill="#fff"/><rect x="{W/2}" width="{W/2}" height="{H}" fill="#d00"/>'),
 "Zulu":  lambda: _svg(f'<polygon points="0,0 {W},0 {W/2},{H/2}" fill="#111"/>'
                       f'<polygon points="{W},0 {W},{H} {W/2},{H/2}" fill="#f5c400"/>'
                       f'<polygon points="0,{H} {W},{H} {W/2},{H/2}" fill="#0057b8"/>'
                       f'<polygon points="0,0 0,{H} {W/2},{H/2}" fill="#d00"/>'),
}

KESTREL = ('<svg width="42mm" height="28mm" viewBox="0 0 120 80">'
 '<g fill="#3d2c17">'
 '<path d="M56 36 C40 20 22 12 3 9 C13 27 31 41 54 46 Z"/>'      # left wing
 '<path d="M64 36 C80 20 98 12 117 9 C107 27 89 41 66 46 Z"/>'   # right wing
 '<ellipse cx="60" cy="40" rx="7.5" ry="19"/>'                    # body
 '<circle cx="60" cy="19" r="7.5"/>'                              # head
 '<polygon points="55,57 65,57 62.5,76 57.5,76"/>'                # tail
 '</g></svg>')

# ================================================================ STOP 3
s3_kids = [("Samaria Rose","O R R N"),("Josh","L Q"),("Galileo","W K H"),("Jasmine","U R R W V"),
           ("Arjun","R I"),("Tobi","W K H"),("Liam","E L J J H V W"),("Eliya","W U H H")]
def scrap_size(txt):
    n = len(txt.replace(" ", ""))
    return {2:40, 3:38, 4:34, 5:28, 6:24, 7:21}.get(n, 20)
s3 = "".join(card(w, f'<div class="scrap" style="font-size:{scrap_size(t)}pt">{t}</div>', "aged")
             for w, t in s3_kids)
s3_dads = [
 ("Nathan — THE MANAGER'S KEY", "Every letter has walked forward.<br>Walk it back by <b>the number of floors in the hotel</b>.<br><i>Only the Bell Boys may count.</i>"),
 ("Anand — ROOMS 1 &amp; 8", "The two <b>four-letter</b> scraps take the first and last rooms.<br>The one ending in <b>N</b> goes first."),
 ("Ja — ROOMS 2 &amp; 5", "The two <b>shortest</b> scraps.<br>The smallest guest in the whole hotel takes <b>Room 5</b>."),
 ("John — ROOMS 3 &amp; 6", "Two scraps are <b>identical twins</b>.<br>Twins share rooms <b>3</b> and <b>6</b>."),
 ("Jordan — ROOM 7", "The <b>longest</b> scrap belongs to the <b>oldest</b> guest."),
]
STOP3 = html("Stop 3",
  page("Stop 3 · Esplanade Hotel — guest scraps", "cut on dashed lines · 8 cards",
       f'<div class="grid2">{s3}</div>',
       "Tea-stain and tear the edges if you have five spare minutes. Answer: LOOK IN THE ROOTS OF THE BIGGEST TREE (Caesar shift 3).")
+ page("Stop 3 · Esplanade Hotel — dad room keys", "5 cards",
       "".join(dad(n, b) for n, b in s3_dads),
       "Punch a hole and hang on string if you want them to look like luggage tags. Room 4 is never given — Jasmine deduces it."))

# ================================================================ STOP 4
s4_kids = [("Samaria Rose","Echo"),("Galileo","Lima"),("Josh","India"),("Liam","Alfa"),
           ("Arjun","Bravo"),("Eliya","Echo"),("Jasmine","Tango"),("Tobi","Hotel")]
s4 = "".join(card(w, FLAGS[f]()) for w, f in s4_kids)
s4_dads = [
 ("Nathan — SIGNAL BOOK, page 1", "Blue above, red below &nbsp;=&nbsp; <b>E</b><br>Yellow and black squares &nbsp;=&nbsp; <b>L</b>"),
 ("Anand — SIGNAL BOOK, page 2", "Yellow with a black ball &nbsp;=&nbsp; <b>I</b><br>Four triangles &nbsp;=&nbsp; <b>Z</b>"),
 ("Ja — SIGNAL BOOK, page 3", "White and blue, forked tail &nbsp;=&nbsp; <b>A</b><br>All red, forked tail &nbsp;=&nbsp; <b>B</b>"),
 ("John — SIGNAL BOOK, page 4", "Red, white, blue upright stripes &nbsp;=&nbsp; <b>T</b>"),
 ("Jordan — SIGNAL BOOK, page 5", "White, then red &nbsp;=&nbsp; <b>H</b>"),
]
ORDER = """<div style="border:2px solid #111;padding:9mm;background:#fbf7ec;font-family:Georgia,serif">
<div style="text-align:center;font-size:13pt;letter-spacing:.1em;font-weight:700;margin-bottom:6mm">
HARBOURMASTER'S STANDING ORDER<br><span style="font-size:9pt;letter-spacing:.2em">HOIST AS FOLLOWS</span></div>
<ol style="font-size:14pt;line-height:2.0;margin:0 0 6mm 8mm">
<li>Blue above, red below</li><li>Yellow and black squares</li><li>Yellow, with a black ball</li>
<li style="color:#7a6a4f"><i>[ scorched — four triangles, black, yellow, blue, red ]</i></li>
<li>White and blue, forked tail</li><li>All red, forked tail</li><li>Blue above, red below</li>
<li>Three upright stripes: red, white, blue</li><li>White, then red</li></ol>
<p style="font-size:11.5pt;line-height:1.6;margin:0 0 4mm">The fourth flag is not in any child's hand.
It is folded in this paper, and it takes the place where nobody stands.</p>
<p style="font-size:11.5pt;line-height:1.6;margin:0 0 4mm">Nine flags spell a lady's name. Walk east along
the water until you find her house. She wears her number beside her door.</p>
<p style="font-size:11.5pt;line-height:1.6;margin:0 0 4mm">You will know her: she is American-built,
she has thirty-two rooms, and she has already burned once.</p>
<p style="font-size:11.5pt;line-height:1.6;margin:0">Her sweets are not in her garden. Cross the road to
the sea side, and look UP into the tree that leans out over the water.</p></div>
<div style="margin-top:7mm;text-align:center"><div style="font-size:8pt;letter-spacing:.14em;color:#777;
text-transform:uppercase;margin-bottom:3mm">Cut out and fold inside the order — the ninth flag (Zulu)</div>
""" + FLAGS["Zulu"]() + "</div>"
STOP4 = html("Stop 4",
  page("Stop 4 · Flagstaff — signal flags for the kids", "8 cards · no letters on these",
       f'<div class="grid2">{s4}</div>',
       "Laminate or they will be pulp. Samaria and Eliya deliberately hold the SAME flag (Echo) — that argument is the best moment in the puzzle.")
+ page("Stop 4 · Flagstaff — the hidden paper", "PRINT TWICE — one to plant, one spare in your pocket", ORDER,
       "Scorch the edges over a candle. Clip it to the halyard under the flag so a dad has to lower it.")
+ page("Stop 4 · Flagstaff — dad signal book", "5 cards",
       "".join(dad(n, b) for n, b in s4_dads),
       "Answer: ELIZABETH. Anand holds the Zulu entry, so the paper's mystery flag is useless until someone finds him."))

# ================================================================ STOP 9
s9 = "".join([
 card("Arjun · seat 1", KESTREL + '<div class="mid" style="margin-top:3mm">THE</div>'),
 card("Josh · seat 2", clock(1,0) + '<div class="mid" style="margin-top:2mm">LAST</div>'),
 card("Galileo · seat 1", clock(2,0) + '<div class="mid" style="margin-top:2mm">PRIZE</div>'),
 card("Tobi · seat 2", clock(2,0) + '<div class="mid" style="margin-top:2mm">WAITS</div>'),
 card("Samaria Rose", clock(3,30) + '<div class="mid" style="margin-top:2mm">WHERE</div>'),
 card("Eliya · seat 1", clock(4,15) + '<div class="mid" style="margin-top:2mm">THE</div>'),
 card("Jasmine · seat 2", blank_clock() + '<div class="sub" style="margin:1mm 0 0"><i>Departs 45 minutes<br>after the Condor.</i></div><div class="mid" style="margin-top:1mm">LIGHTS</div>'),
 card("Liam", '<div class="huge">1645</div><div class="sub">ship&rsquo;s time</div><div class="mid" style="margin-top:2mm">BEGAN</div>'),
])
s9_dads = [
 ("Nathan — THE KESTREL", "Departs <b>1 o&rsquo;clock</b>. The <b>FIRST</b> sailing. Carries <b>2</b>."),
 ("Anand — THE PEREGRINE", "Departs <b>2 o&rsquo;clock</b>. The <b>SECOND</b> sailing. Carries <b>2</b>."),
 ("Ja — THE CONDOR", "Departs <b>half past 3</b>. The <b>THIRD</b> sailing. Carries <b>1</b>."),
 ("John — THE ALBATROSS", "Departs <b>quarter past 4</b>. The <b>FOURTH</b> sailing. Carries <b>2</b>."),
 ("Jordan — THE OSPREY", "Departs <b>quarter to 5</b> <i>(ship&rsquo;s time 1645)</i>. The <b>FIFTH</b> sailing. Carries <b>1</b>."),
]
STOP9 = html("Stop 9",
  page("Stop 9 · Yacht Club — ferry tickets", "8 cards · cream card stock if you have it",
       f'<div class="grid2">{s9}</div>',
       "Punch a fake hole in one corner. Answer: THE LAST PRIZE WAITS WHERE THE LIGHTS BEGAN. No stash at this stop.")
+ page("Stop 9 · Yacht Club — dad boat cards", "5 cards",
       "".join(dad(n, b) for n, b in s9_dads),
       "A dad may say 'yes that's my boat' or 'no, try another' — but must NOT give the sailing number until the child has matched the time themselves."))

# ================================================================ STOP 12
s12 = "".join([
 strip("Arjun", '<div class="huge">1880</div>', '<div class="huge">L</div>'),
 strip("Galileo", '<div class="huge">1886</div>', '<div class="huge">A</div>'),
 strip("Tobi", '<div class="huge">1893</div>', '<div class="huge">M</div>'),
 strip("Samaria Rose", '<div class="huge">1901</div>', '<div class="huge">P</div>'),
])
s12b = "".join([
 strip("Eliya", '<div class="huge">1910</div>', '<div class="huge">P</div>'),
 strip("Jasmine", '<div class="mid" style="font-size:17pt;line-height:1.4"><i>The year the<br>Great War ended</i></div>', '<div class="huge">O</div>'),
 strip("Liam", '<div class="mid" style="font-size:17pt;line-height:1.4"><i>Sixty years after<br>the wedding</i></div>', '<div class="huge">S</div>'),
 strip("Josh", '<div class="huge">1970</div>', '<div class="huge">T</div>'),
])
s12_dads = [
 ("Nathan — THE FAMILY RECORD", "<b>1880</b> — A gold ring. Robert marries Polly and they move in.<br><b>1970</b> — The last Duder closes the door. Ninety years."),
 ("Anand — THE FAMILY RECORD", "<b>1886</b> — An apple tree goes in by the fence."),
 ("Ja — THE FAMILY RECORD", "<b>1893</b> — The vote. New Zealand women become the first in the world to vote.<br><b>1901</b> — Electric light reaches the North Shore."),
 ("John — THE FAMILY RECORD", "<b>1910</b> — Paint. The house is done up the year the big boarding house down the road burns."),
 ("Jordan — THE FAMILY RECORD", "<b>1918</b> — Over. The Great War ends.<br><b>1940</b> — Soldiers march past, off to another one."),
]
STOP12 = html("Stop 12",
  page("Stop 12 · Duder&rsquo;s Homestead — year cards 1 of 2", "fold-over · year outside, letter inside",
       s12, "MOUNTAIN-FOLD each strip so the print faces OUT — year on one side, letter on the other. Dab of glue stick inside.")
+ page("Stop 12 · Duder&rsquo;s Homestead — year cards 2 of 2", "fold-over", s12b,
       "Answer: LAMPPOST — useless until they win THEFIRST at stop 15. No stash at this stop.")
+ page("Stop 12 · Duder&rsquo;s Homestead — dad family record", "5 cards",
       "".join(dad(n, b) for n, b in s12_dads),
       "1886, 1901 and 1940 are invented to fit the letters. 1880, 1893, 1918 and the 1910 fire are real."))

# ================================================================ STOP 15
mats = [("Galileo","SILVER","T"),("Josh","COPPER","H"),("Arjun","GOLD","E"),("Samaria Rose","ALUMINIUM","F")]
mats2 = [("Eliya","BRASS","I"),("Tobi","IRON","R"),("Jasmine","STEEL","S"),("Liam","SALT WATER","T")]
def matstrip(w, m, l):
    return strip(w, f'<div class="mid" style="font-size:24pt;letter-spacing:.1em">{m}</div>', f'<div class="huge">{l}</div>')
s15_dads = [
 ("Nathan — THE ENGINEER&rsquo;S TABLE", "<b>SILVER — 1st.</b> The best conductor on earth. Better than copper. Too expensive to make wire from.<br><b>COPPER — 2nd.</b> Which is why every wire in your house is copper."),
 ("Anand — THE ENGINEER&rsquo;S TABLE", "<b>GOLD — 3rd.</b><br><b>ALUMINIUM — 4th.</b> The big cables on pylons are aluminium — lighter than copper."),
 ("Ja — THE ENGINEER&rsquo;S TABLE", "<b>BRASS — 5th.</b>"),
 ("John — THE ENGINEER&rsquo;S TABLE", "<b>IRON — 6th.</b><br><b>STEEL — 7th.</b>"),
 ("Jordan — THE ENGINEER&rsquo;S TABLE", "<b>SALT WATER — 8th.</b> Yes, really. Which is why you get out of the sea in a thunderstorm."),
]
STOP15 = html("Stop 15",
  page("Stop 15 · Power Station — material cards 1 of 2", "fold-over · material outside, letter inside",
       "".join(matstrip(*m) for m in mats),
       "Print SILVER, GOLD and COPPER on metallic paper if you can be bothered — it makes matching instant for the little ones.")
+ page("Stop 15 · Power Station — material cards 2 of 2", "fold-over",
       "".join(matstrip(*m) for m in mats2),
       "Answer: THEFIRST + LAMPPOST (stop 12) = THE FIRST LAMPPOST. Self-check: first and last letters are both T.")
+ page("Stop 15 · Power Station — dad engineer&rsquo;s table", "5 cards · ★ biggest stash of the day",
       "".join(dad(n, b) for n, b in s15_dads),
       "Every page carries a fact worth saying out loud. The facts are the point of this stop."))

# ================================================================ STOP 17
pos = [("1st","F"),("2nd","L"),("3rd","A"),("4th","G")]
pos2 = [("5th","P"),("6th","O"),("7th","L"),("8th","E")]
def posstrip(p, l):
    return strip("FINISHING POSITION", f'<div class="huge">{p}</div>', f'<div class="huge">{l}</div>')
s17_dads = [
 ("Nathan — STEWARD", "Weigh in: <b>Arjun</b> — <b>40 paces</b> head start.<br><i>Nathan runs the whole course beside him.</i>"),
 ("Anand — STEWARD", "Weigh in: <b>Josh</b> and <b>Galileo</b> — <b>28 paces</b> each."),
 ("Ja — STEWARD", "Weigh in: <b>Tobi</b> — <b>25 paces</b>."),
 ("John — STEWARD", "Weigh in: <b>Samaria Rose</b> — <b>22 paces</b>.<br>Weigh in: <b>Eliya</b> — <b>18 paces</b>."),
 ("Jordan — STEWARD", "Weigh in: <b>Jasmine</b> — <b>10 paces</b>.<br>Weigh in: <b>Liam</b> — <b>off SCRATCH</b>, no head start at all."),
]
STOP17 = html("Stop 17",
  page("Stop 17 · Takapuna Handicap — finishing positions 1 of 2", "fold-over · position outside, letter inside",
       "".join(posstrip(*p) for p in pos),
       "These lie FACE DOWN at the finish line. You take the card matching where you finished — the answer is earned, not deduced.")
+ page("Stop 17 · Takapuna Handicap — finishing positions 2 of 2", "fold-over",
       "".join(posstrip(*p) for p in pos2),
       "Answer: FLAGPOLE. Weight them with a stone or they blow away.")
+ page("Stop 17 · Takapuna Handicap — steward weigh-in cards", "5 cards",
       "".join(dad(n, b) for n, b in s17_dads),
       "Stewards pace the handicaps out themselves, loudly, with maximum ceremony. Set the marks so Arjun could genuinely win."))

# ================================================================ STOP 3 DECODER
AZ = [chr(c) for c in range(65, 91)]
SHIFT = 3
def shift_back(ch, n=SHIFT):
    return chr((ord(ch) - 65 - n) % 26 + 65)

def dec_block(letters, cell=13.0, fs=17, fs2=17):
    head = "".join(f'<td class="c">{c}</td>' for c in letters)
    body = "".join(f'<td class="p">{shift_back(c)}</td>' for c in letters)
    return (f'<table class="dec" style="--cell:{cell}mm">'
            f'<tr class="rowlab"><th>THE SCRAP SAYS</th>{head}</tr>'
            f'<tr class="rowlab2"><th>IT REALLY MEANS</th>{body}</tr></table>')

DEC_CSS = """
<style>
table.dec { border-collapse:collapse; margin:0 0 7mm; width:100%; table-layout:fixed; }
table.dec th { width:34mm; font-size:7.5pt; letter-spacing:.1em; color:#666; text-align:right;
  padding-right:3mm; font-weight:600; text-transform:uppercase; }
table.dec td { border:1px solid #bbb; text-align:center; height:var(--cell);
  font-family:Georgia,serif; font-weight:700; }
table.dec td.c { font-size:15pt; background:#fbf7ec; }
table.dec td.p { font-size:15pt; background:#eef4ef; color:#0a5c2e; }
.pocket { border:1.2px dashed #999; border-radius:1.5mm; padding:3.5mm 4mm; margin-bottom:3.5mm; }
.pocket .ph { font-size:8pt; font-weight:700; letter-spacing:.1em; text-transform:uppercase;
  margin-bottom:2mm; color:#111; }
.pocket table.dec { margin:0; }
.pocket table.dec th { width:22mm; font-size:5.5pt; padding-right:1.5mm; }
.pocket table.dec td { font-size:9pt; }
.azstrip { display:grid; grid-template-columns:repeat(13,1fr); gap:1.5mm; margin-bottom:4mm; }
.azstrip div { border:1px solid #bbb; text-align:center; padding:3mm 0; font-family:Georgia,serif;
  font-size:18pt; font-weight:700; background:#fff; }
.warn { border:2px solid #c00; background:#fff5f5; padding:4mm 5mm; margin:0 0 6mm;
  font-size:10pt; line-height:1.5; color:#111; }
.warn b { color:#c00; }
.worked { font-family:Georgia,serif; font-size:15pt; letter-spacing:.06em; line-height:2.1; }
.worked span { color:#0a5c2e; font-weight:700; }
</style>"""

BIG_DEC = (dec_block(AZ[:13]) + dec_block(AZ[13:]))
POCKET = "".join(
    f'<div class="pocket"><div class="ph">WALK EVERY LETTER BACK THREE &nbsp;·&nbsp; '
    f'ESPLANADE HOTEL, ROOM 8</div>{dec_block(AZ[:13], 6.5)}{dec_block(AZ[13:], 6.5)}</div>'
    for _ in range(4))
AZONLY = ('<div class="azstrip">' + "".join(f"<div>{c}</div>" for c in AZ[:13]) + '</div>'
          '<div class="azstrip">' + "".join(f"<div>{c}</div>" for c in AZ[13:]) + '</div>')
WORKED = """<div class="worked">
Samaria&rsquo;s scrap says &nbsp;<b>O R R N</b><br>
O back three &rarr; N &rarr; M &rarr; <span>L</span> &nbsp;&nbsp;
R back three &rarr; Q &rarr; P &rarr; <span>O</span><br>
R back three &rarr; Q &rarr; P &rarr; <span>O</span> &nbsp;&nbsp;
N back three &rarr; M &rarr; L &rarr; <span>K</span><br>
&rarr; &nbsp;<span style="font-size:22pt">L O O K</span>
</div>"""

STOP3D = html("Stop 3 decoder", DEC_CSS
+ page("Stop 3 · Esplanade Hotel — the decoder", "shift back 3 · hand out AFTER the count",
       '<div class="warn"><b>DO NOT HAND THIS OUT AT THE START.</b> The whole first move of the '
       'puzzle is the Bell Boys — Josh and Galileo — counting the hotel&rsquo;s floors to discover '
       'the number is <b>3</b>. Give them this sheet the moment they call it out. It should feel '
       'like the reward for getting the number, not a shortcut past it.</div>' + BIG_DEC + WORKED,
       "Top row: what is printed on the scrap. Bottom row: what it really says. Note the wrap-around — A becomes X, B becomes Y, C becomes Z.")
+ page("Stop 3 · Esplanade Hotel — pocket decoders", "cut out · 4 copies",
       POCKET,
       "Eight kids cannot share one sheet on a windy waterfront. Cut these up so three or four can work at once.")
+ page("Stop 3 · Esplanade Hotel — plain alphabet", "for counting back by hand",
       AZONLY +
       '<p class="note" style="font-size:10pt;margin-top:5mm">For anyone who&rsquo;d rather count it '
       'out themselves than look it up — find your letter, then hop <b>three to the left</b>. '
       'If you fall off the front, carry on from Z.</p>' + WORKED,
       "Josh, Galileo and Tobi will find hopping backwards along this easier than reading a two-row table."))

DOCS = {"stop-03-esplanade": STOP3, "stop-03-decoder": STOP3D,
        "stop-04-flagstaff": STOP4, "stop-09-yacht-club": STOP9,
        "stop-12-duders": STOP12, "stop-15-power-station": STOP15, "stop-17-handicap": STOP17}

for name, doc in DOCS.items():
    h = OUT / f"{name}.html"
    h.write_text(doc)
    pdf = OUT / f"{name}.pdf"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "--virtual-time-budget=4000", h.as_uri()],
                   check=True, capture_output=True)
    print(f"  {pdf.name}  ({pdf.stat().st_size//1024} KB)")
print("done →", OUT)
