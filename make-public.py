import sys
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
hdr = """<script>
// PUBLIC BUILD: no sign-in. Counts visits and button clicks as anonymous totals with GoatCounter (no cookies, no personal data).
window.SD_PUBLIC = true;
// 1) Create a free site at https://www.goatcounter.com. 2) Put its code here (the part before .goatcounter.com).
window.SD_GC_CODE = 'stampede-dash';
if (window.SD_GC_CODE) { const g = document.createElement('script'); g.async = true; g.src = 'https://gc.zgo.at/count.js'; g.dataset.goatcounter = 'https://' + window.SD_GC_CODE + '.goatcounter.com/count'; document.head.appendChild(g); }
</script>
"""
marker = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>'
assert s.count(marker) == 1
s = s.replace(marker, hdr + marker)
open(out, 'w').write(s)
