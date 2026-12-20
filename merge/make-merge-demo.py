"""Builds merge-demo/ next to this script: a Git repository stopped in the middle of a
merge, with conflicts of every kind the MDZip merge driver produces.

Run it again any time to reset the demo:  python make-merge-demo.py

Needs: git, Pillow (pip install pillow), and the mdz CLI 2.2.0 or later on
your PATH, or its path in the MDZ environment variable.

What the merge of `crew-update` (theirs) into `main` (yours) leaves:

guide.mdz (merged by `mdz merge`):
  index.md               4 conflicts: overview paragraph, crew table row,
                         docking step, a heading. Merged cleanly: schedule
                         list (both sides, different items), notes (theirs),
                         new airlock image link (theirs).
  chapters/systems.md    1 conflict (power paragraph); code block change
                         from theirs merges cleanly.
  chapters/faq.md        added by yours: kept.
  chapters/history.md    yours edited it, theirs deleted it: kept, edited.
  images/station.png     both replaced it: yours kept, theirs added as
                         images/station.theirs.png.
  images/team.png        yours renamed images/crew.png (and its link),
                         theirs replaced the picture: theirs' picture,
                         under your new name.
  images/airlock.png     added by theirs.
  images/layout.svg      only yours changed it: yours.
  data/supplies.csv      1 conflict (both changed the oxygen line).
  manifest.json          both changed the title: yours kept.

legacy.mdz               `merge=binary` in .gitattributes: a whole-file
                         conflict, for the Keep Yours / Keep Theirs /
                         Compare path.
checklist.md             a plain Markdown file with 2 conflicts (Git's own
                         merge, diff3 style).
"""
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPO = HERE / 'merge-demo'
MDZ = Path(os.environ.get('MDZ') or shutil.which('mdz') or 'mdz')


def run(*args, check=True, cwd=REPO):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if check and result.returncode != 0:
        sys.exit(f'{" ".join(map(str, args))} failed:\n{result.stdout}{result.stderr}')
    return result


def git(*args, check=True):
    return run('git', *args, check=check)


def picture(path, label, colour, shape='circle'):
    """A 480x270 picture with a big label, so it's obvious which version you see."""
    image = Image.new('RGB', (480, 270), colour)
    draw = ImageDraw.Draw(image)
    if shape == 'circle':
        draw.ellipse((40, 45, 220, 225), outline='white', width=8)
        draw.ellipse((100, 105, 160, 165), fill='white')
    elif shape == 'people':
        for x in (70, 160, 250):
            draw.ellipse((x, 70, x + 50, 120), fill='white')
            draw.rectangle((x - 5, 130, x + 55, 210), fill='white')
    else:
        draw.rectangle((60, 60, 200, 210), outline='white', width=8)
        draw.line((130, 60, 130, 210), fill='white', width=6)
    try:
        font = ImageFont.truetype('arialbd.ttf', 46)
    except OSError:
        font = ImageFont.load_default()
    draw.text((250, 110), label, fill='white', font=font)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def edit(root, rel, old, new):
    path = root / rel
    text = path.read_text(encoding='utf-8')
    if text.count(old) != 1:
        sys.exit(f'{rel}: expected one {old!r}')
    path.write_text(text.replace(old, new), encoding='utf-8', newline='\n')


def pack(src, archive, title):
    run(str(MDZ), 'create', str(src), str(archive), '--force', '--no-interactive',
        '--title', title, '--entry-point', 'index.md', '--filter', '**/*', cwd=HERE)


INDEX = """# Orbital Station Field Guide

## Overview

The station orbits at 410 km and completes a lap every 92 minutes. Visitors arrive by shuttle and stay for up to two weeks.

![The station from the approach corridor](images/station.png)

## Crew

| Role | Name | Shift |
|---|---|---|
| Commander | Kim | Day |
| Engineer | Lee | Night |
| Medic | Ortiz | Day |
| Botanist | Nakamura | Swing |

![The crew](images/crew.png)

## Schedule

- 06:00 Wake-up and systems check
- 07:00 Breakfast in the galley
- 09:00 Experiments block A
- 12:00 Lunch
- 13:00 Experiments block B
- 18:00 Exercise
- 20:00 Dinner and briefing

## Docking procedure

1. Confirm the docking window with ground control.
2. Align the shuttle with the port's guide lights.
3. Close to 10 metres and hold for a visual check.
4. Final approach at 5 cm per second.
5. Engage the latches and equalise pressure.

![Station layout](images/layout.svg)

## Notes

Keep loose items in the mesh pockets. Anything left floating ends up in the air filters by morning.

See [Station systems](chapters/systems.md) for power and life support.
"""

SYSTEMS = """# Station systems

## Power

Eight solar wings produce 120 kW in sunlight. Batteries carry the station through the 36 minutes of each orbit spent in Earth's shadow.

## Life support

Oxygen comes from splitting water. Carbon dioxide is scrubbed and vented.

## Telemetry

```text
POWER   OK   120.0 kW
O2      OK    21.0 %
CO2     OK     0.3 %
```

Readings are sent to the ground every ten seconds.
"""

HISTORY = """# History

The first module launched in 2031. The station has been crewed without a break since 2033.
"""

LAYOUT = """<svg xmlns="http://www.w3.org/2000/svg" width="480" height="160" viewBox="0 0 480 160">
  <rect width="480" height="160" fill="#20242c"/>
  <rect x="30" y="60" width="120" height="40" fill="#8a94a6"/>
  <rect x="180" y="50" width="120" height="60" fill="#c8ced8"/>
  <rect x="330" y="60" width="120" height="40" fill="#8a94a6"/>
  <text x="90" y="130" fill="#ffffff" font-family="sans-serif" font-size="14" text-anchor="middle">Lab</text>
  <text x="240" y="130" fill="#ffffff" font-family="sans-serif" font-size="14" text-anchor="middle">Hub</text>
  <text x="390" y="130" fill="#ffffff" font-family="sans-serif" font-size="14" text-anchor="middle">Quarters</text>
</svg>
"""

SUPPLIES = """item,unit,stock,reorder_at
water,litres,2400,800
oxygen,kg,310,120
food,days,90,30
filters,pieces,48,12
"""

CHECKLIST = """# Pre-launch checklist

- [ ] Fuel loaded
- [ ] Weather go
- [ ] Crew strapped in

Launch director: Patel.

Countdown starts at T-60 minutes.
"""


def main():
    if not MDZ.exists():
        sys.exit('mdz CLI not found: install it (https://github.com/mdzip-project/mdzip-cli) or set MDZ to its path.')
    # Empty the folder rather than delete it, so this works while VS Code has it open.
    def unlock(func, path, _):
        os.chmod(path, stat.S_IWRITE)
        func(path)
    REPO.mkdir(exist_ok=True)
    for child in REPO.iterdir():
        if child.is_dir():
            shutil.rmtree(child, onerror=unlock)
        else:
            os.chmod(child, stat.S_IWRITE)
            child.unlink()
    work = HERE / '.merge-demo-src'
    if work.exists():
        shutil.rmtree(work)

    git('init', '-q', '-b', 'main')
    git('config', 'user.name', 'Demo')
    git('config', 'user.email', 'demo@example.com')
    git('config', 'core.autocrlf', 'false')
    git('config', 'merge.conflictStyle', 'diff3')
    mdz = MDZ.as_posix()
    git('config', 'merge.mdz.name', 'MDZip archive merge')
    git('config', 'merge.mdz.driver', f'"{mdz}" merge %O %A %B --marker-size %L --path %P')
    git('config', 'diff.mdz.textconv', f'"{mdz}" textconv')
    (REPO / '.gitattributes').write_text('*.mdz merge=mdz diff=mdz\nlegacy.mdz merge=binary\n', newline='\n')

    # ---- base ----------------------------------------------------------
    base = work / 'base'
    write(base, 'index.md', INDEX)
    write(base, 'chapters/systems.md', SYSTEMS)
    write(base, 'chapters/history.md', HISTORY)
    write(base, 'images/layout.svg', LAYOUT)
    write(base, 'data/supplies.csv', SUPPLIES)
    picture(base / 'images/station.png', 'BASE', '#4a5568')
    picture(base / 'images/crew.png', 'BASE', '#4a5568', 'people')
    pack(base, REPO / 'guide.mdz', 'Orbital Station Field Guide')

    legacy = work / 'legacy-base'
    write(legacy, 'index.md', '# Legacy notes\n\nThis archive is set to merge=binary, so Git can only keep one whole version.\n')
    pack(legacy, REPO / 'legacy.mdz', 'Legacy notes')
    write(REPO, 'checklist.md', CHECKLIST)
    git('add', '.')
    git('commit', '-qm', 'Base field guide')

    # ---- theirs: crew-update ------------------------------------------
    git('checkout', '-qb', 'crew-update')
    theirs = work / 'theirs'
    shutil.copytree(base, theirs)
    edit(theirs, 'index.md', 'The station orbits at 410 km and completes a lap every 92 minutes.',
         'The station orbits at 415 km after this spring\'s reboost and circles the Earth every 92.5 minutes.')
    edit(theirs, 'index.md', '| Engineer | Lee | Night |', '| Chief engineer | Lee | Day |')
    edit(theirs, 'index.md', '3. Close to 10 metres and hold for a visual check.',
         '3. Close to 20 metres, hold, and wait for the crew\'s go.')
    edit(theirs, 'index.md', '## Docking procedure', '## Docking')
    edit(theirs, 'index.md', '- 06:00 Wake-up and systems check', '- 06:30 Wake-up and systems check')
    edit(theirs, 'index.md', 'Anything left floating ends up in the air filters by morning.',
         'Anything left floating ends up in the air filters by morning, so check them after every shift.')
    edit(theirs, 'index.md', '![Station layout](images/layout.svg)',
         '![Station layout](images/layout.svg)\n\n![The airlock](images/airlock.png)')
    edit(theirs, 'chapters/systems.md', 'Eight solar wings produce 120 kW in sunlight.',
         'Eight solar wings produce 160 kW in sunlight since the new panels went up.')
    edit(theirs, 'chapters/systems.md', 'O2      OK    21.0 %', 'O2      OK    20.8 %')
    edit(theirs, 'data/supplies.csv', 'oxygen,kg,310,120', 'oxygen,kg,280,150')
    (theirs / 'chapters/history.md').unlink()
    picture(theirs / 'images/station.png', 'THEIRS', '#2f855a')
    picture(theirs / 'images/crew.png', 'THEIRS', '#2f855a', 'people')
    picture(theirs / 'images/airlock.png', 'THEIRS', '#2f855a', 'door')
    pack(theirs, REPO / 'guide.mdz', 'Field Guide: Orbital Station')

    legacy_theirs = work / 'legacy-theirs'
    shutil.copytree(legacy, legacy_theirs)
    edit(legacy_theirs, 'index.md', 'This archive', 'Their version: this archive')
    pack(legacy_theirs, REPO / 'legacy.mdz', 'Legacy notes')
    write(REPO, 'checklist.md', CHECKLIST
          .replace('- [ ] Weather go', '- [x] Weather go (checked 05:40)')
          .replace('Launch director: Patel.', 'Launch director: Okafor.'))
    git('add', '.')
    git('commit', '-qm', 'Crew update: new orbit, Lee to day shift, new panels')

    # ---- yours: main ----------------------------------------------------
    git('checkout', '-q', 'main')
    ours = work / 'ours'
    shutil.copytree(base, ours)
    edit(ours, 'index.md', 'The station orbits at 410 km and completes a lap every 92 minutes.',
         'The station orbits at **410 km** and completes a lap every *92 minutes*, about 16 a day.')
    edit(ours, 'index.md', '| Engineer | Lee | Night |', '| Engineer | Lee Chen | Night |')
    edit(ours, 'index.md', '3. Close to 10 metres and hold for a visual check.',
         '3. Close to 10 metres and hold for a visual and radar check.')
    edit(ours, 'index.md', '## Docking procedure', '## Docking procedure (manual)')
    edit(ours, 'index.md', '- 20:00 Dinner and briefing', '- 20:00 Dinner and briefing\n- 22:00 Lights out')
    edit(ours, 'chapters/systems.md', 'Eight solar wings produce 120 kW in sunlight.',
         'Eight solar wings produce 120 kW in full sunlight, less when they are feathered for docking.')
    edit(ours, 'chapters/history.md', 'since 2033.', 'since 2033, longer than any station before it.')
    edit(ours, 'images/layout.svg', '>Quarters<', '>Crew quarters<')
    edit(ours, 'data/supplies.csv', 'oxygen,kg,310,120', 'oxygen,kg,300,100')
    write(ours, 'chapters/faq.md', '# FAQ\n\n**Can I bring a camera?** Yes, but no flash in the lab.\n')
    picture(ours / 'images/station.png', 'YOURS', '#9b2c2c')
    (ours / 'images/crew.png').rename(ours / 'images/team.png')
    edit(ours, 'index.md', '![The crew](images/crew.png)', '![The crew](images/team.png)')
    pack(ours, REPO / 'guide.mdz', 'Orbital Station Field Guide (2nd edition)')

    legacy_ours = work / 'legacy-ours'
    shutil.copytree(legacy, legacy_ours)
    edit(legacy_ours, 'index.md', 'This archive', 'Your version: this archive')
    pack(legacy_ours, REPO / 'legacy.mdz', 'Legacy notes')
    write(REPO, 'checklist.md', CHECKLIST
          .replace('- [ ] Weather go', '- [x] Weather go')
          .replace('Launch director: Patel.', 'Launch director: Patel (backup: Singh).'))
    git('add', '.')
    git('commit', '-qm', 'Second edition: manual docking, Lee Chen, FAQ')

    # ---- merge ------------------------------------------------------------
    merge = git('merge', 'crew-update', '--no-edit', check=False)
    shutil.rmtree(work)
    print(merge.stdout + merge.stderr)
    print(f'Demo ready, mid-merge: {REPO}')
    print('Open that folder in VS Code; conflicted files are under Merge Changes in Source Control.')


if __name__ == '__main__':
    main()
