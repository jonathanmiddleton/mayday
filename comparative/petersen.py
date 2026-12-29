"""Test the attribution of the June 2025 diagram against the source SVG.

Requires Pillow and NumPy. Usage, input URLs and interpretation in petersen.md.
Pass the SVG first, then Mayday sheet 8. No rendering or font files required.
"""
import hashlib
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image


def load_source(path):
    """Read the centers, the two arc definitions, and the visible labels."""
    source = ET.parse(path)
    layer = source.find(".//*[@id='layer1']")
    centers, labels = [], []
    for g in layer.findall("{*}g") + [layer]:
        for dot in g.findall("{*}circle"):
            pos = np.array([float(dot.get(k)) for k in ("cx", "cy")])
            if g != layer:
                pos = transform(g, pos)
            centers.append(pos)
            labels.append("R" if "#800000" in dot.get("style") else "B")
    centers = np.array(centers)
    for t in layer.findall(".//{*}tspan"):
        baseline = np.array([float(t.get(a)) for a in ("x", "y")])
        i = np.linalg.norm(centers - baseline, axis=1).argmin()
        labels[i] += t.text
    assert len(centers) == 12 and sorted(labels) == sorted(c + s for c in "BR" for s in ("1", "2", "3", "4", "5", ""))
    return centers, labels, source


def transform(node, pts):
    code = node.get("transform")
    values = [float(x) for x in re.search(r"\((.+)\)", code).group(1).split(",")]
    if code.startswith("translate"):
        return pts + values
    assert code.startswith("matrix")
    return pts @ np.array(values[:4]).reshape(2, 2) + values[4:]


def locate(rgb):
    """Find disk centers in the entire plot from dark rims against white."""
    # Pixel coordinates are counted from 0. The legend starts below row 600.
    darkness = (255. - rgb[:600].mean(axis=2)) / 255.
    y, x = np.mgrid[-12:13, -12:13]
    r = np.hypot(y, x)
    inside = (7.4 <= r) & (r <= 9.45)
    outside = (10.0 <= r) & (r <= 12.0)
    kernel = inside / inside.sum() - outside / outside.sum()
    ifft = np.fft.irfft2
    freq = np.fft.rfft2(kernel, s=darkness.shape, axes=(0, 1))
    response = ifft(freq * np.fft.rfft2(darkness), s=darkness.shape, axes=(0, 1))
    response = np.roll(response, (-12, -12), axis=(0, 1))
    peaks = []
    for _ in range(13):
        y, x = np.unravel_index(np.argmax(response), response.shape)
        peaks.append((response[y, x], x, y))
        response[y-15:y+16, x-15:x+16] = -1.
    print("Weakest accepted and next ring score", round(float(peaks[11][0]), 3),
          round(float(peaks[12][0]), 3))
    return np.array([p[1:] for p in peaks[:12]])


def extremes(c):
    return [c[:, 0].argmin(), c[:, 0].argmax(), c[:, 1].argmin(), c[:, 1].argmax()]


def curve_tests(xml, project, rgb):
    # Sample equal increments on each curve in its native coordinates.
    # The dashes are defined BEFORE the nonuniform SVG transform.
    ns = "{http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd}"
    for name in ["path6063-5", "path6063"]:
        obj = xml.find(f".//*[@id='{name}']")
        cx, cy, rx, ry, a, b = (float(obj.get(ns + key))
                                for key in ("cx", "cy", "rx", "ry", "start", "end"))
        angles = np.linspace(a, b, 20001)
        local = np.column_stack((cx + rx * np.cos(angles), cy + ry * np.sin(angles)))
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(local, axis=0), axis=1))]
        path = project(transform(obj, local))
        # Leave out 10% of the curve at each end and avoid the two axes.
        xs, ys = path.T
        middle = (s > .10*s[-1]) & (s < .90*s[-1])
        away = (abs(xs - 317) > 5) & (abs(ys - 310) > 5)
        keep = middle & away

        def density(shift):
            x, y = np.rint(path + [0, shift]).astype(int).T
            return 255 - rgb[y, x].mean(axis=1)

        dark = density(0)
        dash = re.search(r"stroke-dasharray:([^;]+)", obj.get("style"))[1]
        on = np.ones(len(s), dtype=bool)
        if dash != "none":
            lengths = [float(x) for x in dash.split(",")]
            on = (s % sum(lengths)) < lengths[0]
            print("Dotted arc, mean darkness in predicted gaps", round(float(dark[keep & ~on].mean()), 1))
        else:
            print("Continuous arc")
        print("Mean darkness on ink, and 5 px above and below",
              [round(float(density(k)[keep & on].mean()), 1) for k in (0, -5, 5)])



def run(svg, jpg):
    for path, expected in [(svg, "14520eadc2b59866ec9b26b1fcb953ef6aeafc6431be10c1ee8719f21a5bc3f8"),
                           (jpg, "3ed970a2bc9b841f7bda894bab03f80e94acbcb1f11c8d8d1ccd9b32ecc79f64")]:
        if hashlib.sha256(Path(path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Different file at {path}")
    source, labels, xml = load_source(svg)
    rgb = np.array(Image.open(jpg).convert("RGB"), dtype=float)
    assert rgb.shape == (837, 645, 3)
    target = locate(rgb)
    # Isotropic scale, translation in x and y, axes unrotated.
    fit = extremes(source)
    a, b = source[fit], target[extremes(target)]
    da, db = a - a.mean(axis=0), b - b.mean(axis=0)
    scale = (da * db).sum() / (da * da).sum()
    shift = b.mean(axis=0) - scale * a.mean(axis=0)

    def project(xy):
        return scale * xy + shift

    print("Scale and translation", round(float(scale), 6), shift.round(3))
    pred = project(source)
    index = np.linalg.norm(pred[:, None] - target[None], axis=2).argmin(axis=1)
    assert len(set(index)) == len(pred)
    error = np.linalg.norm(pred - target[index], axis=1)
    print("sample  SVG     predicted      observed    pixel error")
    for i, j in enumerate(index):
        x, y = target[j]
        box = rgb[y-7:y+8, x-7:x+8]
        red = box[:, :, 0].mean() > box[:, :, 2].mean()
        assert red == labels[i].startswith("R")
        print("fit   " if i in fit else "check ", labels[i].ljust(5),
              "%6.1f %6.1f   %4d %4d       %.2f" % (*pred[i], x, y, error[i]))
    print("Largest error on eight checks", round(float(np.delete(error, fit).max()), 3))
    curve_tests(xml, project, rgb)


if __name__ == "__main__":
    run(*sys.argv[1:])
