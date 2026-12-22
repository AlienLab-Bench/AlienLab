# RC discharge assets

`oscilloscope_original.glb` was downloaded without login from
https://cdn.3dassets.dev/assets/2874/v1/model.glb .
Source: https://3dassets.dev/assets/research-and-crafting-progression-signal-oscilloscope-39a102c3
Author/publisher: 3D Assets / 3DAssets.dev. License: CC0-1.0,
https://creativecommons.org/publicdomain/zero/1.0/ . The asset page reports a
procedurally constructed mesh without a generated bitmap.

`oscilloscope_body.glb` is the derived shell. The conversion decodes normalized int16
positions, rotates Y-up/+Z-front to Z-up/−Y-front, scales by 1.6 and removes the
decorative fixed trace. Dimensions are 0.576 × 0.3952 × 0.400 m; bottom z≈0.
The original display is covered by the scientific, physical graticule and trace.

Other local apparatus meshes and markings are original CL procedural geometry
in the environment's `scene.py`, released under CC0-1.0. Shared laboratory
furniture and surface attribution is recorded in `alienlab/assets/ASSETS.md`.
