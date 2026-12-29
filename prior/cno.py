"""Compare the seventeen circle centers in May 1990's 1600 box.

Run with Python 3 and NumPy. Measurements are in the table below. No
image downloads are needed. See early-notes.md for links and attribution.

The first pair is in the upper-left-origin coordinate system of a rendering
of Leopoldina AHL 63 (2014) PDF p. 134, printed p. 132, Fig. 5. Render the
rectangle x = 54..431, y = 54..405 pt at 1.91 pixels per PDF point.
The second pair is in the same orientation on the newspaper GIF, crop
x = 281..458, y = 1141..1314 inclusive, enlarged to 1330 pixels wide.
These are estimates by eye. The affine least squares fit allows independent
changes of scale, translation and shear. Errors are in original GIF pixels.
"""

import numpy as np

# Label from the published figure, PDF crop x y, newspaper crop x y.
CENTERS = [
    ("14O",  163, 119,  147,   77),
    ("13C",  188, 165,  204,  190),
    ("14N",  315, 162,  508,  184),
    ("17O",  449, 160,  833,  177),
    ("13N",  139, 257,   80,  403),
    ("15O",  363, 257,  625,  406),
    ("17F",  495, 256,  946,  403),
    ("18Ne", 541, 217, 1054,  308),
    ("18F",  591, 249, 1188,  395),
    ("12C",  188, 354,  204,  634),
    ("15N",  316, 357,  502,  634),
    ("16O",  451, 352,  837,  625),
    ("18O",  523, 445, 1015,  831),
    ("19Ne", 606, 443, 1208,  827),
    ("19F",  433, 517,  789,  997),
    ("20Na", 584, 515, 1161,  989),
    ("20Ne", 526, 598, 1021, 1180),
]


def main():
    xy = np.array([row[1:] for row in CENTERS], dtype=float)
    source = np.column_stack((xy[:, :2] / 1.91 + 54, np.ones(len(xy))))
    ad = xy[:, 2:] * (178 / 1330) + [281, 1141]
    transform = np.linalg.lstsq(source, ad, rcond=None)[0]
    errors = np.linalg.norm(ad - source @ transform, axis=1)
    holdout = []
    print("[x y 1] @ matrix gives GIF coordinates")
    print(transform)
    print("Label   PDF x  PDF y  GIF x   GIF y    fit   omit")
    for i, (label, *_) in enumerate(CENTERS):
        keep = np.arange(len(xy)) != i
        partial = np.linalg.lstsq(source[keep], ad[keep], rcond=None)[0]
        holdout.append(np.linalg.norm(ad[i] - source[i] @ partial))
        print(f"{label:>5} {source[i,0]:7.2f}{source[i,1]:7.2f}"
              f"{ad[i,0]:7.1f}{ad[i,1]:8.1f}{errors[i]:7.2f}{holdout[-1]:7.2f}")
    for description, series in [("All points", errors), ("Leave one out", holdout)]:
        rms = np.sqrt(np.mean(np.square(series)))
        print(f"{description}   RMS {rms:.3f}   max {max(series):.3f} pixels")


if __name__ == "__main__":
    main()
