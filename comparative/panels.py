"""Compare the pictures in signs.md. Python 3.10+, OpenCV and NumPy.

    python3 -B comparative/panels.py .research

OpenCV 5.1.0 was used for the published figures. Estimates and keypoint
counts can vary with version. All coordinates are from upper left.
"""

import argparse
from hashlib import sha256
from pathlib import Path

import cv2
import numpy as np

from worksheet import INDEX, local, read_tsv

EXPECTED = {
    "111.4": "3312dc049bd43d8ab07eb0d0926394dd08bb065d8a8cbfcbf62af52e0d332531",
    "115.2": "fbe4b6fa60f8c5114355dc7189466b20b103a264d722ff5f9a526600b96929f7",
    "125.2": "684d9f611f589a45b91b9b6af1320c3a420c1e51ab49ce04c7bae00fffe734ff",
    "121.4": "bbf28dd0efaa6f8255d62c764a0c8415fdc7299000e1f7e318cb78261fabe47d",
    "125.3": "7a1c41b6ef6cc7da70a3410c00fce3bd3b43e994807251f4d85b457c26383de4",
    "125.4": "fac1680de6d5dfeb87f989c8a5285be8445be798470e5a2bd8fdbdf189d49171",
}

# Pixel boxes on the earlier image, right and bottom exclusive.
REGIONS = {
    "111.4": {
        "date": (442, 44, 619, 108), "seal": (399, 113, 678, 356),
        "red face": (55, 202, 240, 292), "FOUR": (748, 506, 996, 646),
        "caption": (166, 723, 929, 797),
    },
    "121.4": {
        "globe": (57, 103, 641, 555), "panel": (42, 10, 647, 646),
        "top left": (74, 18, 142, 95), "lower right": (539, 525, 605, 620),
    },
}


def read(folder):
    links = {r['entry'] + '.' + r['part']: r['link'] for r in read_tsv(INDEX)}
    result = {}
    sift = cv2.SIFT_create()
    for key, expected in EXPECTED.items():
        file = local(folder, links[key])
        if sha256(file.read_bytes()).hexdigest() != expected:
            raise ValueError("Wrong file for " + key)
        im = cv2.imread(str(file), cv2.IMREAD_GRAYSCALE)
        pts, descriptors = sift.detectAndCompute(im, None)
        result[key] = im, np.float32([p.pt for p in pts]), descriptors
    return result


def best(a, b):
    pairs = cv2.BFMatcher().knnMatch(a, b, k=2)
    return {(m.queryIdx, m.trainIdx) for m, n in pairs if m.distance < .75 * n.distance}


def estimate(data, older, newer):
    cv2.setRNGSeed(0)
    a, x, src = data[older]
    b, y, dst = data[newer]
    mutual = sorted(best(src, dst) & {(i, j) for j, i in best(dst, src)})
    s, t = np.int32(mutual).T
    pose, _ = cv2.estimateAffinePartial2D(x[s], y[t], ransacReprojThreshold=2.0)
    predicted = x[s] @ pose[:, :2].T + pose[:, 2]
    distances = np.linalg.norm(predicted - y[t], axis=1)
    print(older, "to", newer, len(mutual), "within 2 px", sum(distances <= 2),
          "median error", round(float(np.median(distances)), 4))
    print("  estimated transform", pose.round(5).tolist())
    if sum(distances <= 2) < len(mutual) / 2:
        print("  fewer than half agree, skipping local comparisons")
        return
    registered = cv2.warpAffine(b, pose, a.shape[::-1],
                                flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    for name, (x0, y0, x1, y1) in REGIONS[older].items():
        u = a[y0:y1, x0:x1]
        v = registered[y0:y1, x0:x1]
        print(" ", name, round(float(np.corrcoef(u.ravel(), v.ravel())[0, 1]), 4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    print(cv2.__version__, np.__version__)
    cv2.setNumThreads(1)
    images = read(parser.parse_args().folder)
    for old, new in [('111.4', '115.2'), ('111.4', '125.2'),
                     ('121.4', '125.3'), ('121.4', '125.4')]:
        estimate(images, old, new)
