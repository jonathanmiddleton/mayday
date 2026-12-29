"""Test the sight as a claim about the 1990 appointment. See ascension.md.

Without options use only the standard library and the 1992 Nautical Almanac
position for all dates. With --skyfield use HIP 45238, DE421 and UTC instead.
No network access, file changes or navigation data downloads.
"""
import argparse
from datetime import date
from math import acos, asin, cos, degrees, radians, sin

DATES = (date(1990, 5, 24), date(1992, 5, 28), date(1992, 5, 1), date(1992, 6, 25))
SITES = (("island", -7 - 57/60, -14 - 22/60), ("decimal", -7.57, -14.22))
TARGET = 27 + 46.3/60
CLOCK = 15*60 + 17
# UTC assumptions: literal, one hour west, four, five, seven hours west.
PRINT = tuple(CLOCK // 60 + x for x in (0, 1, 4, 5, 7))
SAMPLES = tuple(60*h + CLOCK % 60 for h in range(24))


def clock(minutes):
    h, m = divmod(round(minutes), 60)
    return f"{h:02d}:{m:02d}"


def quick(day, lat, lon):
    """USNO approximate GMST at 0 UT, no equation of equinoxes, UTC as UT1."""
    d0 = (day - date(2000, 1, 1)).days - 0.5
    gmst = (6.697375 + 0.065709824279*d0) % 24
    sha, dec = 221 + 43.1/60, radians(-69 - 41.5/60)
    a, b = sin(radians(lat))*sin(dec), cos(radians(lat))*cos(dec)
    start = gmst*15 + sha + lon
    speed = 15*1.0027379 / 60
    alt = [degrees(asin(a + b*cos(radians(start + speed*m)))) for m in SAMPLES]
    ha = degrees(acos((sin(radians(TARGET)) - a) / b))
    hits = sorted(((angle - start) % 360)/speed for angle in (-ha, ha))
    return alt, [clock(m) for m in hits]


def with_planets():
    from pathlib import Path

    import numpy as np
    import skyfield_data
    from skyfield.api import Star, load, load_file, wgs84

    ts = load.timescale(builtin=True)
    planets = load_file(str(Path(skyfield_data.__file__).parent / "data" / "de421.bsp"))
    star = Star(ra_hours=(9, 13, 11.97746), dec_degrees=(-69, 43, 1.9473),
                ra_mas_per_year=-156.47, dec_mas_per_year=108.95,
                radial_km_per_s=-5.10, parallax_mas=28.82)

    def compute(day, lat, lon):
        t = ts.utc(day.year, day.month, day.day, 0, np.arange(1441))
        here = (planets["earth"] + wgs84.latlon(lat, lon, 50*.3048)).at(t)
        heights = here.observe(star).apparent().altaz()[0].degrees
        sun = here.observe(planets["sun"]).apparent().altaz()[0].degrees
        hits = []
        for i in np.where(np.diff(np.sign(heights - TARGET)))[0]:
            fraction = (TARGET - heights[i]) / (heights[i+1] - heights[i])
            light = sun[i] + fraction*(sun[i+1] - sun[i])
            hits.append(f"{clock(i+fraction)} (Sun {light:+.1f}°)")
        return [heights[m] for m in SAMPLES], hits

    return compute


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--skyfield", action="store_true")
    full = args.parse_args().skyfield
    method = with_planets() if full else quick
    print("Date       Site   ", *(f"{clock(SAMPLES[h]):>7}" for h in PRINT), "at 27°46.3′ / closest :17 UTC")
    for tag, lat, lon in SITES:
        for day in DATES:
            observed, times = method(day, lat, lon)
            best = min(range(24), key=lambda h: abs(observed[h] - TARGET))
            print(day, f"{tag:7}", *(f"{observed[h]:7.3f}" for h in PRINT), *times,
                  "/", clock(SAMPLES[best]), f"{60*(observed[best]-TARGET):+.2f}′")
            if day == DATES[0] and max(observed[h] for h in PRINT) >= TARGET:
                raise ValueError("Check the 1990 appointment against the source table")
            if full:
                simple, _ = quick(day, lat, lon)
                if max(abs(a-b) for a, b in zip(observed, simple)) > .05:
                    raise ValueError("Check the approximation or ephemeris")


if __name__ == "__main__":
    main()
