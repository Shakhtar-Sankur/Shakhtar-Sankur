"""Daily check for the profile README.

Asks GitHub's API about each pull request in fixes.json and draws
assets/verify-cable.svg: how many are confirmed merged, the list, and the time of the check.
Run daily by .github/workflows/verify.yml.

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

b64 = lambda p: base64.b64encode(open(os.path.join(ROOT, 'assets', 'fonts', p), 'rb').read()).decode()
FONTS = ("@font-face{font-family:S;font-weight:400 700;src:url(data:font/woff2;base64,%s)}"
         "@font-face{font-family:D;src:url(data:font/woff2;base64,%s)}") % (b64('hanken-grotesk.woff2'), b64('libre-caslon-display.woff2'))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
nice = lambda d: '%d %s' % (d.day, d.strftime('%B %Y'))
W, CW, X, Y0, RH = 1280, 366, (56, 457, 858), 262, 33
PER = -(-len(rows) // 3)
H = Y0 + PER * RH + 40
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{good} of {len(rows)} contributions confirmed merged by GitHub on {nice(now)}">',
     f'<style>{FONTS}text{{font-family:S,system-ui,sans-serif}}.d{{font-family:D,Georgia,serif}}</style>',
     f'<rect width="{W}" height="{H}" fill="#080808"/>',
     f'<text x="50" y="166" class="d" font-size="150" letter-spacing="-5" fill="#fff">{good} of {len(rows)}</text>',
     f'<text x="{W - 56}" y="112" text-anchor="end" font-size="25" font-weight="600" fill="#fff">contributions confirmed merged by GitHub</text>',
     f'<text x="{W - 56}" y="148" text-anchor="end" font-size="20" fill="#b9b9b9">Checked again every day. Last check: {nice(now)}, {now.strftime("%H:%M")} UTC</text>',
     f'<rect x="56" y="206" width="{W - 112}" height="2" fill="#d6aa58"/>']
for i, r in enumerate(rows):
    x, y = X[i // PER], Y0 + (i % PER) * RH
    mark = (f'<path d="M{x},{y - 6} l5,5 l9,-11" fill="none" stroke="#d6aa58" stroke-width="2.4"/>' if r['ok'] else
            f'<path d="M{x},{y - 12} l11,11 M{x + 11},{y - 12} l-11,11" fill="none" stroke="#ff6b5e" stroke-width="2.4"/>')
    o.append(f'{mark}<text x="{x + 26}" y="{y}" font-size="18.5" font-weight="500" fill="#fff">{esc(r["label"])}</text>'
             f'<text x="{x + CW}" y="{y}" text-anchor="end" font-size="17" fill="#a3a3a3">{"#%d" % r["n"] if r["ok"] else "not confirmed"}</text>')
o.append('</svg>')
out = os.path.join(ROOT, 'assets', 'verify-cable.svg')
open(out, 'w', encoding='utf-8').write('\n'.join(o))
print('%s: %d of %d confirmed on %s' % (out, good, len(rows), nice(now)))
