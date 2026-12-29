"""Read the two numbered rails in the July 2000 diagram. Run at repo root.
Dependencies: numpy, opencv-python, plus those of collect.py.
"""
import csv
from pathlib import Path
import cv2
import numpy as np
from collect import get

MAIL = 'offsite/letters072000/letter1/page.jpg'
BALL = [178, 508]
# To separate the six tracks, click near each bend and the end of the arrow.
FIRST = [133, 179, 231, 284, 336, 388]
SECOND = [364, 351, 323, 272, 216, 156]
THIRD = [379, 322, 266, 210, 151, 101]
FOURTH = [[227, 543], [254, 543], [308, 543], [373, 543], [373, 466], [374, 409]]
# Right rail, top to bottom, one through seven. Left rail starts 1.5 and steps by halves.
RIGHT = [[394,151], [394,209], [394,267], [393,323], [393,379], [393,436], [392,494]]
LEFT = [[132,151], [132,209], [132,266], [132,322], [132,379], [132,435], [132,492]]


def segment(ink, start, end):
    # Trim ends. Fit a line to the ink inside the manual corridor. Keep the
    # portion of each line remote from the cue ball where the paths separate.
    p, q = np.array(start), np.array(end)
    norm = np.linalg.norm(q-p)
    x = (q-p) / norm
    y = np.array([-x[1], x[0]])
    t = (ink-p) @ x
    d = (ink-p) @ y
    inside = (t > norm*.16) & (t < norm*.94)
    a = b = 0
    for r in (4, 2.8, 2, 1.5, 1.3):
        ok = inside & (abs(d-a*t-b) < r)
        assert ok.sum() > 20
        a, b = np.polyfit(t[ok], d[ok], 1)
    direction = x + y*a
    slope = direction[1] / direction[0]
    intercept = p + b*y
    return lambda u: intercept[1] + (u-intercept[0])*slope


def illustration():
    """An explanatory drawing, keeping just two examples and two scales."""
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 620" role="img" aria-labelledby="t d">',
           '<title id="t">The first and third rail add to five</title>',
           '<desc id="d">Aim through mark two and reach three. Aim through four and reach one. In both cases the first contact with the cushion is below the marker.</desc>',
           '<rect width="1040" height="620" fill="#fbf9f2"/>',
           '<g font-family="system-ui, sans-serif" fill="#173a36">',
           '<text x="38" y="44" font-weight="700" font-size="26">July 2000  /  The corner shot</text>',
           '<text x="38" y="74" font-size="18">Choose a target on I. Read the return on III.</text>']
    for offset, i in [(0,2), (513,4)]:
        svg.extend([f'<g transform="translate({offset},15)">',
            '<rect x="108" y="83" width="307" height="479" rx="9" fill="#e6dbbf"/>',
            '<rect x="148" y="94" width="229" height="455" fill="#145f57"/>',
            '<g font-size="17" font-weight="600" text-anchor="middle">'])
        for j in range(1,8):
            y = 95 + 56.84*j
            for x, u in [(132,88), (394,435)]:
                svg += [f'<path d="M{x},{y-5}l4,5 -4,5 -4,-5Z"/>',
                        f'<text x="{u}" y="{y+6}">{j}</text>']
        svg.append('</g>')
        y1, y3 = FIRST[i], THIRD[i]
        ya = y1+(y1-BALL[1])*(394-377)/(377-BALL[0])
        # Drawing follows the bends by eye. Values in the csv are fits to the ink.
        svg.append(f'<path d="M178,508 377,{y1} {SECOND[i]},94 148,{y3} {FOURTH[i][0]},{FOURTH[i][1]}" fill="none" stroke="#fff3be" stroke-width="3.7" stroke-linejoin="round"/>')
        for x,y in [(377,y1),(SECOND[i],94),(148,y3)]:
            svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff3be" stroke="#134640"/>')
        svg += ['<circle cx="178" cy="508" r="9" fill="white" stroke="#123e32" stroke-width="2"/>',
                f'<path d="M377,{y1} 394,{ya}M148,{y3}H132" stroke="#963c15" stroke-width="3" stroke-dasharray="3 2" fill="none"/>',
                f'<circle cx="394" cy="{95+i*56.84}" r="9" stroke="#963c15" stroke-width="2.8" fill="none"/>',
                f'<circle cx="132" cy="{95+(5-i)*56.84}" r="9" stroke="#963c15" stroke-width="2.8" fill="none"/>',
                '<g fill="#fff" text-anchor="middle" font-size="18" font-weight="650">',
                '<text x="360" y="127">I</text><text x="255" y="129">II</text>',
                '<text x="170" y="474">III</text><text x="270" y="533">IV</text></g>',
                f'<text x="261" y="591" font-size="20" font-weight="660" text-anchor="middle">Aim {i}   +   return {5-i}   =   5</text></g>']
    svg.append('</g></svg>')
    Path('figures/bank.svg').write_text('\n'.join(svg)+'\n')


def main():
    img = cv2.imread(str(get(MAIL)), 0)
    assert img.shape == (800, 507)
    ink = np.argwhere(img < 155)[:, ::-1]
    right = np.array(RIGHT)
    left = np.array(LEFT)
    u = right[:,0].mean()
    step, y0 = np.polyfit(np.tile(np.arange(1,8), 2), np.r_[right[:,1], left[:,1]], 1)
    print('Spacing, origin, right sampling x', step, y0, u)
    def idx(y):
        return (y-y0)/step
    target = Path('evidence/bank.csv')
    with target.open('w', newline='') as f:
        output = csv.writer(f, lineterminator='\n')
        output.writerow(['first_y','top_x','third_y','end_x','end_y','aim','first_cushion',
                         'third_cushion','third_extended','aim_plus_third','raw_sum'])
        for i, (a, b, c, d) in enumerate(zip(FIRST, SECOND, THIRD, FOURTH)):
            incoming = segment(ink, BALL, [377,a])
            leaving = segment(ink, [148,c], d)
            p, r, s, t = idx(incoming(u)), idx(incoming(377)), idx(leaving(148)), idx(leaving(132))
            estimates = [round(float(j),3) for j in [p, r, s, t, p+s, r+s]]
            print(i, estimates)
            output.writerow([a,b,c,*d,*estimates])
            assert round(p) == i and round(s) == 5-i


if __name__ == '__main__':
    main()
    illustration()
