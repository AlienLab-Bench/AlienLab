# Newton-rings apparatus assets

The dedicated Newton-rings cell, optical rail, pressing bridge, light-source
housing, monitor, stage micrometer texture and camera supports are original
procedural geometry/textures by the CL project, released as CC0-1.0. Their
reproducible source is `labs/physics/phys-newton-rings/scene.py`.
The test lens has a planar upper face and a downward-facing convex lower
surface; the 45-degree beam splitter is clamped to a supported cage on the
horizontal illumination axis.
The camera monitor's fixed radial reticle and photometric reference chips are
also original CL textures. A fixed square-root display response is applied to
both the optical image and these chips; it does not detect or label ring edges.
The supported upper radial-irradiance monitor and its full/inner/outer plot
graticules are also CL original procedural geometry/textures. Only the raw
exposure profile is plotted; the 0.10 line, axes and grid are fixed standards.

The scene reuses `alienlab/assets/models/microscope.glb` by **MilkAndBanana**, from
[Lab Assets / OpenGameArt](https://opengameart.org/content/lab-assets), released
under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). The model is
already converted to metres and z-up by the CL shared asset catalogue.

The shared laboratory furniture and Poly Haven CC0 PBR surfaces are reused
through `Scene3D.laboratory()`; source, author and licence details are in the
repository's existing `alienlab/assets/ASSETS.md`. No external downloads, generated
images, or restricted assets were introduced.
