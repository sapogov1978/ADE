"""Стили для экранного просмотра и печати автономных документов."""

COMMON = """
* { box-sizing:border-box; print-color-adjust:exact }
body { --ink:#102c37; --muted:#395765; --pale:#edf4f4; --rule:#c9dadb; margin:0 auto;
       background:#fff; color:var(--ink); font:12pt/1.45 Arial,sans-serif; overflow-wrap:anywhere }
section { break-before:page }
section:first-child { break-before:auto }
header { display:flex; justify-content:space-between; align-items:center; gap:1em;
         font:bold 10pt/1.2 Arial,sans-serif; color:var(--muted); letter-spacing:.09em;
         border-bottom:1px solid var(--rule); padding-bottom:4mm; margin-bottom:11mm; break-after:avoid }
header span:first-child:before { content:""; display:inline-block; width:5mm; height:3mm;
                                background:var(--accent); margin-right:3mm; transform:skew(-25deg) }
h1,h2,h3 { line-height:1.1; break-after:avoid; text-wrap:balance }
h1,h2 { letter-spacing:-.035em }
h1 { font-size:30pt; margin:6mm 0; max-width:72% }
h2 { font-size:26pt; margin:0 0 5mm }
h3 { font-size:14pt; margin:6mm 0 2mm }
p { margin:3mm 0; white-space:pre-wrap; orphans:2; widows:2 }
small,a { color:var(--muted) }
.cover { position:relative; isolation:isolate; background:var(--ink); color:white; padding:12mm }
.cover p { font-size:11pt; margin:0; color:#cff4eb }
.cover p:first-of-type { font-weight:bold; letter-spacing:.08em; text-transform:uppercase }
.art { position:absolute; z-index:-1; inset:0; overflow:hidden; pointer-events:none }
.art svg { position:absolute; overflow:visible; right:-21%; bottom:0; width:50%; transform:translateY(43%) }
nav { margin:7mm 0 }
nav a { display:flex; gap:6mm; font-size:12pt; padding:3mm 0; border-bottom:1px solid var(--rule);
        break-inside:avoid; text-decoration:none; color:var(--ink) }
nav b { color:var(--muted); font-variant-numeric:tabular-nums }
.flow { list-style:none; display:flex; flex-wrap:wrap; padding:0; margin:8mm 0; gap:3mm; counter-reset:step }
.flow li { flex:1 1 33mm; min-width:0; background:var(--pale); border-top:1mm solid var(--accent);
           padding:4mm; font-weight:bold; counter-increment:step; break-inside:avoid }
.flow li:before { content:counter(step,decimal-leading-zero); display:block; color:var(--muted);
                  font-size:.8em; margin-bottom:5mm; letter-spacing:.08em }
.flow li:last-child { background:var(--ink); color:white }
.flow li:last-child:before { color:#89edda }
figure,article,.period,.cards,.cash,.flow,nav a { break-inside:avoid }
figure { padding:6mm; margin:5mm 0; background:var(--pale) }
.measure { display:flex; justify-content:space-between; gap:3mm; align-items:baseline }
.measure strong,.cash strong,.pair strong { text-align:right; font-variant-numeric:tabular-nums }
.measure strong { font-size:1.25em; line-height:1.1 }
.bar { height:5mm; background:#d6e4e6; margin:1.5mm 0 4mm }
.bar b { display:block; background:var(--accent); height:100% }
figure .bar:last-child { margin-bottom:0 }
.cards { display:flex; gap:2mm; margin:5mm 0 }
.cards div { flex:1; min-width:0; padding:4mm; background:var(--pale); font-size:11pt }
.cards strong { display:block; font-size:18pt; line-height:1.1; margin-top:2mm }
.cards div:first-child { background:var(--ink); color:white }
.cash,.pair { display:grid; grid-template-columns:28% 1fr 21%; align-items:center; gap:3mm; padding:1.5mm 0 }
.axis { position:relative; height:5mm; background:#d6e4e6 }
.axis:before { content:""; position:absolute; left:50%; top:-1mm; height:7mm; border-left:1px solid var(--muted) }
.axis b { position:absolute; background:var(--accent); height:100% }
.axis b.negative,.bar b.expense { background:#b54723 }
.pair { font-size:11pt; padding:0 }
.pair .bar { height:3mm; margin:1mm 0 }
.period { margin:4mm 0 }
article { border-left:1mm solid var(--accent); padding-left:5mm; margin:7mm 0 }
article p { margin:2mm 0 }
.sources { margin-top:7mm; border-top:1px solid var(--rule); padding-top:2mm }
.sources p { margin:1mm 0 }
@media screen {
  body { max-width:970px; background:#edf2f3 }
  section { margin:18px auto; padding:5%; background:white; box-shadow:0 3px 15px #1730420d }
  nav a:hover { background:var(--pale) }
}
"""

REPORT = """
@page { size:A4 portrait; margin:15mm 16mm }
section:not(:first-child) > p:first-of-type { font-size:14pt }
section > h2 + small { display:block; margin-bottom:6mm }
"""

SLIDES = """
@page { size:320mm 180mm; margin:0 }
body { max-width:1220px; font-size:20pt; line-height:1.36 }
section { padding:10mm 16mm; min-height:180mm; border-left:4mm solid var(--accent) }
section:first-child { position:relative; background:var(--ink); color:white; border:none; padding:15mm 17mm }
header { font-size:12pt; margin-bottom:9mm }
section:first-child header { color:#cff4eb; border-color:#4d6971 }
section:first-child header span:first-child:before { background:#89edda }
.cover { position:static; padding:14mm 0 0; background:none; isolation:auto }
.art { z-index:0 }
.art svg { right:-20%; width:54%; transform:translateY(7%) }
.cover h1,.cover p,header { position:relative; z-index:1 }
.cover p { font-size:14pt }
h1 { font-size:48pt; margin:10mm 0; max-width:64% }
h2 { font-size:31pt; margin:0 0 7mm }
.flow { gap:4mm; margin:13mm 0 0 }
.flow li { flex-basis:50mm; font-size:18pt; padding:6mm 5mm }
.flow li:before { margin-bottom:10mm }
figure { margin:9mm 0 0; padding:7mm 9mm; font-size:18pt }
.bar { height:6mm }
@media print {
  section { -webkit-box-decoration-break:clone; box-decoration-break:clone }
}
"""

NARROW = """
@media screen and (max-width:860px) {
  body { font-size:12pt }
  section,section:first-child { padding:6%; min-height:0; margin:10px auto }
  h1,.cover h1 { font-size:clamp(19pt,6vw,29pt); max-width:94% }
  h2 { font-size:20pt }
  header { font-size:9pt; margin-bottom:6mm }
  .cover { padding:7mm }
  .art { opacity:.3 }
  .art svg { transform:translateY(24%) }
  figure,.flow li { padding:4mm; font-size:12pt }
  .cards { flex-wrap:wrap }
  .cards div { flex-basis:40mm }
  .cash,.pair { grid-template-columns:1fr 1fr; gap:1mm; margin-bottom:2mm }
  .cash .axis,.pair .bar { grid-column:1/-1; grid-row:2 }
  .flow li { flex-basis:40% }
  .flow li:before { margin-bottom:2mm }
}
"""
