"""Render the profile's stats cards as static SVGs in assets/.

Reads public data from the GitHub REST API with the workflow's GITHUB_TOKEN
(no other secrets) and writes assets/stats.svg and assets/languages.svg in the
same dark style as the other profile cards. Run offline with --data FILE.json,
where the file holds {"user": {...}, "repos": [...]} in the REST API's shape.
"""
import argparse, html, json, os, sys, urllib.request
from collections import Counter

BG, BORDER, TILE, FG, MUTED, ACC = '#0d1117', '#30363d', '#161b22', '#f0f6fc', '#8b949e', '#2dd4bf'
BARS = ['#2dd4bf', '#58a6ff', '#a371f7', '#f0b72f', '#f778ba']
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
W, H = 400, 214
e = html.escape


def get(url, token):
    req = urllib.request.Request(url, headers={
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
        'User-Agent': 'profile-stats',
        **({'Authorization': f'Bearer {token}'} if token else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(user, token):
    api = 'https://api.github.com'
    profile = get(f'{api}/users/{user}', token)
    repos, page = [], 1
    while True:
        batch = get(f'{api}/users/{user}/repos?type=owner&per_page=100&page={page}', token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    return profile, repos


def text(x, y, s, size, fill, bold=False, mono=False, anchor='start'):
    wgt = ' font-weight="700"' if bold else ''
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}"'
            f'{wgt} fill="{fill}" text-anchor="{anchor}">{e(str(s))}</text>\n')


def frame(title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{e(title)}">\n<title>{e(title)}</title>\n'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{BG}" stroke="{BORDER}"/>\n{body}</svg>\n')


def stats_svg(profile, repos):
    own = [r for r in repos if not r.get('fork')]
    items = [
        ('Public repos', profile.get('public_repos', len(repos))),
        ('Stars earned', sum(r.get('stargazers_count', 0) for r in own)),
        ('Forks of my repos', sum(r.get('forks_count', 0) for r in own)),
        ('Followers', profile.get('followers', 0)),
    ]
    b = text(24, 40, 'GitHub activity', 14, ACC, mono=True)
    for i, (label, value) in enumerate(items):
        x, y = 24 + (i % 2) * 180, 62 + (i // 2) * 66
        b += f'<rect x="{x}" y="{y}" width="172" height="56" rx="8" fill="{TILE}"/>\n'
        b += text(x + 14, y + 28, value, 22, FG, bold=True)
        b += text(x + 14, y + 46, label, 12, MUTED)
    b += text(24, H - 14, 'Refreshed daily by a GitHub Action', 11, MUTED, mono=True)
    title = 'GitHub activity: ' + ', '.join(f'{v} {k.lower()}' for k, v in items)
    return frame(title, b)


def languages_svg(repos):
    counts = Counter(r['language'] for r in repos if not r.get('fork') and r.get('language'))
    top = counts.most_common(5)
    total = sum(counts.values()) or 1
    b = text(24, 40, 'Top languages by repo', 14, ACC, mono=True)
    # stacked bar
    x, bw = 24, W - 48
    b += f'<clipPath id="bar"><rect x="24" y="56" width="{bw}" height="10" rx="5"/></clipPath>\n<g clip-path="url(#bar)">\n'
    b += f'<rect x="24" y="56" width="{bw}" height="10" fill="{TILE}"/>\n'
    for i, (lang, n) in enumerate(top):
        w = bw * n / total
        b += f'<rect x="{x:.1f}" y="56" width="{w:.1f}" height="10" fill="{BARS[i]}"/>\n'
        x += w
    b += '</g>\n'
    for i, (lang, n) in enumerate(top):
        y = 92 + i * 22
        b += f'<circle cx="30" cy="{y - 4}" r="5" fill="{BARS[i]}"/>\n'
        b += text(44, y, lang, 13, FG)
        b += text(W - 24, y, f'{n} repo{"s" if n != 1 else ""} · {100 * n / total:.0f}%', 12, MUTED, mono=True, anchor='end')
    title = 'Top languages by repo: ' + ', '.join(f'{l} {n}' for l, n in top)
    return frame(title, b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--user', default=os.environ.get('GITHUB_REPOSITORY_OWNER', 'Shubh-kr'))
    ap.add_argument('--data', help='offline JSON with "user" and "repos"')
    ap.add_argument('--out', default='assets')
    a = ap.parse_args()
    if a.data:
        d = json.load(open(a.data))
        profile, repos = d['user'], d['repos']
    else:
        profile, repos = fetch(a.user, os.environ.get('GITHUB_TOKEN'))
    os.makedirs(a.out, exist_ok=True)
    for name, content in [('stats.svg', stats_svg(profile, repos)), ('languages.svg', languages_svg(repos))]:
        open(os.path.join(a.out, name), 'w').write(content)
    print(f'wrote stats for {len(repos)} repos', file=sys.stderr)


if __name__ == '__main__':
    main()
