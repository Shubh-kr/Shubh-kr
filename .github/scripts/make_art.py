"""Write the static art: the animated hero (dark and light) and light versions of
the dark cards in assets/. Run after changing a card or profile_art.py:
    python3 .github/scripts/make_art.py
"""
import glob, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile_art  # noqa: E402

OUT = 'assets'

for mode in ('dark', 'light'):
    with open(os.path.join(OUT, f'hero-{mode}.svg'), 'w') as f:
        f.write(profile_art.hero(profile_art.THEMES[mode]))

for path in sorted(glob.glob(os.path.join(OUT, '*.svg'))):
    name = os.path.basename(path)
    if name.endswith('-light.svg') or name.startswith(('hero-', 'dashboard-', 'languages', 'header')):
        continue
    with open(path) as f:
        light = profile_art.to_light(f.read())
    with open(path[:-4] + '-light.svg', 'w') as f:
        f.write(light)
    print('light:', name)
