# Widen thermal-relief gaps around GND pads in EasyEDA Gerbers.
# Only adds clear-polarity regions in the copper-pour clearance block,
# so it can remove copper but never add any.
import json
import math
import sys

PROJECT = sys.argv[1]
GERBER_DIR = sys.argv[2]
GAP = 0.5      # mm, new clearance between pad and pour
SPOKE = 0.4    # mm, new spoke width
MIL10 = 0.254  # EasyEDA unit in mm
SCALE = 100000  # Gerber 4.5 format

data = json.load(open(PROJECT))
ox = float(data['head']['x'])
oy = float(data['head']['y'])

pads = []
for shape in data['shape']:
    for part in shape.split('#@$'):
        if not part.startswith('PAD~'):
            continue
        f = part.split('~')
        if f[7] != 'GND':
            continue
        kind = f[1]
        x = (float(f[2]) - ox) * MIL10
        y = -(float(f[3]) - oy) * MIL10
        w = float(f[4]) * MIL10
        h = float(f[5]) * MIL10
        rot = float(f[11] or 0) % 180
        if abs(rot - 90) < 1:
            w, h = h, w
        layer = f[6]
        pads.append((kind, x, y, w, h, layer, f[8]))


def coord(v):
    return str(int(round(v * SCALE)))


def region(points):
    out = ['G36*']
    first = True
    for px, py in points:
        out.append('X%sY%s%s*' % (coord(px), coord(py), 'D02' if first else 'D01'))
        if first:
            out.append('G01*')
        first = False
    px, py = points[0]
    out.append('X%sY%sD01*' % (coord(px), coord(py)))
    out.append('G37*')
    return out


def quadrants_circle(cx, cy, r):
    s = SPOKE / 2
    out = []
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        a0 = math.asin(s / r)
        a1 = math.pi / 2 - a0
        pts = [(cx + sx * s, cy + sy * s)]
        steps = 24
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            pts.append((cx + sx * r * math.cos(a), cy + sy * r * math.sin(a)))
        out.append(pts)
    return out


def quadrants_rect(cx, cy, hx, hy):
    s = SPOKE / 2
    out = []
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        out.append([(cx + sx * s, cy + sy * s), (cx + sx * hx, cy + sy * s),
                    (cx + sx * hx, cy + sy * hy), (cx + sx * s, cy + sy * hy)])
    return out


blocks = {'top': [], 'bottom': []}
for kind, x, y, w, h, layer, num in pads:
    if kind == 'ELLIPSE':
        polys = quadrants_circle(x, y, w / 2 + GAP)
    else:
        polys = quadrants_rect(x, y, w / 2 + GAP, h / 2 + GAP)
    lines = ['G04 Thermal relief: pad %s at %.3f,%.3f*' % (num, x, y)]
    for p in polys:
        lines += region(p)
    blocks['top'] += lines
    if layer == '11':
        blocks['bottom'] += lines

for name, side in (('Gerber_TopLayer.GTL', 'top'), ('Gerber_BottomLayer.GBL', 'bottom')):
    path = GERBER_DIR + '/' + name
    lines = open(path).read().split('\n')
    idx = [i for i, l in enumerate(lines) if l.strip() == '%LPD*%'][-1]
    lines[idx:idx] = ['G04 Wider thermal relief: gap %.2f mm, spokes %.2f mm*' % (GAP, SPOKE)] + blocks[side]
    open(path, 'w').write('\n'.join(lines))
    print(name, 'pads', sum(1 for l in blocks[side] if l.startswith('G04 Thermal')))
