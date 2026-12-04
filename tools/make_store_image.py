"""store.png for the Voice assistant plus plugin, without the bench (it needs a compiler this machine lacks).

    python tools/make_store_image.py <tessera-plugins checkout> <tessera checkout>

It borrows the frame, the shadows, the mark and the words of tessera-plugins' tools/store_image.py, so the picture
looks like every other plugin's, and draws the three pages itself: the assistant's tile as the firmware lays it out (its icon, what it
does, what it heard or answered) beside a radio tile that plays on, in the screen's own fonts (Roboto, the icons).
"""
import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'tools'))
os.environ['TESSERA_TREE'] = str(Path(sys.argv[2]).resolve())
import store_image as si  # noqa: E402

LIGHT = {'ground': (232, 232, 230), 'card': (255, 255, 255), 'ink': (17, 17, 17), 'muted': (110, 114, 122),
         'accent': si.MARK['blue'], 'bar': (232, 232, 230)}
DARK = {'ground': (0, 0, 0), 'card': (30, 30, 32), 'ink': (240, 240, 240), 'muted': (150, 154, 160),
        'accent': (40, 170, 235), 'bar': (0, 0, 0)}


def icon(code, size):
    face = ImageFont.truetype(str(Path(sys.argv[2]).resolve() / 'fonts' / 'materialdesignicons-webfont.ttf'), size)
    return chr(code), face


def assist(draw, box, look, status, detail, code, tone, scale):
    """The tile: the icon, the status in the largest font that fits, the detail under it."""
    x0, y0, x1, y1 = box
    glyph, face = icon(code, round(96 * scale))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    draw.text((cx, cy - 70 * scale), glyph, font=face, fill=look[tone], anchor='mm')
    draw.text((cx, cy + 20 * scale), status, font=si.font(500, round(44 * scale)), fill=look['ink'], anchor='mm')
    if detail:
        draw.text((cx, cy + 72 * scale), detail, font=si.font(400, round(28 * scale)), fill=look['muted'], anchor='mm')


def radio(draw, box, look, scale):
    x0, y0, x1, y1 = box
    pad = round(26 * scale)
    draw.text((x0 + pad, y0 + pad), 'NDR 2', font=si.font(500, round(46 * scale)), fill=look['ink'], anchor='lt')
    draw.text((x0 + pad, y0 + pad + 62 * scale), 'Playing  ·  50 %', font=si.font(400, round(28 * scale)),
              fill=look['muted'], anchor='lt')


def page(size, look, tiles, clock='08:33', date='Wed 2 Dec'):
    w, h = size
    img = Image.new('RGB', size, look['ground'])
    draw = ImageDraw.Draw(img)
    bar = round(h * 0.085)
    si.mark(draw, round(bar * 0.35), round(bar * 0.25), round(bar * 0.5))
    draw.text((w / 2, bar / 2), clock, font=si.font(500, round(bar * 0.42)), fill=look['ink'], anchor='mm')
    draw.text((w - bar * 0.35, bar / 2), date, font=si.font(400, round(bar * 0.3)), fill=look['muted'], anchor='rm')
    gap = round(w * 0.012)
    for (fx0, fy0, fx1, fy1), draw_tile in tiles:
        box = (gap + fx0 * (w - 2 * gap), bar + gap + fy0 * (h - bar - 2 * gap),
               fx1 * (w - 2 * gap) + (gap if fx1 < 1 else gap), bar + fy1 * (h - bar - 2 * gap) + (gap if fy1 < 1 else gap))
        box = (box[0], box[1], box[2] - (gap if fx1 < 1 else 0), box[3] - (gap if fy1 < 1 else 0))
        draw.rounded_rectangle(box, round(gap * 1.6), fill=look['card'])
        draw_tile(draw, box)
    return img


ROBOT, MIC = 0xF06A9, 0xF036C


def main():
    large = page((2560, 1600), LIGHT, [
        ((0, 0, 0.5, 1), lambda d, b: assist(d, b, LIGHT, 'Listening…', 'Play NDR 2', MIC, 'accent', 2.6)),
        ((0.5, 0, 1, 0.5), lambda d, b: radio(d, b, LIGHT, 2.6)),
        ((0.5, 0.5, 1, 1), lambda d, b: assist(d, b, LIGHT, 'Say “Hey Womo”', '', ROBOT, 'muted', 1.8)),
    ])
    small = page((960, 960), DARK, [
        ((0, 0, 1, 1), lambda d, b: assist(d, b, DARK, 'Say “Hey Jarvis”', 'Music plays on after the answer', ROBOT,
                                          'muted', 1.4)),
    ])
    tiny = page((640, 480), LIGHT, [
        ((0, 0, 1, 1), lambda d, b: assist(d, b, LIGHT, 'Okay Nabu', '', ROBOT, 'muted', 0.9)),
    ])
    app = json.loads((HERE / 'translations' / 'en.json').read_text(encoding='utf-8'))['app']
    image = si.picture(large, small, tiny, None, None, app['name'], app['summary'])
    print('store.png', si.save(image, HERE / 'store.png'), 'bytes')


if __name__ == '__main__':
    main()
