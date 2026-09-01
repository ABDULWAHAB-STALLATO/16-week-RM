# Day 51 — Astronomy Basics: The Language of the Sky

> Every astronomy library you will use tomorrow is just a set of functions whose
> parameter names come straight from this vocabulary list. Learn the words,
> and the API stops being magic.

## Glossary

| Term | Meaning | Units | Notes |
|------|---------|-------|-------|
| **RA** (Right Ascension) | The sky's version of **longitude** — how far east a star sits, measured along the celestial equator from the vernal equinox. | Hours, `0h–24h` (`24h = 360°`, so `1h = 15°`) | Sky distances measure in *time* because the Earth turns once per 24h; a star 1h "apart" in RA crosses your meridian 1 hour later. |
| **Dec** (Declination) | The sky's version of **latitude** — how far a star sits north or south of the celestial equator. | Degrees, `-90°` (south celestial pole) to `+90°` (north celestial pole) | `0°` is exactly the celestial equator. |
| **Frame** | The *reference system* a coordinate is measured against. | — | **ICRS** is fixed to very distant quasars, so it barely moves and everyone shares it. **AltAz** is observer-relative (your horizon + your time), so it changes every second you're standing somewhere else. |
| **Epoch** | The *date* a frame's axes are pinned to. | Calendar year (e.g. `J2000.0`) | Precession slowly moves the equinox; `J2000.0` means "as measured at Jan 1.5, 2000". Most code just standardizes on J2000. |
| **AU** (Astronomical Unit) | Earth–Sun mean distance, ~150 million km. | `~1.496e8 km` | The natural ruler for the Solar System; planets rarely need anything bigger. |
| **Light-year** | Distance light travels in one year. | `~9.46e12 km` | Used for stars. |
| **Parsec (pc)** | ~3.26 light-years; the distance at which 1 AU subtends 1 arcsecond. | `~3.086e13 km` | The astronomer's measuring stick; `kpc`/`Mpc` for galaxy work. |
| **UTC** | Civil time kept in sync with Earth's rotation by inserting **leap seconds**. | — | Jumps by exactly 1s every so often — a landmine for date math. |
| **TAI** | Pure atomic time, no leap seconds, perfectly continuous. | — | Astronomers prefer this *inside* the math, then convert to UTC only for display. |

## Typing note

RA is an **angle** stored in **hours**; Dec is an **angle** stored in **degrees**.
Astronomers routinely mix both with radians, which is exactly where the
"forgot to convert degrees to radians" bug lives — the one you called out in
your own Day 19 trig notes. Tomorrow's `astropy.units` exists to make that class
of bug unrepresentable.

## RA/Dec on a sphere (ASCII)

```
                North Celestial Pole  (Dec = +90°)
                            *
                           /|\
                          / | \
                Dec=+60° /  |  \                            RA is the
                        o---+---o   <-- a "meridian"         angle swept
                        |   |   |       drawn on the sphere    AROUND the
                  ------+---+---+------  celestial equator      equator,
                        |   |   |       (Dec = 0°)              eastward,
                        |   |   |                                0h -> 24h
                        o---+---o
                       /    |    \
                      /     |     \
                           *
                South Celestial Pole  (Dec = -90°)
```

A star's location is **two angles**, exactly like a city's lat/long:

- **RA** = how far *around* the equator, counted eastward from the equinox, in
  **hours** (`0h–24h`). Think "longitude, but on a 24-hour clock".
- **Dec** = how far *up/down* from the equator, in **degrees** (`-90°…+90°`).
  Think "latitude, painted on the sky".

Example from the Astropy call you'll write tomorrow:

```
SkyCoord(ra=10.68*u.degree, dec=41.27*u.degree, frame="icrs")
         ^^^^^^^^^^^^^^^^   ^^^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^
         how far east       how far north        the frame
         "around" equator   of the equator
```

## ICRS vs AltAz — which one do I use?

| Frame | Fixed to | Does a star's coordinate change? |
|-------|----------|----------------------------------|
| **ICRS** | distant quasars (~unmoving) | No — shared by every observer on Earth. Use for catalogues and for "where is this object, ever". |
| **AltAz** (Altitude/Azimuth) | local horizon | Yes — every observer at every time gets a different value. Use for pointing telescopes. |

The job of `SkyCoord` tomorrow: you hand it **(RA, Dec, frame)** and it can
transform to any other frame or time for you. `AltAz` additionally needs your
`EarthLocation` (lat/lon) plus a `Time` to know where the sky stands right now.

## UTC vs TAI — why `datetime` isn't enough

- UTC = clock you read on your phone; corrected with **leap seconds** to keep
  the Sun overhead at noon. It is *not* a smooth timeline.
- TAI = pure atomic seconds; perfectly continuous, never adjusted.
- Subtract two UTC timestamps across a leap second and `datetime` silently
  smiles at you with the wrong answer.

Astronomy demands smooth, well-defined time, so libraries keep an internal
atomic time (TAI / ET / JD) and treat UTC as *display formatting*. That is the
whole reason tomorrow's box is `astropy.time.Time` with an explicit `scale=`
parameter instead of a plain `datetime`.

## Distance units at a glance

```
     1 AU      ~ 1.496e8 km      solar-system ruler   (Earth-Sun)
     1 ly      ~ 9.46e12 km      stellar ruler
     1 pc      ~ 3.26 ly         professional ruler
     1 kpc     ~ 1000 pc         galaxy ruler
     1 Mpc     ~ 1e6 pc          cosmology ruler
```

## Programming payoff (what to remember tonight)

1. `ra=` takes **hours or degrees** — always say which (`u.hourangle` vs `u.degree`).
2. `dec=` takes **degrees**.
3. `frame="icrs"` is the safe default; `frame="altaz"` needs a location + time.
4. Time is not `datetime` — it carries a scale (`utc`, `tai`, …).
5. Distances come as *numbers with units* (`u.AU`, `u.km`, `u.lightyear`) so a
   unit mix-up can never silently corrupt a calculation.

These literally are the parameter names and constants you'll type into Astropy
tomorrow.