"""
Atom3D: Atomize Your 3D Meshes

Build-time CUDA extensions (no runtime JIT).
"""

import os

from setuptools import setup, find_packages

try:
    from torch.utils.cpp_extension import BuildExtension, CUDAExtension, CUDA_HOME
except ImportError as exc:
    raise RuntimeError(
        "PyTorch must be installed before building Atom3D. "
        "Install torch first, then run `python setup.py build_ext bdist_wheel`."
    ) from exc

if CUDA_HOME is None:
    raise RuntimeError(
        "CUDA toolkit not found by torch.utils.cpp_extension.CUDA_HOME. "
        "Set CUDA_HOME/CUDA_PATH to your CUDA Toolkit (for example CUDA v13.1)."
    )

# Allow users to override this via env var. This default is a broad multi-arch set.
os.environ.setdefault("TORCH_CUDA_ARCH_LIST", "7.5;8.0;8.6;8.9;9.0;12.0+PTX")

ext_modules = [
    CUDAExtension(
        name="atom3d.kernels.cumtv_cuda",
        sources=["atom3d/kernels/cumtv_kernels.cu"],
        define_macros=[("USE_CUDA", None)],
        extra_compile_args={
            "cxx": ["-O3"],
            "nvcc": ["-O3", "--use_fast_math"],
        },
    ),
    CUDAExtension(
        name="atom3d.kernels.bvh_cuda",
        sources=["atom3d/kernels/bvh_kernels.cu"],
        define_macros=[("USE_CUDA", None)],
        extra_compile_args={
            "cxx": ["-O3"],
            "nvcc": ["-O3"],
        },
    ),
    CUDAExtension(
        name="atom3d.kernels.floodfill_cuda",
        sources=["atom3d/kernels/flood_fill_kernels.cu"],
        define_macros=[("USE_CUDA", None)],
        extra_compile_args={
            "cxx": ["-O3"],
            "nvcc": ["-O3", "--use_fast_math"],
        },
    ),
]

setup(
    name="atom3d",
    version="0.1.0",
    author="Atom3D Contributors",
    description="Atomize your 3D meshes - High-performance CUDA mesh voxelization and distance field queries",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/Atom3D",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.0",
        "numpy>=1.20.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "trimesh>=3.0",
        ],
        "full": [
            "trimesh>=3.0",
        ],
    },
    ext_modules=ext_modules,
    cmdclass={"build_ext": BuildExtension},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Scientific/Engineering :: Image Processing",
    ],
    include_package_data=True,
    zip_safe=False,
)
