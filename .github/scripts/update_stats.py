"""Render the profile's live cards in assets/, in dark and light versions.

Reads public data from the GitHub API with the workflow's GITHUB_TOKEN (no other
secrets): the profile and repos from REST, and the contribution calendar from
GraphQL. Writes:
  assets/dashboard-dark.svg, assets/dashboard-light.svg  (animated activity dashboard)
  assets/languages.svg, assets/languages-light.svg       (top languages by repo)
If the contribution calendar can't be read, the dashboard files are left as they
are and the run prints a warning, so the profile never shows an empty card.

Run offline with --data FILE.json, where the file holds {"user": {...},
"repos": [...], "calendar": {"totalContributions": N, "weeks": [...]}}.
"""
import argparse, html, json, os, sys, urllib.request
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile_art  # noqa: E402

THEMES = profile_art.THEMES
SANS, MONO = profile_art.SANS, profile_art.MONO
W, H = 400, 214
e = html.escape
API = 'https://api.github.com'
CALENDAR_QUERY = '''query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays {
    date weekday contributionCount contributionLevel } } } } } }'''


def request(url, token, body=None):
    headers = {'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28',
               'User-Agent': 'profile-stats'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(user, token):
    profile = request(f'{API}/users/{user}', token)
    repos, page = [], 1
    while True:
        batch = request(f'{API}/users/{user}/repos?type=owner&per_page=100&page={page}', token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    return profile, repos


def fetch_calendar(user, token):
    if not token:
        raise RuntimeError('GraphQL needs a token')
    res = request(f'{API}/graphql', token, {'query': CALENDAR_QUERY, 'variables': {'login': user}})
    if res.get('errors'):
        raise RuntimeError(res['errors'][0].get('message', 'GraphQL error'))
    return res['data']['user']['contributionsCollection']['contributionCalendar']


def text(x, y, s, size, fill, bold=False, mono=False, anchor='start'):
    wgt = ' font-weight="700"' if bold else ''
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}"'
            f'{wgt} fill="{fill}" text-anchor="{anchor}">{e(str(s))}</text>\n')


def languages_svg(repos, c):
    bars = [c['acc'], c['acc2'], c['acc3'], c['acc4'], '#f778ba' if c is THEMES['dark'] else '#bf3989']
    counts = Counter(r['language'] for r in repos if not r.get('fork') and r.get('language'))
    top = counts.most_common(5)
    total = sum(counts.values()) or 1
    b = text(24, 40, 'Top languages by repo', 14, c['acc'], mono=True)
    x, bw = 24, W - 48
    b += f'<clipPath id="bar"><rect x="24" y="56" width="{bw}" height="10" rx="5"/></clipPath>\n<g clip-path="url(#bar)">\n'
    b += f'<rect x="24" y="56" width="{bw}" height="10" fill="{c["bg2"]}"/>\n'
    for i, (lang, n) in enumerate(top):
        w = bw * n / total
        b += f'<rect x="{x:.1f}" y="56" width="{w:.1f}" height="10" fill="{bars[i]}"/>\n'
        x += w
    b += '</g>\n'
    for i, (lang, n) in enumerate(top):
        y = 92 + i * 22
        b += f'<circle cx="30" cy="{y - 4}" r="5" fill="{bars[i]}"/>\n'
        b += text(44, y, lang, 13, c['fg'])
        b += text(W - 24, y, f'{n} repo{"s" if n != 1 else ""} · {100 * n / total:.0f}%', 12, c['muted'], mono=True, anchor='end')
    title = 'Top languages by repo: ' + ', '.join(f'{l} {n}' for l, n in top)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{e(title)}">\n<title>{e(title)}</title>\n'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>\n{b}</svg>\n')


def write(path, content):
    with open(path, 'w') as f:
        f.write(content)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--user', default=os.environ.get('GITHUB_REPOSITORY_OWNER', 'Shubh-kr'))
    ap.add_argument('--data', help='offline JSON with "user", "repos" and "calendar"')
    ap.add_argument('--out', default='assets')
    a = ap.parse_args()
    token = os.environ.get('GITHUB_TOKEN')
    if a.data:
        d = json.load(open(a.data))
        profile, repos, calendar = d['user'], d['repos'], d.get('calendar')
    else:
        profile, repos = fetch(a.user, token)
        try:
            calendar = fetch_calendar(a.user, token)
        except Exception as err:  # keep the last good dashboard
            print(f'::warning::Could not read the contribution calendar, keeping the old dashboard: {err}')
            calendar = None
    os.makedirs(a.out, exist_ok=True)
    write(os.path.join(a.out, 'languages.svg'), languages_svg(repos, THEMES['dark']))
    write(os.path.join(a.out, 'languages-light.svg'), languages_svg(repos, THEMES['light']))
    if calendar:
        weeks = [w['contributionDays'] for w in calendar['weeks']][-52:]
        stats = {'total': calendar['totalContributions'], 'repos': profile.get('public_repos', len(repos)),
                 'followers': profile.get('followers', 0)}
        for mode in ('dark', 'light'):
            write(os.path.join(a.out, f'dashboard-{mode}.svg'), profile_art.dashboard(THEMES[mode], weeks, stats))
        print(f'wrote dashboard: {stats}', file=sys.stderr)
    print(f'wrote languages for {len(repos)} repos', file=sys.stderr)


if __name__ == '__main__':
    main()
