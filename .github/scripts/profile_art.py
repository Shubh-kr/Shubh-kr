"""Animated profile art: the hero banner and the live activity dashboard.

Both are plain SVG with CSS keyframes and SMIL only (no scripts, fonts or remote
images), which GitHub renders through an <img> tag. Each comes in a dark and a
light version; the README picks one with <picture> and prefers-color-scheme.
Motion is skipped for visitors who ask for reduced motion.
"""
import html
import math
import random

e = html.escape
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    'dark': dict(bg='#0d1117', bg2='#161b22', border='#30363d', fg='#f0f6fc', text='#c9d1d9',
                 muted='#8b949e', acc='#2dd4bf', acc2='#58a6ff', acc3='#a371f7', acc4='#f0b72f',
                 grid0='#161b22', grid=['#0e4429', '#006d32', '#26a641', '#39d353'], glow=0.22),
    'light': dict(bg='#ffffff', bg2='#f6f8fa', border='#d0d7de', fg='#1f2328', text='#31363c',
                  muted='#59636e', acc='#0f766e', acc2='#0969da', acc3='#8250df', acc4='#9a6700',
                  grid0='#eff2f5', grid=['#aceebb', '#4ac26b', '#2da44e', '#116329'], glow=0.12),
}

# Dark card colour -> light card colour, for the static cards in assets/.
LIGHT_MAP = {k: THEMES['light'][n] for n, k in (
    (n, THEMES['dark'][n]) for n in ('bg', 'bg2', 'border', 'fg', 'text', 'muted', 'acc', 'acc2', 'acc3', 'acc4'))}

NAME = 'Shubham Kumar'
ROLE = 'AI & Data Science Engineer II · Deloitte'
FOCUS = 'LLM agents · RAG · MLOps · healthcare and pharma AI'
HERO_LABEL = ('Shubham Kumar, AI and Data Science Engineer II at Deloitte. LLM agents, RAG, MLOps, '
              'healthcare and pharma AI. 8 years in production ML, Bengaluru, India.')
PROJECTS = [('readmission-risk-ml', 'live demo'), ('pharma-mmm-agent', 'LangChain agent'),
            ('text-summarizer-api', 'FastAPI + BART')]

REDUCED = ('@media (prefers-reduced-motion: reduce){*{animation:none!important}'
           '.fade,.later{opacity:1!important}}')


def svg(w, h, body, style, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(label)}">\n<title>{e(label)}</title>\n'
            f'<style>{style}{REDUCED}</style>\n{body}</svg>\n')


def t(x, y, s, size, fill, mono=False, bold=False, anchor='start'):
    b = ' font-weight="700"' if bold else ''
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}"{b} '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def typed(idx, x, y, s, size, fill, begin, dur, chw):
    """Text revealed left to right by a clip rect whose width steps (SMIL, freezes at the end)."""
    width = len(s) * chw + 8
    steps = ';'.join(f'{width * i / len(s):.0f}' for i in range(len(s) + 1))
    return (f'<clipPath id="ty{idx}"><rect x="{x - 2}" y="{y - size - 4}" width="0" height="{size + 10}">'
            f'<animate attributeName="width" values="{steps}" begin="{begin}s" dur="{dur}s" '
            f'fill="freeze" calcMode="discrete"/></rect></clipPath>\n'
            f'<g clip-path="url(#ty{idx})">{t(x, y, e(s), size, fill)}</g>\n')


def frame(w, h, c):
    return (f'<clipPath id="frame"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12"/></clipPath>\n'
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["bg"]}" stroke="{c["border"]}"/>\n')


def runner(w, h, c, dur):
    return (f'<rect class="run" style="animation-duration:{dur}s" x="2" y="2" width="{w - 4}" height="{h - 4}" '
            f'rx="11" fill="none" stroke="{c["acc"]}" stroke-width="2" stroke-opacity=".8" pathLength="1000"/>\n')


# --------------------------------------------------------------------------- hero
def hero(c):
    W, H = 840, 260
    rnd = random.Random(7)
    style = (
        '.fade{opacity:0;animation:in .8s ease-out forwards}'
        '.rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}'
        '.later{opacity:0;animation:in .6s ease-out forwards}'
        '.node{animation:pulse 3.2s ease-in-out infinite}'
        '.sig{stroke-dasharray:10 190;stroke-dashoffset:200;animation:flow 2.6s linear infinite}'
        '.halo{animation:breathe 7s ease-in-out infinite;transform-origin:680px 130px}'
        '.run{stroke-dasharray:60 940;animation:run 10s linear infinite}'
        '@keyframes in{to{opacity:1}}'
        '@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}'
        '@keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}'
        '@keyframes flow{to{stroke-dashoffset:0}}'
        '@keyframes breathe{0%,100%{opacity:.7;transform:scale(1)}50%{opacity:1;transform:scale(1.08)}}'
        '@keyframes run{to{stroke-dashoffset:-1000}}'
    )
    b = (f'<defs><radialGradient id="g" cx="0.5" cy="0.5" r="0.5">'
         f'<stop offset="0" stop-color="{c["acc"]}" stop-opacity="{c["glow"]}"/>'
         f'<stop offset="1" stop-color="{c["acc"]}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{c["acc"]}"/>'
         f'<stop offset="1" stop-color="{c["acc2"]}"/></linearGradient></defs>\n')
    b += frame(W, H, c)
    b += '<g clip-path="url(#frame)"><ellipse class="halo" cx="680" cy="130" rx="230" ry="130" fill="url(#g)"/></g>\n'
    # a small neural network: 4 inputs, 5 and 3 hidden units, 1 output
    layers = [[60, 110, 160, 210], [45, 92, 140, 188, 235], [85, 130, 175], [130]]
    xs = [565, 645, 725, 795]
    nodes = [[(xs[i], y) for y in ys] for i, ys in enumerate(layers)]
    for i in range(len(nodes) - 1):
        for (x1, y1) in nodes[i]:
            for (x2, y2) in nodes[i + 1]:
                b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c["border"]}" stroke-width="1"/>\n'
                if rnd.random() < 0.45:
                    b += (f'<line class="sig" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" pathLength="200" '
                          f'stroke="url(#edge)" stroke-width="2" stroke-linecap="round" '
                          f'style="animation-delay:-{rnd.uniform(0, 2.6):.2f}s"/>\n')
    for i, layer in enumerate(nodes):
        col = c['acc'] if i in (0, 3) else c['acc2'] if i == 1 else c['acc3']
        for j, (x, y) in enumerate(layer):
            b += (f'<circle cx="{x}" cy="{y}" r="{7 if i == 3 else 5}" fill="{c["bg"]}" stroke="{col}" stroke-width="2"/>'
                  f'<circle class="node" cx="{x}" cy="{y}" r="{3 if i == 3 else 2}" fill="{col}" '
                  f'style="animation-delay:{i * 0.4 + j * 0.25:.2f}s"/>\n')
    b += f'<g class="fade" style="animation-delay:.1s">{t(40, 58, "~/shubh-kr $ whoami", 15, c["acc"], mono=True)}</g>\n'
    b += f'<g class="rise" style="animation-delay:.35s">{t(38, 112, NAME, 48, c["fg"], bold=True)}</g>\n'
    b += typed('r', 40, 150, ROLE, 20, c['text'], 1.0, 1.4, chw=10.6)
    b += f'<g class="later" style="animation-delay:2.2s">{t(40, 190, e(FOCUS), 14, c["muted"], mono=True)}</g>\n'
    b += (f'<g class="later" style="animation-delay:2.4s">'
          f'<rect x="40" y="208" width="196" height="28" rx="14" fill="none" stroke="{c["acc"]}"/>'
          + t(138, 227, '<tspan font-weight="700">8 yrs</tspan> production ML', 13, c['acc'], mono=True, anchor='middle')
          + f'<rect x="246" y="208" width="160" height="28" rx="14" fill="none" stroke="{c["border"]}"/>'
          + t(326, 227, 'Bengaluru, India', 13, c['text'], mono=True, anchor='middle') + '</g>\n')
    b += runner(W, H, c, 10)
    return svg(W, H, b, style, HERO_LABEL)


# ---------------------------------------------------------------------- dashboard
LEVELS = {'NONE': -1, 'FIRST_QUARTILE': 0, 'SECOND_QUARTILE': 1, 'THIRD_QUARTILE': 2, 'FOURTH_QUARTILE': 3}


def dashboard(c, weeks, stats):
    """weeks: list of weeks, each a list of {"weekday", "contributionCount", "contributionLevel"}.
    stats: dict with total (contributions in the last year), repos, followers."""
    W, H = 840, 256
    cell, gap = 11.6, 2.6
    gx, gy = 40, 52
    n = len(weeks)
    rules = ''.join(f'.d{d}{{animation-delay:{d * 0.045:.3f}s}}' for d in range(n + 7))
    style = (
        '.later{opacity:0;animation:in .6s ease-out forwards}'
        '.cell{animation:wave 7s ease-in-out infinite}'
        '.bar{transform-box:fill-box;transform-origin:left;animation:grow 1.2s cubic-bezier(.2,.7,.2,1) both}'
        '.run{stroke-dasharray:60 940;animation:run 10s linear infinite}'
        '@keyframes in{to{opacity:1}}'
        '@keyframes wave{0%,12%,100%{opacity:1}6%{opacity:.35}}'
        '@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}'
        '@keyframes run{to{stroke-dashoffset:-1000}}' + rules
    )
    b = '<defs/>\n' + frame(W, H, c)
    b += ('<g class="later">'
          + t(gx, 34, 'contributions · last 12 months', 13, c['acc'], mono=True)
          + f'<circle cx="{W - 186}" cy="30" r="5" fill="{c["grid"][2]}">'
            f'<animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
          + t(W - 40, 34, 'live · updated daily', 13, c['muted'], mono=True, anchor='end') + '</g>\n')
    b += '<g class="later" style="animation-delay:.1s">\n'
    for w, week in enumerate(weeks):
        for day in week:
            d = int(day['weekday'])
            lvl = LEVELS.get(day.get('contributionLevel', 'NONE'), -1)
            fill = c['grid0'] if lvl < 0 else c['grid'][lvl]
            b += (f'<rect class="cell d{w + d}" x="{gx + w * (cell + gap):.1f}" y="{gy + d * (cell + gap):.1f}" '
                  f'width="{cell}" height="{cell}" rx="2" fill="{fill}"/>\n')
    b += '</g>\n'
    ty = 170
    tiles = [(f'{stats["total"]:,}', 'contributions, last year'), (str(stats['repos']), 'public repos'),
             (str(stats['followers']), 'followers')]
    for i, (v, label) in enumerate(tiles):
        x = 40 + i * 140
        b += (f'<g class="later" style="animation-delay:{.5 + i * .15:.2f}s">'
              f'<rect x="{x}" y="{ty}" width="128" height="62" rx="10" fill="{c["bg2"]}" stroke="{c["border"]}"/>'
              + t(x + 14, ty + 30, v, 22, c['fg'], bold=True)
              + t(x + 14, ty + 49, label, 12, c['muted']) + '</g>\n')
    cols = [c['acc'], c['acc2'], c['acc3']]
    for i, ((name, note), col) in enumerate(zip(PROJECTS, cols)):
        y, x = ty + i * 22, 470
        b += (f'<g class="later" style="animation-delay:{.8 + i * .15:.2f}s">'
              f'<rect class="bar" x="{x}" y="{y}" width="330" height="18" rx="9" fill="{col}" fill-opacity=".14" '
              f'style="animation-delay:{.9 + i * .15:.2f}s"/>'
              f'<circle cx="{x + 12}" cy="{y + 9}" r="3.5" fill="{col}"/>'
              + t(x + 24, y + 13, name, 12, c['fg'], mono=True, bold=True)
              + t(x + 320, y + 13, note, 11, c['muted'], mono=True, anchor='end') + '</g>\n')
    b += runner(W, H, c, 10)
    label = (f'GitHub activity: {stats["total"]:,} contributions in the last year, {stats["repos"]} public repos, '
             f'{stats["followers"]} followers. Projects: ' + ', '.join(p for p, _ in PROJECTS) + '.')
    return svg(W, H, b, style, label)


def to_light(svg_text):
    """Recolour a dark static card for light mode."""
    for dark, light in LIGHT_MAP.items():
        svg_text = svg_text.replace(dark, light)
    return svg_text
