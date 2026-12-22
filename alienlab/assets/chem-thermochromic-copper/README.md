# Thermochromic copper scene assets

`copper_crystal.glb` is an original irregular faceted copper-salt crystallite,
about 4.6 × 3.5 × 5.1 mm, in metres with z up. Its reproducible source is
`build.py` in this directory. Author: CL project. Licence: CC0-1.0.
The scene applies dynamic optical materials separately from the geometry.

The scene also uses the existing `models/beaker.glb` and `models/flask.glb`,
from **MilkAndBanana**, [Lab Assets, OpenGameArt](https://opengameart.org/content/lab-assets),
[CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/).
No download or login was required: these redistributed assets are already in
`alienlab/assets/models`.

The unchanged shared `Scene3D.laboratory()` supplies the MilkAndBanana cabinet,
sink and shelf models and Poly Haven CC0 textures: painted plaster wall (Amal
Kumar), wood table 001 (Dimitrios Savva / Rico Cilliers), floor tiles 06 (Rob Tuytel).
Sources and sizes are recorded in the shared `alienlab/assets/ASSETS.md`.

The close-up thick-wall vial, reference dishes, Buchner funnel, thermostated bath,
stirrer, transparent water bath, diffraction reader, powder camera housing, physical scales and labels are
original CL procedural geometry/textures in this environment's `scene.py`, CC0-1.0.
The diffraction reference grid is a fixed texture on a supported film-reader
surface. Seven fixed black peak meshes translate behind the lower paper panel,
so their exposed heights represent phase fractions without rebuilding geometry. Bath settings and batch identifiers use preprinted digit tiles.
Runtime texture uploads are unnecessary; nothing is overlaid on camera images.

The product vial has a fixed packing reference: 20 mm bed height per mmol Cu, with
0.1 mmol subdivisions. The frontal `inventory` camera eliminates the main side-view
parallax; individual crystal crests introduce roughly 0.1 mmol of visible surface
roughness. Reference colours use linear RGB P=(0.045,0.34,0.075) and
T=(0.52,0.255,0.025).

The crystal bed is a fixed 40 mm column translated inside its opaque holder;
only the part above the vial floor is visible. Observation updates change poses
and material colours, with no runtime texture upload or render-body replacement.

## Printed instrument lettering

`DejaVuSans.ttf` is the unmodified DejaVu Sans font from the local
`fonts-dejavu-core` distribution, upstream <https://dejavu-fonts.github.io/>.
Its Bitstream Vera permission notice and public-domain DejaVu changes are recorded
in `FONT-LICENSE.txt`; redistribution with this notice is permitted. This font is
separate from the CC0 geometry above. Pillow loads this exact file to generate
letter masks for the Cairo textures, avoiding host-dependent Cairo font selection.
The phase codes, individual phase names and percent-axis labels are printed on the
instrument surface before ray tracing. The five-percent grid and scientific phase
values are unchanged; ten-percent labels, larger codes and stronger lines improve
legibility without displaying measured values as text.
