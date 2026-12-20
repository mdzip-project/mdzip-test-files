"""Builds the TextBundle and TextPack samples in this folder.

    python imports/textbundle/make-textbundles.py

Needs Pillow (pip install pillow). Everything is made up. Running it again on
the same machine gives the same bytes; fonts differ between systems, so the
pictures may not match files.json elsewhere.

  Weekend Bread       plain note with one image
  Bear Features       Bear's own Markdown: tags, highlights, to-dos, wiki links
  Garden Plan         awkward file names, a PDF and a CSV attachment, a missing image
  Odd Names.textpack  TextPack only: entry names Windows can't create (? and :)

TextBundle format: https://textbundle.org/spec/
"""
import io
import time
import json
import shutil
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FIXED_TIME = (2026, 12, 20, 12, 0, 0)

INFO = {
    'version': 2,
    'type': 'net.daringfireball.markdown',
    'transient': False,
    'creatorIdentifier': 'org.mdzip.test-files',
}


def font(size):
    for name in ('arial.ttf', 'DejaVuSans.ttf', 'Helvetica.ttc'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def png(draw_fn, size=(480, 320), bg='#f4efe6'):
    img = Image.new('RGB', size, bg)
    draw_fn(ImageDraw.Draw(img), size)
    out = io.BytesIO()
    img.save(out, 'PNG', optimize=True)
    return out.getvalue()


def labelled(label, colour, shape='circle'):
    def draw(d, size):
        w, h = size
        box = (w * 0.3, h * 0.15, w * 0.7, h * 0.7)
        if shape == 'circle':
            d.ellipse(box, fill=colour)
        elif shape == 'rect':
            d.rounded_rectangle(box, radius=18, fill=colour)
        else:
            d.polygon([(w * 0.5, h * 0.12), (w * 0.72, h * 0.7), (w * 0.28, h * 0.7)], fill=colour)
        d.text((w / 2, h * 0.85), label, fill='#333333', font=font(26), anchor='mm')
    return png(draw)


def loaf():
    def draw(d, size):
        w, h = size
        d.rectangle((0, h * 0.72, w, h), fill='#8b6b4a')
        d.ellipse((w * 0.18, h * 0.28, w * 0.82, h * 0.8), fill='#c98b45')
        for x in (0.35, 0.5, 0.65):
            d.line((w * (x - 0.06), h * 0.42, w * (x + 0.06), h * 0.58), fill='#8a5525', width=6)
        d.text((w / 2, h * 0.12), 'Country loaf', fill='#333333', font=font(28), anchor='mm')
    return png(draw)


def schedule_pdf():
    page = Image.new('RGB', (850, 1100), 'white')
    d = ImageDraw.Draw(page)
    d.text((70, 70), 'Planting schedule', fill='black', font=font(40))
    rows = [('Peas', 'March'), ('Lettuce', 'April'), ('Tomatoes', 'May'), ('Garlic', 'October')]
    for i, (crop, month) in enumerate(rows):
        y = 170 + i * 60
        d.text((70, y), crop, fill='black', font=font(28))
        d.text((420, y), month, fill='black', font=font(28))
        d.line((70, y + 45, 780, y + 45), fill='#cccccc', width=2)
    out = io.BytesIO()
    when = time.gmtime(1797768000)  # 2026-12-20 12:00 UTC
    page.save(out, 'PDF', resolution=100, title='Planting schedule', creationDate=when, modDate=when)
    return out.getvalue()


BREAD = """# Weekend Bread

A simple country loaf. Start on Friday evening, bake on Saturday morning.

![The finished loaf](assets/loaf.png)

## Ingredients

- 500 g bread flour
- 350 g water
- 10 g salt
- 100 g active starter

## Method

1. Mix the flour and water and leave for **30 minutes**.
2. Add the starter and salt, and fold every half hour for *two hours*.
3. Shape, cover, and leave in the fridge overnight.
4. Bake at 250 °C: 20 minutes covered, 25 minutes uncovered.

> Let it cool for an hour before cutting.

More ideas at [the bakers' forum](https://example.com/bread).
"""

FEATURES = """# Bear Features

#test-files #bear/markdown #multi word tag#

This note uses Markdown that Bear understands but plain Markdown apps may not. After converting, check what each line turned into.

## Highlights and strikethrough

This is ==highlighted== text, this is ~~struck through~~, and this is *italic*, **bold** and `code`.

## To-do list

- [ ] Buy flour
- [x] Feed the starter
- [ ] Book the oven
  - [ ] Nested to-do

## Links

- A wiki link to another note: [[Weekend Bread]]
- A wiki link to a heading: [[Weekend Bread/Method]]
- A normal link: [MDZip](https://mdzip.org)

## Table

| Day | Task | Done |
|---|---|:---:|
| Friday | Mix | ✓ |
| Saturday | Bake | |

## Code

```python
def proof(hours):
    return hours >= 12
```

## Footnote

Bread needs time.[^1]

[^1]: About 16 hours from mixing to baking.

---

Line with a hard break\\
continues here.
"""

GARDEN = """# Garden Plan

Plans for the three raised beds this year.

## Layout

![Bed layout](assets/bed%20layout%20(1).png)

The second picture has an accent and an en dash in its name:

![Seed packet](<assets/seed packet – café.png>)

And one with an emoji:

![Sprouts](assets/%F0%9F%8C%B1%20sprouts.png)

## Attachments

- [Planting schedule (PDF)](assets/planting%20schedule.pdf)
- [Seed list (CSV)](assets/seeds.csv)

## Missing picture

This image is not in the bundle, so converting should warn about it:

![Compost bin](assets/compost.png)
"""

ODD = """# Odd Names

The pictures in this TextPack have names that Windows can't use for files: one with a question mark, one with a colon.

![What?](assets/what%3F%20(1).png)

![Ratio](assets/ratio%201%3A2.png)

Converting should keep both pictures and their links working, renaming them if needed.
"""

SEEDS = 'crop,variety,packets\nPeas,Kelvedon Wonder,2\nLettuce,Little Gem,1\nTomato,Gardener\'s Delight,1\n'

BUNDLES = {
    'Weekend Bread': (BREAD, {'loaf.png': loaf()}),
    'Bear Features': (FEATURES, {}),
    'Garden Plan': (GARDEN, {
        'bed layout (1).png': labelled('Three beds', '#6b9a4b', 'rect'),
        'seed packet – café.png': labelled('Seed packet', '#d4a017', 'rect'),
        '🌱 sprouts.png': labelled('Sprouts', '#3f8f3f', 'triangle'),
        'planting schedule.pdf': schedule_pdf(),
        'seeds.csv': SEEDS.encode('utf-8'),
    }),
}
PACK_ONLY = {
    'Odd Names': (ODD, {
        'what? (1).png': labelled('What?', '#7b6bb0'),
        'ratio 1:2.png': labelled('1:2', '#b06b6b', 'rect'),
    }),
}


def bundle_files(text, assets):
    files = {'info.json': (json.dumps(INFO, indent=2) + '\n').encode('utf-8'),
             'text.md': text.encode('utf-8')}
    files.update({f'assets/{name}': data for name, data in assets.items()})
    return files


def write_pack(path, name, files):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for rel, data in files.items():
            info = zipfile.ZipInfo(f'{name}.textbundle/{rel}', FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.flag_bits |= 0x800  # UTF-8 names
            z.writestr(info, data)


def main():
    for name, (text, assets) in BUNDLES.items():
        files = bundle_files(text, assets)
        folder = HERE / f'{name}.textbundle'
        if folder.exists():
            shutil.rmtree(folder)
        for rel, data in files.items():
            target = folder / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        write_pack(HERE / f'{name}.textpack', name, files)
        print(f'{name}.textbundle and .textpack')
    for name, (text, assets) in PACK_ONLY.items():
        write_pack(HERE / f'{name}.textpack', name, bundle_files(text, assets))
        print(f'{name}.textpack')


if __name__ == '__main__':
    main()
