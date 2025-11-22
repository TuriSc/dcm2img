"""Setup script for dcm2img."""

from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="dcm2img",
    version="1.0.2",
    author="Turi Scandurra",
    description="Convert DICOM medical imaging files to common image formats",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/turisc/dcm2img",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Healthcare Industry",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pydicom>=2.3.0",
        "Pillow>=9.0.0",
        "numpy>=1.20.0",
    ],
    entry_points={
        "console_scripts": [
            "dcm2img=dcm2img.cli:main",
        ],
    },
)

