# Celestial sphere, frozen at J2000.0

Live: https://rooster-ninja.github.io/simulations/celestial-sphere-j2000/

## What it shows

Both poles of the fixed J2000 axis, seen from outside the celestial sphere,
as two azimuthal-equidistant discs touching at 18h on the equator. The star
grid never moves; Earth's coastlines turn inside it. A plate-carrée map below
shows each star's geographic position (GP). From a GPS position the page
draws the observer's zenith and horizon, hides stars below the horizon, and
draws GP-to-observer lines.

The map has two sliders. The bottom one pans the view east or west: land
and every GP slide together while time stays frozen. The left one sets the
angle of the pole axis: 90° is the ordinary plate carrée with the north pole
along the top edge; lower values lay the axis over toward the viewer, so the
pole moves down the centre line and the land under the quasar and star GPs
is seen from another side (an oblique equidistant cylindrical projection,
centred on latitude 90° minus the angle on the pan meridian). A drop-down
lists the navigation stars and every other named star alphabetically.

"Geostationary" in the sky-layer bar holds Earth still on the discs and
turns the star grid, hour marks and GPs westward instead; it is a view
rotation by −(GHA Υ − 280.1941°), so nothing physical changes. The map has the
mirror-image toggle, "Earth moves, stars fixed": the pan meridian is offset
by the same angle, so every GP stays put on the map and the land slides
east as time steps.

The star card breaks the selected star's GP error into its sources,
including precession and nutation (each computed alone), names the largest
part, and explains when a star near a pole shows a long east–west red tail
on the flat map: there a degree of longitude is only 60 × cos(lat) nmi.

Under "Infrastructure" the map can shade global ship traffic density with a
straw-to-umber colour gradient (log scale), reprojected for any pan and
axis angle. Hovering open water shows how busy that cell is compared with
all other cells.

A CMB dipole layer joins the dipole's toward and away ends (antipodes)
along the great circle through the celestial pole, marks its midpoint as
the "dipole center axis" (RA 11h 11.8m, Dec +83.06°, 90° from both ends,
with its GP), and draws the dashed great circle that crosses the line there
at 90°: every point on it is 90° from both ends.

Every deviation of the real sky of a chosen date from the perfect frozen
grid is drawn as a red line, anchored at the J2000 position and pointing to
the deviated one, with its own magnifier. Deflection of the vertical is drawn
in blue with a separate magnifier.

## How it works

- Frame: J2000 mean equator and equinox. GHA Aries = 280.46061837° +
  360.98564736629° × D (UT1 days from JD 2451545.0); frozen at 12:00 TT,
  GHA 280.1941°. GP latitude = Dec, longitude = −GHA.
- Earth orientation: Rx(−tilt)·Rz(GHA); with errors on,
  Rx(−tilt)·(N·P)ᵀ·Rz(GHA + equation of the equinoxes).
- Refraction: Bennett's formula, R′ = cot(h + 7.31/(h + 4.4)), scaled by
  pressure/1010 hPa and 283/(273 + T °C).
- Deflection of the vertical: ξ, η from the slope of the EGM96 geoid on a
  15′ grid at the observer's position (or entered by hand).

## Errors used

Precession (IAU 2006 angles), nutation (main IAU 1980 terms), proper motion
and parallax (BSC5), annual aberration, diurnal aberration, refraction
(Bennett), deflection of the vertical (EGM96). Checked against ERFA (pyerfa):
pole offset 9.06′ on 2026-12-09 07:00 UTC; Vega's GP with all errors within
0.05′ of ERFA.

## Simplifications

Not yet included: polar motion and UT1−UTC (need IERS data), height-of-eye
dip, gravitational light deflection (under 0.01″ away from the Sun).
Nutation is truncated, so it is good to about 1″. The EGM96 15′ grid misses
local mountain effects on the vertical.

## Presets

Settings are kept in the browser's local storage. "Download presets" saves
them to a JSON file; "Load presets" reads one back.

## Data and sources

- `data/stars.json`: Yale Bright Star Catalogue, 5th ed. (Hoffleit &
  Warren 1991), stars to about V 5 plus the 58 navigation stars.
- `data/icrf3.json`: ICRF3 S/X catalogue, 4,536 sources, 303 defining
  (Charlot et al. 2020, A&A 644, A159).
- `data/land.json`: Natural Earth 1:50m land.
- `data/cons.json`: constellation lines from d3-celestial (Olaf Frohn).
- `data/dov.txt`: ξ/η from the EGM96 geoid (NIMA 1998), base64 int16 in
  0.01″, 721 × 1440 grid, 0.25° steps.
- `data/density.png`: global ship traffic density, IMF World Seaborne
  Trade Monitoring System analysis of hourly AIS positions, Jan 2015 to
  Feb 2021 (Cerdeiro, Komaromi, Liu and Saeed 2020), published by the World
  Bank as Global Shipping Traffic Density (CC BY 4.0). The 0.005° raster of
  all ship types is summed into 0.25° cells (1440 × 679, from 85.0° N to
  84.7° S) and stored as 8-bit levels: 0 = under 10⁶ positions, 1–255 =
  log10 of the count from 6.0 to 10.8.
- `scripts/prep.py`: builds the star file from the catalogue download.
- `scripts/density.py`: builds `data/density.png` from the World Bank
  `shipdensity_global.tif`.
