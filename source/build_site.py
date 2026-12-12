"""Build the hosted/installable MAniMali (repo root) from the single-file game source/index.html.
Usage: python3 source/build_site.py [version-tag]   e.g. python3 source/build_site.py v2
Run from the repo root, then commit and push. GitHub Pages serves the repo root."""
import sys, re, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
src = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
head = '''<meta name="theme-color" content="#39b4f2">
<meta name="description" content="MAniMali: arkadna obrazovna igra za 3. razred, Priroda i društvo. Croatian, Italian, English, German, French.">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="MAniMali">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="icon-180.png">
'''
src = re.sub(r'<meta name="viewport"[^>]*>', '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">', src, count=1)
src = src.replace('<title>', head + '<title>', 1)
sw = """<script>if('serviceWorker' in navigator && location.protocol==='https:') addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>
</body>"""
if src.count('</body>') != 1: raise SystemExit('build_site: expected one </body>')
src = src.replace('</body>', sw)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(src)
if len(sys.argv) > 1:
    p = os.path.join(root, 'sw.js'); s = open(p).read()
    s = re.sub(r"const VERSION = '[^']*';", f"const VERSION = 'manimali-{sys.argv[1]}';", s)
    open(p, 'w').write(s)
print('built', os.path.join(root, 'index.html'))
