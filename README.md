# dcm2img

A Python module for converting DICOM medical imaging files to common image formats (JPEG, PNG, BMP, TIFF).

## Features

- Convert single DICOM files or entire directories
- Support for multiple output formats (JPEG, PNG, BMP, TIFF)
- Automatic normalization of 16-bit medical images to 8-bit
- Command-line interface for easy integration
- Python API for programmatic use
- Recursive directory processing
- Error handling and progress reporting

## Installation

### From source

```bash
git clone https://github.com/turisc/dcm2img.git
cd dcm2img
pip install -e .
```

### Using pip (if published to PyPI)

```bash
pip install dcm2img
```

### Manual installation

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

Convert a single DICOM file:

```bash
dcm2img input.dcm output.jpg
```

Convert all DICOM files in a directory:

```bash
dcm2img /path/to/dicom/folder /path/to/output/folder
```

Convert with options:

```bash
# Convert to PNG format
dcm2img input_folder output_folder --format PNG

# Convert with custom JPEG quality
dcm2img input_folder output_folder --quality 85

# Process subdirectories recursively
dcm2img input_folder output_folder --recursive

# Suppress progress output
dcm2img input_folder output_folder --quiet
```

### Python API

Convert a single file:

```python
from dcm2img import convert_dicom_to_image

convert_dicom_to_image(
    "input.dcm",
    "output.jpg",
    output_format="JPEG",
    quality=95
)
```

Convert a directory:

```python
from dcm2img import convert_directory

successful, failed = convert_directory(
    input_folder="/path/to/dicom/files",
    output_folder="/path/to/output",
    output_format="JPEG",
    quality=95,
    recursive=False,
    verbose=True
)

print(f"Converted {successful} files, {failed} failed")
```

## Command Line Options

```
positional arguments:
  input                 Input DICOM file or directory containing DICOM files
  output               Output image file or directory for converted images

optional arguments:
  -h, --help           Show this help message and exit
  --version            Show program's version number and exit
  -f, --format         Output image format: JPEG, PNG, BMP, TIFF (default: JPEG)
  -q, --quality        JPEG quality 1-100 (default: 95)
  -r, --recursive      Process subdirectories recursively
  --quiet              Suppress progress output
```

## Requirements

- Python 3.8 or higher
- pydicom >= 2.3.0
- Pillow >= 9.0.0
- numpy >= 1.20.0

## How It Works

1. Reads DICOM files using pydicom
2. Extracts pixel data as NumPy arrays
3. Normalizes 16-bit images to 8-bit (0-255 range)
4. Converts to PIL Image
5. Saves in the specified output format

## Disclaimer

This tool is intended for research and educational purposes.
