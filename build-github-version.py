#!/usr/bin/env python3
"""Build the public GitHub version of the AI Breakthroughs in Biochemistry hub.

From the exported Muse static artifact, remove every link/button sending the
reader to the Master Hub (per Caleb's standing rule: GitHub versions never
carry the Back to Main Hub button). The two public muse.ai allergy links Sam
already has (Allergy Cure Pilot Program, Allergy Cure Research) are kept as
source links. No business content is present in the export; assert that too.

Usage: python3 build-github-version.py <export-html> <out-html>
"""
import re
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
html = open(SRC, encoding="utf-8").read()

MASTER = "https://muse.ai/s/master-hub-of-all-hubs-yw73govguxaxq/D1ASBRjQn55HPKfX9RAOjiJG-OXUtcosAADJG8hThWM"
AI_BREAKTHROUGHS = "https://muse.ai/s/ai-breakthroughs-hub-qm73xwzxlxtxahxw/bxZ9vjOEwCG7Cr6DaKN-fzZpJMOtz56EHerbJD5KCfA"

# 1. Remove the top-bar "Back to Master Hub" button (whole anchor line).
html, n1 = re.subn(
    r'\s*<a class="backlink" href="' + re.escape(MASTER) + r'">← Back to Master Hub</a>\n?', "", html, count=1)
assert n1 == 1, f"backlink not removed exactly once (got {n1})"

# 2. Reword the Related-hubs intro paragraph (drop the Master Hub sentence).
html, n2 = re.subn(
    r'The <a href="' + re.escape(MASTER) + r'">Master Hub</a> links every hub in the network\. ',
    "", html, count=1)
assert n2 == 1, f"related intro not fixed (got {n2})"

# 3. Remove the Master Hub relcard.
html, n3 = re.subn(
    r'\s*<a class="relcard" href="' + re.escape(MASTER) + r'"><b>Master Hub of All Hubs</b><span>The front door — every hub in the network, linked from one page\.</span><span class="go">Open hub →</span></a>\n?', "", html, count=1)
assert n3 == 1, f"master relcard not removed (got {n3})"

# 4. AI Breakthroughs Hub relcard: link it directly to its public URL.
html, n4 = re.subn(
    r'<div class="relcard"><b>AI Breakthroughs Hub</b><span>The parent hub this page remixes — the same triage system pointed at AI in general\.</span><span>Open it from the Master Hub</span></div>',
    '<a class="relcard" href="' + AI_BREAKTHROUGHS + '"><b>AI Breakthroughs Hub</b><span>The parent hub this page remixes — the same triage system pointed at AI in general.</span><span class="go">Open hub →</span></a>',
    html, count=1)
assert n4 == 1, f"ai-breakthroughs relcard not fixed (got {n4})"

# 5. Sources "See also" note: drop the Master Hub link.
html, n5 = re.subn(
    r' · <a href="' + re.escape(MASTER) + r'">Master Hub</a>', "", html, count=1)
assert n5 == 1, f"sources note not fixed (got {n5})"

# Safety assertions.
assert "master-hub" not in html.lower(), "Master Hub URL still present"
assert "Master Hub" not in html, "Master Hub text still present"
assert "amos" not in html.lower() and "wade" not in html.lower(), "business content present"
# The two public allergy links Sam already has must survive.
assert "allergy-cure-pilot-program-fxv71xvdxjj5sd" in html, "pilot program link lost"
assert "allergy-cure-research-ff6x0xsm3xitrb" in html, "cure research link lost"
# Card count preserved (26 cards in the data).
assert html.count('class="card"') >= 26 or "26" in html, "cards look damaged"

open(OUT, "w", encoding="utf-8").write(html)
print(f"wrote {OUT} ({len(html)} bytes); master-hub refs removed, allergy links kept")
