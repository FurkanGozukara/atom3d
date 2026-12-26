<!-- SECOURSES:START -->
<div align="center">

# Atom3D: CUDA Mesh Processing Used by the TRELLIS 2 App

**A CUDA library for fast mesh queries, voxelization, distance fields and mesh extraction, one of the packages behind the SECourses TRELLIS 2 image to 3D app.**

<a href="https://www.patreon.com/posts/147686623"><img src="https://img.shields.io/badge/Patreon-Get%20the%20files-F96854?style=for-the-badge&amp;logo=patreon&amp;logoColor=white" alt="TRELLIS 2 App: Image to 3D Mesh &amp; Texture With UniRig Auto Rigging"></a>
<a href="https://furkangozukara.com/apps/trellis-2-app-image-to-3d-mesh-texture-with-unirig-auto-rigging/"><img src="https://img.shields.io/badge/Guide-furkangozukara.com-0EA5E9?style=for-the-badge&amp;logo=readthedocs&amp;logoColor=white" alt="Guide on furkangozukara.com"></a>
<a href="https://www.youtube.com/@SECourses"><img src="https://img.shields.io/badge/YouTube-SECourses-C50C0C?style=for-the-badge&amp;logo=youtube&amp;logoColor=white" alt="SECourses video tutorial on YouTube"></a>
<a href="https://discord.com/servers/software-engineering-courses-secourses-772774097734074388"><img src="https://img.shields.io/badge/Discord-Community-5865F2?style=for-the-badge&amp;logo=discord&amp;logoColor=white" alt="SECourses Discord community"></a>

</div>

> [!IMPORTANT]
> **This repository is made to be only used by SECourses Patreon members.** Get the 1-click installer, the files and every update from this Patreon post: **[TRELLIS 2 App: Image to 3D Mesh & Texture With UniRig Auto Rigging](https://www.patreon.com/posts/147686623)**
>
> Not a member, or want to use this repository in another way? Ask me through [the About page of furkangozukara.com](https://furkangozukara.com/about/).

Atom3D is an open-source library by the Atom3D contributors. It builds a bounding volume hierarchy on the GPU and uses it for distance queries, intersection tests, voxel grids, flood fill and mesh extraction from sparse voxels.

The SECourses TRELLIS 2 app, which turns an image into a textured 3D model, depends on it. The installer from Patreon brings Atom3D as a ready-built Windows package, so you do not have to compile the CUDA code.

## 📖 Guides on furkangozukara.com

- [TRELLIS 2 App: Image to 3D Mesh & Texture With UniRig Auto Rigging](https://furkangozukara.com/apps/trellis-2-app-image-to-3d-mesh-texture-with-unirig-auto-rigging/): Microsoft TRELLIS 2 premium app generates top quality 3D models with mesh and texture from images, with libraries precompiled for RTX 1000 to 5000 series GPUs.
- [Image to 3D Model with Local AI: Pixal3D vs TRELLIS.2 Tested](https://furkangozukara.com/guides/image-to-3d-model-ai-local/): Turn one photo into a 3D model on your own GPU: Pixal3D vs TRELLIS.2 in ComfyUI and our Hi3DGen app, tested with times, VRAM, print fixes and texturing.
- [Image to 3D Generation Apps](https://furkangozukara.com/topics/image-to-3d/): Generate 3D meshes from images: TRELLIS, TRELLIS 2, Hi3DGen, Hunyuan3D, TripoSR, TripoSF and SAM 3D Objects, with installers and tutorials.
- [How to Fix CUDA and C++ Build Errors for Python AI Apps on Windows](https://furkangozukara.com/guides/fix-cuda-cpp-build-errors-python-ai-windows/): Fix CUDA and C++ build errors in Python AI apps on Windows: set up Visual Studio, MSVC, CUDA 13.1 and 12.9.1, cuDNN, Python and PATH order the right way.

## 🧩 Related SECourses apps and posts

- **[TRELLIS Image to 3D: 1-Click Installers With Multi-Image Input](https://www.patreon.com/posts/117470976)**: TRELLIS V10 turns one image or 2 to 4 views of an object into a textured GLB mesh, a Gaussian splat PLY and an MP4 turntable preview, with low VRAM presets. ([guide](https://furkangozukara.com/apps/trellis-image-to-3d-1-click-installers-with-multi-image-input/))
- **[Hi3DGen Image to 3D Mesh Generator App: 1-Click Windows & Cloud](https://www.patreon.com/posts/130766890)**: Hi3DGen turns a single image into a detailed, UV-unwrapped 3D mesh on your own PC; on an RTX 5090 our dwarf example became a 344,622-face mesh in 1 minute. ([guide](https://furkangozukara.com/apps/hi3dgen-image-to-3d-mesh-generator-app-1-click-windows-cloud/))

## ❓ Questions and answers

**Do I have to compile Atom3D on Windows?**

Not for TRELLIS 2. The installer in the [TRELLIS 2 post on Patreon](https://www.patreon.com/posts/147686623) downloads a ready-built package.

**What does Atom3D do?**

It answers mesh questions on the GPU, such as the distance to a surface or which voxels a mesh touches, and extracts meshes from sparse voxel data.

## 🔗 SECourses links

[Patreon](https://www.patreon.com/c/SECourses) · [furkangozukara.com](https://furkangozukara.com/) · [YouTube](https://www.youtube.com/@SECourses) · [Discord](https://discord.com/servers/software-engineering-courses-secourses-772774097734074388) · [Stable Diffusion and generative AI hub](https://github.com/FurkanGozukara/Stable-Diffusion) · [About Dr. Furkan Gözükara](https://furkangozukara.com/about/)

---

<!-- SECOURSES:END -->

# Atom3D

**High-performance CUDA mesh processing library** with BVH acceleration for voxelization, distance fields, mesh extraction, and intersection queries.

<p align="center">
  <img src="https://img.shields.io/badge/CUDA-Accelerated-76B900?logo=nvidia" alt="CUDA">
  <img src="https://img.shields.io/badge/Sparse-Optimized-orange" alt="Sparse">
  <img src="https://img.shields.io/badge/License-MIT-blue" alt="License">
</p>

## 🎉 News
- **[2026-01]** `atom3d.mesh_extractor.SparseDiffDMC` — Differentiable mesh extraction from sparse voxel input
- **[2026-01]** `atom3d.apps.VisibilityQuery` — Ray-based visibility testing
- **[2026-01]** `atom3d.apps.sparse_flood_fill` — High-performance CUDA flood fill from multi-resolution voxelization


## ✨ Features

Atom3D provides high-performance primitives for modern 3D deep learning:

- **Core Geometry**: `MeshBVH` with SAT intersection, clipping, and UDF/SDF queries.
- **Mesh Extraction**: `SparseDiffDMC` for differentiable, sparse-grid isosurface extraction.
- **Spatial Indexing**: `OctreeIndexer` and `CubeGrid` for efficient sparse data management.
- **Applications**: `VisibilityQuery` and CUDA-optimized `sparse_flood_fill`.

👉 **[See Detailed Features Documentation](docs/features.md)**

## Installation

```bash
pip install -e . --no-build-isolation
```

**Requirements:** Python ≥ 3.8, PyTorch ≥ 2.0, CUDA ≥ 11.0

## Quick Start

```python
from atom3d import MeshBVH
from atom3d.grid import OctreeIndexer
from atom3d.mesh_extractor import SparseDiffDMC

# BVH-accelerated mesh queries
bvh = MeshBVH(vertices, faces, device='cuda')
result = bvh.udf(points, return_closest=True)

# Octree-based voxelization
octree = OctreeIndexer(max_level=10, device='cuda')
candidates = octree.octree_traverse(bvh, min_level=4)

# Differentiable mesh extraction
dmc = SparseDiffDMC(device='cuda')
mesh_verts, mesh_faces = dmc(voxel_coords, sdf, cube_idx, resolution)
```

## Acknowledgements

- **[cubvh](https://github.com/ashawkey/cubvh)** — BVH implementation reference
- **[FlexiCubes](https://github.com/nv-tlabs/FlexiCubes)** — Differentiable mesh extraction
- **[diso](https://github.com/SarahWeiii/diso)** — Differentiable isosurface extraction

## License

This project is licensed under the [MIT License](LICENSE).
