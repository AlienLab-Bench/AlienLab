# 共用三维资产

所有模型已转为米制、z 向上、底面 z=0、水平包围盒中心为原点。
`Scene3D.asset("models/xxx.glb", center, mat)` 可直接放置；动态玻璃、液体等
覆盖为 `alienlab.kit.material` 的光追材质。GLB 内的节点变换已包含统一朝向，勿再转轴。

## 开源模型

作者：**MilkAndBanana**。许可：[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。
来源：[Lab Assets / OpenGameArt](https://opengameart.org/content/lab-assets)。
[无需登录的原包下载](https://opengameart.org/sites/default/files/lab_assets.zip)。
原包为低面数实验器材，保留其几何和 UV；Y-up 旋转到 Z-up，再按下表尺寸统一缩放。
本实验室对后景柜体使用统一浅灰绿材质，保证不同环境背景一致。

| 本地文件 `models/` | 原包 GLB 文件名（省略 .glb） | 高度 m | 用途 |
|---|---|---:|---|
| iron_stand.glb | heating_equipment_iron_stand | 0.620 | 铁架台，单摆台面辅助器材 |
| tube_clamp.glb | clamp_tube_clamp | 0.087 | 夹子，长约 0.303 m |
| beaker.glb | bottle_glassware_beaker_medium | 0.095 | 烧杯，单摆台面使用玻璃材质 |
| flask.glb | bottle_glassware_erlenmeyer_flask_medium | 0.140 | 锥形瓶 |
| graduated_cylinder.glb | bottle_glassware_graduated_cylinder_medium_base | 0.250 | 量筒 |
| burette.glb | funnel_buret | 0.600 | 滴定管和阀体 |
| micropipette.glb | bottle_micropipet | 0.240 | 微量移液器 |
| pipette.glb | bottle_pipet | 0.300 | 移液管 |
| petri.glb | dish_petridish | 0.015 | 培养皿 |
| microscope.glb | machine_microscope | 0.420 | 显微镜 |
| bunsen_burner.glb | heating_equipment_bunsen_burner | 0.160 | 本生灯 |
| test_tube_rack.glb | bottle_test_tube_rack | 0.100 | 试管架，单摆台面使用 |
| lab_cabinet.glb | counter_counter | 0.850 | 统一实验柜 |
| sink_cabinet.glb | counter_counter_sink | 0.900 | 统一水槽柜及龙头 |
| shelf_cabinet.glb | cabinet_cabinet_two_shelves | 1.150 | 统一壁柜 |

玻璃器皿的近景与动态液面可以使用 `vessel_mesh`：开放资产的低面数轮廓适合
背景，近距离观察壁厚、液面、折射时，使用米制旋转剖面生成的高分段网格。

## PBR 纹理

以下均为 **Poly Haven / CC0**，采用 JPEG 的 diffuse、roughness、OpenGL
normal 三张贴图；文件统一命名为 `diff.jpg`、`rough.jpg`、`nor_gl.jpg`。
[Poly Haven 许可与再分发说明](https://polyhaven.com/license)。下载通过公开
[API](https://api.polyhaven.com) 返回的 `dl.polyhaven.org` 文件链接，无需登录。

| `textures/` 目录 | 分辨率 | 作者 | 实际覆盖尺寸 | 来源 |
|---|---|---|---|---|
| painted_plaster_wall | 1K | Amal Kumar | 2×2 m | [墙面](https://polyhaven.com/a/painted_plaster_wall) |
| wood_table_001 | 4K（4096×4096） | Dimitrios Savva（摄影）、Rico Cilliers（处理） | 0.4×0.4 m（原材质为 1.5×1.5 m） | [木台面](https://polyhaven.com/a/wood_table_001) |
| floor_tiles_06 | 1K | Rob Tuytel | 3×3 m | [地砖](https://polyhaven.com/a/floor_tiles_06) |

## 自建部分与选择原因

- `Scene3D.laboratory()`：统一房间壳体、窗框、灯具、主实验台金属支架、
  试剂架和通风橱。检索的开放实验室套件多为整套低面数布局，不适合固定的
  主台观察区域；柜体、水槽采用上表开放模型，其余按真实尺寸直接搭建。
- `vessel_mesh()`：烧杯、锥形瓶、试管、滴定管管身、培养皿和量筒的厚壁旋转网格。
- 单摆：1.67 m 高铁架、摆轴和细夹具、细线、按质量与材料密度计算的球体、
  蓝色球心标记、米尺、量角器、参考板、支架时钟、设置纸卡。开放铁架只有
  0.62 m 高，不能容纳 1.50 m 摆长，专用高支架采用自建几何；开放铁架仍用于台面。
- 电子天平：包内 `misc_scale` 为机械天平，不符合数字辅助读数设计，因此自建。
- 刻度、纸卡、时钟显示均由 pycairo 生成纹理并贴在三维物体上。

自建几何和纹理作者为 CL 项目，随项目源码分发。未导入需要登录的资产。

## 分子克隆专用模型（CL 原创）

以下米制、z-up 网格由 生物实验室的建模脚本 生成，
作者为 CL 项目，许可 **CC0-1.0**，无第三方几何来源：

| 文件 | 几何与用途 |
|---|---|
| `models/cloning_colony.glb` | 微小不规则菌落，基准半径 1 mm、低矮穹顶，按快照缩放和染色 |
| `models/cloning_microtube.glb` | 31 mm 高、真实壁厚的锥底微量离心管，置于实体管架 |
| `models/cloning_band.glb` | 凝胶表层薄 DNA 扩散层网格，Gaussian 发光材质随 DNA 量变化 |

培养皿和琼脂使用 `vessel_mesh` / `lathe_mesh` 的状态相关几何；凝胶托盘、
透射仪、管架、测序仪屏幕外壳、底座和支柱由环境自建。标签、毫米坐标纸和
色谱峰图仅作为台面纸张或仪器屏幕的纹理。开放模型复用本表上方已登记的
MilkAndBanana 微量移液器、烧杯和锥形瓶（CC0），以及统一实验室背景资产。

## Titration vessels and instruments

`models/titration/build.py` is the reproducible source for the following metre-scale,
z-up assets. New vessel geometry is by **CL project, CC0-1.0**; source is this
repository's generator. The close-up glass meshes use subdivided wall profiles to
preserve straight-wall normals. Dynamic solution meshes and spectral materials
remain separate from the glass.

| File | Source and licence | Dimensions / use |
|---|---|---|
| `models/titration/flask.glb` | CL original, CC0-1.0 | 140 mm tall, 86 mm base diameter, 1.2 mm wall |
| `models/titration/burette.glb` | CL original, CC0-1.0 | 470 mm body, 13.8 mm outside diameter, 0.85 mm wall |
| `models/titration/test_tube.glb` | CL original, CC0-1.0 | 135 mm tall, 20 mm diameter, rounded bottom, 0.8 mm wall |
| `models/titration/burette_meniscus.glb` | CL original, CC0-1.0 | Concave liquid surface, radius 6.04 mm; joins the open liquid column without internal caps |
| `models/titration/clamp.glb` | MilkAndBanana, [OpenGameArt Lab Assets](https://opengameart.org/content/lab-assets), CC0-1.0 | Existing tube clamp uniformly scaled to 50%, to grip a narrow burette |

The titration scene also reuses the catalogue's `iron_stand.glb`,
`test_tube_rack.glb`, `beaker.glb` and `pipette.glb` (MilkAndBanana, CC0-1.0), plus
all shared `Scene3D.laboratory()` furniture and Poly Haven CC0 surfaces.
The source pack's "burette" is a broad-bodied funnel with a large valve; the
narrow volumetric burette above is modelled specifically for readable graduations.
The supplied mechanical scale cannot represent an analytical balance. The digital
balance, pH meter housing, stirrer, ceramic tile, probe, attached cable, printed
scale and supported labels are original CL procedural geometry/textures in
`labs/chemistry/chem-titration/scene.py`, CC0-1.0. Textures are applied to physical
surfaces before ray tracing; no image overlays or generated picture assets are used.

## Laboratory assets

These ten labs use the shared catalogue above (MilkAndBanana lab assets from OpenGameArt and Poly Haven
surfaces, all CC0-1.0). Everything in the per-environment directories below is CL original work, CC0-1.0, generated procedurally.

| Directory | Contents |
|---|---|
| `bio-catalase/` | filter disk, reaction cylinder, syringe barrel |
| `bio-cloning/` | gel band, colony, microtube |
| `chem-metal-displacement/` | copper flake, observation tube, porous bed and grain |
| `chem-ps-photonic-crystals/` | polystyrene sphere |
| `earth-impact-craters/` | target tray |
| `earth-shortening-wedge/` | procedural sand microtexture (LICENSE.txt) |
| `phys-convex-lens/` | convex lens and mounting ring (LICENSE) |
| `phys-compton-scattering/` | MCA peak patch and peak textures (LICENSE.md) |

`phys-pendulum` (compass and supports) and `chem-titration` build their extra geometry in code inside the
environment directory.
