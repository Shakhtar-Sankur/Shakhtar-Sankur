"""Verification cable for the profile README.

Asks GitHub's API about each pull request in fixes.json and draws
assets/verify-cable.svg: a typewritten "cable" listing every pull request with its
merge date, and a stamp with today's date. Run daily by .github/workflows/verify.yml.

If GitHub does not answer for any pull request, the script exits with an error and
leaves the previous image in place, so the profile never shows a half-finished check.
"""
import base64
import datetime as dt
import json
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = json.load(open(os.path.join(ROOT, 'scripts', 'fixes.json'), encoding='utf-8'))
TOKEN = os.environ.get('GITHUB_TOKEN', '')


CACHE = json.load(open(os.environ['VERIFY_CACHE'])) if os.environ.get('VERIFY_CACHE') else None  # preview only: saved API answers


def api(repo, n):
    if CACHE is not None:
        return CACHE['%s#%d' % (repo, n)]
    return get('https://api.github.com/repos/%s/pulls/%d' % (repo, n))


def in_branch(repo, sha, branch):
    """True when commit sha is part of branch: GitHub's compare of sha...branch is 'ahead' or 'identical'."""
    if CACHE is not None:
        return CACHE['%s@%s' % (repo, sha)]
    return get('https://api.github.com/repos/%s/compare/%s...%s' % (repo, sha, branch)).get('status') in ('ahead', 'identical')


def get(url):
    req = urllib.request.Request(url,
                                 headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-verify-cable'})
    if TOKEN:
        req.add_header('Authorization', 'Bearer ' + TOKEN)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def day(s):
    return dt.datetime.strptime(s[:10], '%Y-%m-%d').date()


rows = []
for f in FIXES:
    try:
        d = api(f['repo'], f['n'])
        if d.get('merged'):
            rows.append(dict(f, ok=True, when=day(d['merged_at']), status='MERGED'))
        elif f.get('landed_commit'):
            ok = in_branch(f['repo'], f['landed_commit'], f.get('branch', 'main'))
            rows.append(dict(f, ok=ok, when=day(d['closed_at'] or d['created_at']),
                             status=('IN %s @%s' % (f.get('branch', 'main').upper(), f['landed_commit'][:7])) if ok else 'NOT CONFIRMED'))
        elif f.get('landed_via'):
            d2 = api(f['repo'], f['landed_via'])
            ok = bool(d2.get('merged'))
            when = day(d2['merged_at']) if ok else day(d['closed_at'] or d['created_at'])
            rows.append(dict(f, ok=ok, when=when, status=('LANDED VIA #%d' % f['landed_via']) if ok else 'NOT CONFIRMED'))
        else:
            rows.append(dict(f, ok=False, when=day(d['created_at']), status='NOT CONFIRMED'))
    except Exception as e:  # GitHub did not answer: keep yesterday's image
        sys.exit('GitHub did not answer for %s#%d: %s' % (f['repo'], f['n'], e))

# rows stay in fixes.json order: government and public science, universities, industry (no merge dates shown)
good = sum(r['ok'] for r in rows)
now = dt.datetime.now(dt.timezone.utc)
DATE = now.strftime('%d %b %Y').upper()
STAMP_TIME = now.strftime('%H:%M UTC')

b64 = lambda p: base64.b64encode(open(os.path.join(ROOT, 'assets', 'fonts', p), 'rb').read()).decode()
FONTS = ("@font-face{font-family:C;font-weight:700;src:url(data:font/woff2;base64,%s)}"
         "@font-face{font-family:B;font-style:italic;font-weight:500;src:url(data:font/woff2;base64,%s)}") % (b64('courier-prime-700.woff2'), b64('bodoni-moda-italic-500.woff2'))
c = dict(bg='#f3eee2', card='#fbf7ec', ink='#0e0e0e', ink2='#34322d', mute='#776f60', navy='#14275a', red='#b5132b', gold='#b08a2e')
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
W, CW, X1, X2, Y0, RH = 1280, 560, 56, 664, 140, 22
PER = (len(rows) + 1) // 2
H = Y0 + PER * RH + 108
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Verification cable: {good} of {len(rows)} pull requests confirmed merged by GitHub on {DATE}">',
     f'<style>{FONTS}.c{{font-family:C,"Courier New",monospace;font-weight:700}}.b{{font-family:B,Didot,Georgia,serif;font-style:italic;font-weight:500}}</style>',
     '<defs><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .35 0 0 0 0 .28 0 0 0 0 .15 0 0 0 .08 0"/></filter>'
     f'<clipPath id="type"><rect x="56" y="70" width="0" height="26"><animate attributeName="width" from="0" to="760" begin=".3s" dur="1.1s" fill="freeze" calcMode="discrete" values="0;95;190;285;380;475;570;665;760" keyTimes="0;.125;.25;.375;.5;.625;.75;.875;1"/></rect></clipPath>'
     f'<clipPath id="cp"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#cp)">',
     f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/><rect width="{W}" height="{H}" filter="url(#grain)"/>']
seg = (W - 6) / 3
for k, col in enumerate([c['navy'], c['red'], c['navy']]):
    x = k * (seg + 3)
    o.append(f'<rect x="{x:.1f}" y="0" width="{seg:.1f}" height="7" fill="{col}"/><rect x="{x:.1f}" y="{H - 7}" width="{seg:.1f}" height="7" fill="{col}"/>')
o.append(f'<rect x="16" y="20" width="{W - 32}" height="{H - 40}" rx="8" fill="none" stroke="{c["gold"]}" stroke-width="1.2"/><rect x="21" y="25" width="{W - 42}" height="{H - 50}" rx="5" fill="none" stroke="{c["gold"]}" stroke-width=".6"/>')
o.append(f'<text x="56" y="60" class="c" font-size="13" letter-spacing="2.4"><tspan fill="{c["red"]}">CASE FILE SK-{len(rows)}</tspan><tspan fill="{c["ink2"]}"> · VERIFICATION CABLE · {DATE}</tspan></text>')
o.append(f'<text x="{W - 56}" y="62" text-anchor="end" class="b" font-size="24" fill="{c["navy"]}">Re-checked by GitHub, every day</text>')
o.append(f'<text x="56" y="90" class="c" font-size="13" letter-spacing="1.2" fill="{c["ink"]}" clip-path="url(#type)">&gt; GET api.github.com · {len(rows)} PULL REQUESTS · EACH ONE ANSWERED LIVE ▌</text>')
o.append(f'<line x1="56" x2="{W - 56}" y1="108" y2="108" stroke="{c["navy"]}"/><line x1="56" x2="{W - 56}" y1="112" y2="112" stroke="{c["navy"]}"/>')
CH = 7.8  # Courier Prime advance at 13 px
for i, r in enumerate(rows):
    x = X1 if i < PER else X2
    y = Y0 + (i % PER) * RH
    left = '%s #%d' % (r['label'], r['n'])
    col = c['navy'] if r['ok'] else c['red']
    mark = (f'<path d="M{x},{y - 5} l4,4 l8,-9" fill="none" stroke="{c["navy"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>' if r['ok'] else
            f'<path d="M{x},{y - 10} l9,9 M{x + 9},{y - 10} l-9,9" fill="none" stroke="{c["red"]}" stroke-width="2.2" stroke-linecap="round"/>')
    a = x + 22 + len(left) * CH + 8
    b = x + CW - len(r['status']) * CH - 8
    o.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{1.5 + i * 0.09:.2f}s" dur=".2s" fill="freeze"/>{mark}'
             f'<text x="{x + 22}" y="{y}" class="c" font-size="13" fill="{c["ink"]}">{esc(left)}</text>'
             f'<line x1="{a:.1f}" x2="{b:.1f}" y1="{y - 3}" y2="{y - 3}" stroke="{c["gold"]}" stroke-dasharray="1 4" stroke-linecap="round"/>'
             f'<text x="{x + CW}" y="{y}" text-anchor="end" class="c" font-size="13" fill="{col}">{esc(r["status"])}</text></g>')
yR = Y0 + PER * RH + 8
t_end = 1.5 + len(rows) * 0.09 + 0.3
o.append(f'<line x1="56" x2="{W - 56}" y1="{yR - 14}" y2="{yR - 14}" stroke="{c["navy"]}" stroke-opacity=".5"/>')
o.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t_end:.2f}s" dur=".3s" fill="freeze"/>'
         f'<text x="56" y="{yR + 16}" class="c" font-size="15" letter-spacing="1.6" fill="{c["ink"]}">RESULT: <tspan fill="{c["red"]}">{good} OF {len(rows)} MERGED</tspan> BY THE PEOPLE WHO LEAD THE PROJECTS</text>'
         f'<text x="56" y="{yR + 42}" class="c" font-size="11" letter-spacing="1" fill="{c["mute"]}">Checked {DATE}, {STAMP_TIME}, by a GitHub Action in this repository · scripts/verify_cable.py</text></g>')
cx, cy = W - 210, yR + 20
stamp_txt = 'VERIFIED · %s' % DATE if good == len(rows) else 'CHECK · %s' % DATE
w = len(stamp_txt) * 11.6 + 30  # 15 px Courier (9 px) + 2.6 px letter-spacing
o.append(f'<g transform="translate({cx} {cy}) rotate(-7)"><g opacity="0"><animate attributeName="opacity" from="0" to=".92" begin="{t_end + 0.5:.2f}s" dur=".3s" fill="freeze"/>'
         f'<animateTransform attributeName="transform" type="scale" values="1.9;1" begin="{t_end + 0.5:.2f}s" dur=".35s" fill="freeze"/>'
         f'<rect x="{-w / 2:.1f}" y="-20" width="{w:.1f}" height="40" rx="5" fill="none" stroke="{c["red"]}" stroke-width="2.6"/>'
         f'<rect x="{-w / 2 + 5:.1f}" y="-15" width="{w - 10:.1f}" height="30" rx="3" fill="none" stroke="{c["red"]}" stroke-width="1.2"/>'
         f'<text y="5.5" text-anchor="middle" class="c" font-size="15" letter-spacing="2.6" fill="{c["red"]}">{stamp_txt}</text></g></g>')
o.append('</g></svg>')
out = os.path.join(ROOT, 'assets', 'verify-cable.svg')
open(out, 'w', encoding='utf-8').write('\n'.join(o))
print('%s: %d of %d confirmed on %s' % (out, good, len(rows), DATE))
