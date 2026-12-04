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
  .io { font-weight:900; text-decoration:underline; text-decoration-thickness:.09em; text-underline-offset:.14em; color:var(--accent); }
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
  .flow { grid-template-columns:2fr 1fr; }
  .steps { display:grid; grid-template-rows:repeat(5, 1fr); gap:3.4vh; min-height:0; }
  .step { border-radius:.7em; padding:.5em 1.1em; border:1px solid var(--line); position:relative;
          display:grid; grid-template-columns:10em 1fr; align-items:center; gap:.9em; min-height:0; }
  .step b { font-size:1.12em; }
  .step span { font-size:.86em; line-height:1.3; }
  .step:not(:last-child)::after { content:"\\2193"; position:absolute; left:50%%; bottom:-3.4vh; transform:translateX(-50%%);
          font-size:1.7em; font-weight:bold; height:3.4vh; line-height:3.4vh; z-index:1; }
  .s-ai { background:var(--ai); } .s-code { background:var(--code); } .s-out { background:var(--out); }
  .side { display:flex; flex-direction:column; gap:2.4vh; min-height:0; }
  .highlight { flex:1; border-left:.3em solid var(--accent); padding:1em 1.3em; font-size:1.02em; background:var(--card);
          border-radius:0 .7em .7em 0; display:flex; flex-direction:column; justify-content:center; }
  .highlight b { color:var(--accent); font-size:.8em; letter-spacing:.08em; text-transform:uppercase; }
  .highlight p { margin:.6em 0 0; }
  .legend { flex-direction:column; gap:.5em !important; }
  .filecard { display:flex; flex-direction:column; justify-content:center; }
  pre { font-family:var(--mono); font-size:.8em; line-height:1.38; margin:0; padding:.9em 1.1em; background:rgba(0,0,0,.28);
        border:1px solid var(--line); border-radius:.5em; overflow:hidden; }
  html[data-theme="light"] pre { background:#FFFFFF; }
  pre b { color:var(--accent); } pre .c { color:var(--soft); }
  .map td:first-child { width:56%%; } .map code { color:var(--accent); font-size:.8em; white-space:nowrap; }
  .map td { padding:.36em 0; }
  ul.sub { margin:.25em 0 0; padding-left:1.1em; font-size:.9em; } ul.sub li { margin:.18em 0; }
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
  <header><div><div class="kicker">1 · What goes in</div><h1><u class="io">Input</u>: a short settings file from the instructor</h1></div>__WHO__</header>
  <div class="body two">
    <div class="card filecard">
      <h2>The input: one YAML text file <code>circuit-input.yaml</code></h2>
      <pre><span class="c"># the ONLY lines the instructor changes</span>
context:
  scenario_specifications:
    - Ask for the total current from the battery.
  n_scenarios: <b>30</b>

bank:
  bank_id: <b>PHY2-DC-SPRTC3-10292026</b>   <span class="c"># name of this set</span>
  question_type: <b>multiple_choice</b>

other (optional):
  resistor_range: <b>[1, 24]</b>    <span class="c"># ohms</span>
  voltage_range:  <b>[6, 36]</b>    <span class="c"># volts</span>
  min_resistors:  <b>5</b>
  max_resistors:  <b>6</b>
  reduction_steps: <b>3</b>         <span class="c"># difficulty</span>
  seed: <b>0</b></pre>
      <p class="note"><mark>Nothing else needs to change.</mark> The rest of the file (topic description, formulas, author) is a fixed template for this kind of circuit problem and stays exactly as it is.</p>
    </div>
    <div class="card big" style="font-size:.92em">
      <h2>What each line means</h2>
      <table class="map">
        <tr><td>How many <code>(n_scenarios)</code></td><td>30 problems</td></tr>
        <tr><td>What to ask <code>(scenario_specifications)</code></td><td>The total current from the battery</td></tr>
        <tr><td>Name of the set <code>(bank_id)</code></td><td>A label for this set of problems</td></tr>
        <tr><td>Question style <code>(question_type)</code></td><td>Multiple choice</td></tr>
        <tr><td>Allowed values <code>(resistor_range, voltage_range)</code></td><td>Resistors 1–24 Ω, battery <span style="white-space:nowrap">6–36 V</span></td></tr>
        <tr><td>In each circuit <code>(min_resistors, max_resistors)</code></td><td>One battery and 5 or 6 resistors</td></tr>
        <tr><td>How hard <code>(reduction_steps)</code></td><td>Every circuit takes exactly 3 steps to simplify</td></tr>
        <tr><td>Repeatable <code>(seed)</code></td><td>Same file and seed always give the same set</td></tr>
      </table>
      <p class="note">These settings are all the input there is. The instructor writes no problems and draws no circuits.</p>
    </div>
  </div>
</section>

<!-- ============ SLIDE 2: OUTPUT ============ -->
<section class="slide">
  <header><div><div class="kicker">2 · What comes out</div><h1><u class="io">Output</u>: 30 ready-to-use exam problems</h1></div>__WHO__</header>
  <div class="body two">
    <div class="card outcard">
      <div><h2>What a student sees (problem 1 of 30)</h2>The circuit shown is powered by a 20 V battery. Find the total current supplied by the battery.
        <ul class="opts"><li>(A) 0.54 A</li><li>(B) 17.14 A</li><li>(C) 5.00 A</li><li>(D) 15.43 A</li><li>(E) 10.00 A</li></ul></div>
      <div class="fig"><img src="data:image/png;base64,__FIG__" alt="circuit for problem 1"></div>
    </div>
    <div class="card big" style="font-size:.98em">
      <h2>Each student gets</h2>
      <ul class="plain">
        <li><mark>One of the 30 problems</mark>: a circuit drawing, the question and five choices.</li>
        <li>A <mark>different circuit</mark> from their neighbour, but an <mark>equally hard</mark> one.</li>
        <li>No answers and no solution.</li>
      </ul>
      <h2 style="margin-top:.9em">Only the instructor gets</h2>
      <ul class="plain">
        <li><mark>All 30 problems</mark> in one file for the exam builder, plus a printable worksheet.</li>
        <li>The <mark>answer key</mark> with a step-by-step solution for every problem. Here: (E) 10.00 A.</li>
        <li>The <mark>student mistake behind each wrong choice</mark>:
          <ul class="sub">
            <li>adding all resistors as if they were in a single line</li>
            <li>forgetting to flip the fraction for parallel resistors</li>
            <li>giving the current in one branch, not the total</li>
          </ul></li>
      </ul>
    </div>
  </div>
</section>

<!-- ============ SLIDE 3: WORKFLOW + HIGHLIGHT ============ -->
<section class="slide">
  <header><div><div class="kicker">3 · How it works</div><h1>From the settings file to the problem set</h1></div>__WHO__</header>
  <div class="body flow">
    <div class="steps">
      <div class="step s-ai"><b>1. Read the request</b><span>AI reads the instructor's file and fixes typos or unclear wording. It never creates circuits, numbers or answers.</span></div>
      <div class="step s-code"><b>2. List the circuits</b><span>Code lists every circuit layout with 5 or 6 resistors that takes exactly 3 steps to simplify. There are exactly 30. Each gets values from the allowed ranges.</span></div>
      <div class="step s-code"><b>3. Check each one</b><span>Code solves every circuit and rejects any with values out of range, the wrong number of steps, or the same layout as one already kept.</span></div>
      <div class="step s-code"><b>4. Build the problem</b><span>Code draws the circuit, writes the step-by-step solution, and works out the wrong answers from common student mistakes.</span></div>
      <div class="step s-out"><b>5. Save the set</b><span>One file for the exam builder, plus a printable worksheet and a web page, each with an answer key.</span></div>
    </div>
    <div class="side">
      <div class="legend"><span><i style="background:var(--ai)"></i>AI</span><span><i style="background:var(--code)"></i>Fixed rules written as code (no AI)</span><span><i style="background:var(--out)"></i>Result</span></div>
      <div class="highlight"><b>Highlight</b><p>Every circuit, answer and drawing is made by fixed rules, not by AI, so the problems are always correct and the same request always gives the same set.</p><p>All 30 problems use different circuits but take the same number of steps, so every student gets an equally hard exam.</p></div>
    </div>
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
