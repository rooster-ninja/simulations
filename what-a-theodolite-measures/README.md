# What does a theodolite actually measure?

**Page:** https://rooster-ninja.github.io/simulations/what-a-theodolite-measures/

Three theodolites sight one another. The light between them makes one flat
triangle of 180°. Each instrument is levelled to its own plumb line, and the
lean of each plumb line can be set on its own.

## What it shows

- **Animation.** Each disc tips square to its own plumb line, then its
  telescope swings between the other two stations. The light angle (60°) is
  laid on the disc in orange and the extra from the lean in purple, with a dial
  showing the working disc face on. The animation starts when the
  figure scrolls into view; drag the figure or use the slider to turn it.
- **Horizontals referenced to the light triangle.** A level circle reads the
  light triangle's corner as projected onto that station's level disc. The
  light triangle is the only thing the three stations share.
- **ε/3 is an assumption.** A live table compares each corner's true extra with
  the equal third, and the true leans with the single lean ε/3 implies.
- **How surveyors reduce to a flat triangle.** French (tilted circle, zenith
  distances) and US (level circle, computed excess, Legendre) procedures, and
  the difference between the chord triangle and Legendre's triangle, with
  Delambre's triangle 90.
- **Reading gravity, assuming a sphere.** What the instrument reads against
  what the surveyor supplies.

Delambre's triangles, vertex by vertex, will follow in a separate simulation.

## How it works

- The light triangle is equilateral and fixed. A disc's normal is the station's
  plumb line, leaned by λ in the vertical plane through the triangle's centre.
- Sight lines are projected onto the disc; the reading is the angle between the
  projections. Check: tan(r/2) = tan(30°) / cos λ.
- "× scale" divides the lean by s / (√3 R), s = 100 km, R = 6,371 km (0.52°).

## Errors used

None in the figure: the leans are set by the reader and are not data. The
error-budget panel gives real sizes: US Survey probable error of a direction
one-third of a second (1σ = 0.49″), so ± 1.21″ on a sum of three angles.

## Simplifications

No refraction, unequal station heights, sideways leans or unequal sides. The
page finds no value for any curvature.

## Sources

- P. Méchain and J. B. J. Delambre, *Base du système métrique décimal*, Tome I
  (1806), pp. 112, 138, 536
- C. A. Schott, *The Eastern Oblique Arc of the United States*, USC&GS Special
  Publication No. 7 (1902), pp. 25, 26, 327
- H. Moritz, [Geodetic Reference System 1980](https://iag.dgfi.tum.de/media/archives/HB2000/part4/grs80_corr.htm)

Styled as an 1800s treatise, matching `level-planes-excess/`.
