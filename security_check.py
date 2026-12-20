"""Maintain the static game's browser policy. Verify by default. Only refresh reviewed changes."""
import argparse
import base64
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ('index.html', 'city.html', 'astra-edition.html', 'gallery.html')
MARKER = '<meta charset="utf-8">'
CSP = '<meta http-equiv="Content-Security-Policy" content="'
END = '<meta name="referrer" content="no-referrer">'

def policy(html, page):
    scripts = re.findall(r'<script>(.*?)</script>', html, re.S)
    if not scripts or len(scripts) != len(re.findall(r'<script\b', html, re.I)):
        raise ValueError(f'{page}: review script tags before updating policy')
    hashes = []
    for body in scripts:
        digest = hashlib.sha256(body.encode('utf-8')).digest()
        hashes.append("'sha256-" + base64.b64encode(digest).decode('ascii') + "'")
    game = page != 'gallery.html'
    connections = ['https://stampede-dash.goatcounter.com/count'] if game else []
    if 'https://api.open-meteo.com/v1/forecast' in html:
        connections.append('https://api.open-meteo.com/v1/forecast')
    if page == 'index.html':
        connections.append('https://stampede-dash-yyc-races.expertdolphin64.chatgpt.site/race')
    rules = [
        "default-src 'none'", "base-uri 'none'", "object-src 'none'",
        "frame-src 'none'", "worker-src 'none'", "form-action 'none'",
        "script-src-attr 'none'", 'script-src ' + ' '.join(hashes),
        "style-src 'unsafe-inline'", "img-src data: blob:" if game else "img-src 'self'",
        "font-src data:", "connect-src " + (' '.join(connections) or "'none'"),
    ]
    return CSP + '; '.join(rules) + '">\n' + END

def with_policy(html, page):
    if html.count(MARKER) != 1:
        raise ValueError(f'{page}: expected one early charset declaration')
    if CSP in html:
        i = html.index(CSP)
        j = html.index(END, i) + len(END)
        html = html[:i] + html[j:].removeprefix('\n')
    if re.search(r'<(?:script|base|link|style)\b', html.split(MARKER)[0], re.I):
        raise ValueError(f'{page}: policy would be too late')
    return html.replace(MARKER, MARKER + '\n' + policy(html, page))

def check(page, html):
    if 'gc.zgo.at/count.js' in html or 'http-equiv="Content-Security-Policy"' not in html:
        raise ValueError(f'{page}: unexpected analytics loader or missing policy')
    for link in re.findall(r'<a\s[^>]*>', html, re.I):
        if 'target="_blank"' in link and 'rel="noopener noreferrer"' not in link:
            raise ValueError(f'{page}: missing external link isolation')
        if 'data-donate=' in link and 'href="https://calgaryunitedway.org/donate/"' not in link:
            raise ValueError(f'{page}: review donation destination')
    if page in ('index.html','city.html') and 'window.SD_PUBLIC = true;' not in html:
        raise ValueError(f'{page}: expected public mode')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', help='Trust reviewed inline scripts and regenerate CSP hashes')
    args = parser.parse_args()
    for name in PAGES:
        file = ROOT / name
        src = file.read_text(encoding='utf-8')
        updated = with_policy(src, name)
        if updated != src and not args.refresh:
            raise SystemExit(f'{name}: review changes before refreshing the policy')
        check(name, updated)
        if args.refresh and src != updated:
            file.write_text(updated, encoding='utf-8')
        print(name, 'OK')
