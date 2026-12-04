#!/usr/bin/env python3
"""Three plain-language slides as one self-contained HTML page: input, output, workflow + highlight.
Real text and CSS (not a drawing), so fonts, colours and wording can be changed by editing this page:
all colours and sizes are the variables at the top of the <style> block.
    python3 docs/build_three_slides.py   -> docs/circuit-bank-3-slides.html
"""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANK = HERE.parent / "PHY II Electricity and Magnetism" / "1_DC Circuits" / "PHY2-DC-SPRTC3-10292026"
b64 = lambda p: base64.b64encode(p.read_bytes()).decode("ascii")
PHOTO, FIG = b64(HERE / "myrla-phillippe.jpg"), b64(BANK / "figures" / "q1.png")

HEAD = """<div class="who"><div><div class="name">Myrla Phillippe</div><div class="role">Physics Graduate Student</div></div>
<img src="data:image/jpeg;base64,%s" alt="Myrla Phillippe"></div>""" % PHOTO

HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Circuit problem bank — 3 slides</title>
<style>
  /* ---- change the look here ---- */
  :root {
    --bg:#0F141B; --text:#FFFFFF; --soft:#C9D2DE; --accent:#FFD166;
    --card:#1C2532; --line:rgba(255,255,255,.22);
    --code:#2B4C7E; --ai:#8C3550; --out:#2F6B4F;
    --font:Helvetica, Arial, sans-serif; --mono:Menlo, Consolas, monospace;
    --base:clamp(15px, 1.55vw, 30px);          /* every size below scales from this */
  }
  html[data-theme="light"] {
    --bg:#FFFFFF; --text:#1E1E1E; --soft:#555555; --accent:#8A2A1B;
    --card:#F3EFEA; --line:#D8D2CA; --code:#DCE6EE; --ai:#F3D9D3; --out:#E2EEDC;
  }
  /* ---- layout ---- */
  * { box-sizing:border-box; }
  html { scroll-snap-type:y mandatory; overflow-y:scroll; }
  body { margin:0; background:var(--bg); color:var(--text); font-family:var(--font); font-size:var(--base); line-height:1.4; }
  .slide { height:100vh; scroll-snap-align:start; padding:3.2vh 3.2vw; display:flex; flex-direction:column; gap:2.4vh; }
  header { display:flex; justify-content:space-between; align-items:center; gap:1em; }
  .kicker { color:var(--accent); font-weight:bold; font-size:.8em; letter-spacing:.08em; text-transform:uppercase; }
  h1 { margin:.1em 0 0; font-size:1.9em; line-height:1.15; }
  .who { display:flex; align-items:center; gap:.7em; text-align:right; flex:none; }
  .who img { width:3.4em; height:3.4em; border-radius:50%%; object-fit:cover; object-position:top; border:2px solid var(--line); }
  .name { font-weight:bold; } .role { color:var(--soft); font-size:.8em; }
  .body { flex:1; min-height:0; display:grid; gap:2.4vw; align-items:stretch; }
  .two { grid-template-columns:1fr 1fr; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:.7em; padding:1.1em 1.3em; min-height:0; }
  .card h2 { margin:0 0 .5em; font-size:1.05em; color:var(--accent); }
  .lead { font-size:1.15em; }
  table { border-collapse:collapse; width:100%%; }
  td { padding:.42em 0; border-bottom:1px solid var(--line); vertical-align:top; }
  td:first-child { color:var(--soft); width:34%%; padding-right:1em; }
  td:last-child { font-weight:bold; }
  tr:last-child td { border-bottom:none; }
  .note { color:var(--soft); font-size:.82em; margin:.8em 0 0; }
  mark { background:none; color:var(--accent); font-weight:bold; }
  code { font-family:var(--mono); font-size:.88em; }
  .fig { background:#FFFFFF; border-radius:.5em; display:flex; align-items:center; justify-content:center; padding:.4em; min-height:0; }
  .fig img { max-width:100%%; max-height:100%%; object-fit:contain; }
  .outcard { display:grid; grid-template-rows:auto 1fr; gap:.6em; }
  ul.opts { list-style:none; margin:.4em 0 0; padding:0; columns:2; }
  ul.opts li { padding:.15em 0; } ul.opts li.ok { color:var(--accent); font-weight:bold; }
  ul.plain { margin:.2em 0 0; padding-left:1.1em; } ul.plain li { margin:.35em 0; }
  .steps { display:grid; grid-template-columns:repeat(5, 1fr); gap:.6vw; align-items:stretch; }
  .step { border-radius:.7em; padding:.9em .9em 1em; border:1px solid var(--line); position:relative; }
  .step { display:flex; flex-direction:column; justify-content:center; }
  .step b { display:block; font-size:1.3em; margin-bottom:.5em; }
  .step span { font-size:1.05em; }
  .step .tag { display:block; margin-top:1em; font-size:.75em; font-weight:bold; letter-spacing:.06em; text-transform:uppercase; color:var(--accent); }
  .step:not(:last-child)::after { content:"\\2192"; position:absolute; right:-.62vw; top:50%%; transform:translate(50%%,-50%%); font-size:1.5em; font-weight:bold; z-index:1; }
  .s-ai { background:var(--ai); } .s-code { background:var(--code); } .s-out { background:var(--out); }
  .highlight { border-left:.3em solid var(--accent); padding:.7em 1.1em; font-size:1.18em; background:var(--card); border-radius:0 .7em .7em 0; }
  .three { grid-template-rows:auto 1fr auto; grid-template-columns:1fr; gap:2.2vh; }
  .big { font-size:1.2em; display:flex; flex-direction:column; justify-content:center; }
  .legend { display:flex; gap:1.6em; font-size:.78em; color:var(--soft); }
  .legend i { display:inline-block; width:1em; height:1em; border-radius:.2em; margin-right:.4em; vertical-align:-.12em; border:1px solid var(--line); }
  .bar { position:fixed; right:12px; bottom:10px; display:flex; gap:8px; opacity:.3; font-size:13px; }
  .bar:hover { opacity:1; }
  .bar button { background:var(--card); color:var(--text); border:1px solid var(--line); border-radius:8px; padding:5px 10px; cursor:pointer; font-size:13px; }
  @media print { .bar { display:none; } .slide { page-break-after:always; } }
</style></head>
<body>

<!-- ============ SLIDE 1: INPUT ============ -->
<section class="slide">
  <header><div><div class="kicker">1 · What goes in</div><h1>A short request from the teacher</h1></div>__WHO__</header>
  <div class="body two">
    <div class="card big">
      <p class="lead" style="margin-top:0">The teacher says <mark>what kind of problems</mark> they want. They do not write any problems or draw any circuits.</p>
      <ul class="plain">
        <li>It is one short text file.</li>
        <li>It takes a few minutes to fill in.</li>
        <li>The same request always gives the same set of problems.</li>
      </ul>
    </div>
    <div class="card big" style="font-size:1.02em">
      <h2>The request for this set</h2>
      <table>
        <tr><td>How many</td><td>30</td></tr>
        <tr><td>What to ask</td><td>Find the total current from the battery</td></tr>
        <tr><td>In each circuit</td><td>One battery and 5 or 6 resistors</td></tr>
        <tr><td>How hard</td><td>Every circuit takes exactly 3 steps to simplify</td></tr>
        <tr><td>Allowed numbers</td><td>Resistors 1–24 Ω, battery <span style="white-space:nowrap">6–36 V</span></td></tr>
        <tr><td>Question style</td><td>Multiple choice</td></tr>
      </table>
      <p class="note">Shown here in plain words. The real file lists the same things as settings.</p>
    </div>
  </div>
</section>

<!-- ============ SLIDE 2: OUTPUT ============ -->
<section class="slide">
  <header><div><div class="kicker">2 · What comes out</div><h1>30 ready-to-use exam problems</h1></div>__WHO__</header>
  <div class="body two">
    <div class="card outcard">
      <div><h2>Problem 1 of 30</h2>The circuit shown is powered by a 20 V battery. Find the total current supplied by the battery.
        <ul class="opts"><li>(A) 0.54 A</li><li>(B) 17.14 A</li><li>(C) 5.00 A</li><li>(D) 15.43 A</li><li class="ok">(E) 10.00 A ✓</li></ul></div>
      <div class="fig"><img src="data:image/png;base64,__FIG__" alt="circuit for problem 1"></div>
    </div>
    <div class="card big" style="font-size:1.08em">
      <h2>Every problem comes with</h2>
      <ul class="plain">
        <li>A <mark>circuit drawing</mark>.</li>
        <li>The <mark>correct answer</mark>, worked out step by step.</li>
        <li><mark>Wrong answers that come from real student mistakes</mark>, such as adding every resistor together.</li>
      </ul>
      <h2 style="margin-top:1em">The whole set</h2>
      <ul class="plain">
        <li>30 problems, each with a <mark>different circuit</mark>, all <mark>equally hard</mark>.</li>
        <li>One file for the exam builder, plus a printable worksheet with an answer key.</li>
        <li>Each student can get a different problem on the same exam.</li>
      </ul>
    </div>
  </div>
</section>

<!-- ============ SLIDE 3: WORKFLOW + HIGHLIGHT ============ -->
<section class="slide">
  <header><div><div class="kicker">3 · How it works</div><h1>From the request to the problem set</h1></div>__WHO__</header>
  <div class="body three">
    <div class="legend"><span><i style="background:var(--ai)"></i>AI</span><span><i style="background:var(--code)"></i>Fixed rules written as code (no AI)</span><span><i style="background:var(--out)"></i>Result</span></div>
    <div class="steps">
      <div class="step s-ai"><b>1. Read the request</b><span>AI reads the teacher's request and fixes typos. That is all it does.</span><span class="tag">AI</span></div>
      <div class="step s-code"><b>2. List the circuits</b><span>Code lists every possible circuit that fits. There are exactly 30.</span><span class="tag">Rules</span></div>
      <div class="step s-code"><b>3. Check each one</b><span>Code solves each circuit and throws out any that is too easy, too hard, or a repeat.</span><span class="tag">Rules</span></div>
      <div class="step s-code"><b>4. Build the problem</b><span>Code draws the circuit, writes the solution, and works out the wrong answers.</span><span class="tag">Rules</span></div>
      <div class="step s-out"><b>5. Save the set</b><span>30 problems, ready for the exam builder and for printing.</span><span class="tag">Result</span></div>
    </div>
    <div class="highlight"><b>Highlight.</b> Every circuit, answer and drawing is made by fixed rules, not by AI, so the problems are always correct and the same request always gives the same set. All 30 problems use different circuits but take the same number of steps, so every student gets an equally hard exam.</div>
  </div>
</section>

<div class="bar"><button onclick="go(-1)">◀</button><button onclick="go(1)">▶</button><button onclick="t()">Light / dark</button><button onclick="document.documentElement.requestFullscreen()">Full screen</button></div>
<script>
const s=[...document.querySelectorAll('.slide')];
function cur(){return Math.round(window.scrollY/window.innerHeight);}
function go(d){s[Math.max(0,Math.min(s.length-1,cur()+d))].scrollIntoView({behavior:'smooth'});}
function t(){const h=document.documentElement;h.dataset.theme=h.dataset.theme==='light'?'':'light';}
document.addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){e.preventDefault();go(1);}
 if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();go(-1);}});
</script>
</body></html>
"""

out = HERE / "circuit-bank-3-slides.html"
out.write_text((HTML % ()).replace("__WHO__", HEAD).replace("__FIG__", FIG), encoding="utf-8")
print(out, f"{out.stat().st_size // 1024} KB")
