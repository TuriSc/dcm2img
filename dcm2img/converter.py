"""Core conversion functions for DICOM to image conversion."""

import os
from pathlib import Path
from typing import Optional, Union

import numpy as np
import pydicom
from PIL import Image


def convert_dicom_to_image(
    dicom_path: Union[str, Path],
    output_path: Union[str, Path],
    output_format: str = "JPEG",
    quality: int = 95
) -> None:
    """
    Convert a single DICOM file to an image format.

    Args:
        dicom_path: Path to the input DICOM file
        output_path: Path for the output image file
        output_format: Image format (JPEG, PNG, etc.). Defaults to JPEG
        quality: Image quality for JPEG (1-100). Defaults to 95

    Raises:
        FileNotFoundError: If the DICOM file does not exist
        ValueError: If the DICOM file cannot be read or converted
    """
    dicom_path = Path(dicom_path)
    output_path = Path(output_path)

    if not dicom_path.exists():
        raise FileNotFoundError(f"DICOM file not found: {dicom_path}")

    try:
        dicom_image = pydicom.dcmread(str(dicom_path))
    except Exception as e:
        raise ValueError(f"Failed to read DICOM file {dicom_path}: {e}")

    pixel_array = dicom_image.pixel_array

    if pixel_array.dtype == np.uint16:
        min_val = np.min(pixel_array)
        max_val = np.max(pixel_array)
        if max_val > min_val:
            pixel_array = ((pixel_array - min_val) / (max_val - min_val) * 255).astype(np.uint8)
        else:
            pixel_array = np.zeros_like(pixel_array, dtype=np.uint8)

    image = Image.fromarray(pixel_array)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    save_kwargs = {"format": output_format}
    if output_format.upper() == "JPEG":
        save_kwargs["quality"] = quality

    image.save(str(output_path), **save_kwargs)


def convert_directory(
    input_folder: Union[str, Path],
    output_folder: Union[str, Path],
    output_format: str = "JPEG",
    quality: int = 95,
    recursive: bool = False,
    verbose: bool = True
) -> tuple[int, int]:
    """
    Convert all DICOM files in a directory to images.

    Args:
        input_folder: Path to the input directory containing DICOM files
        output_folder: Path to the output directory for converted images
        output_format: Image format (JPEG, PNG, etc.). Defaults to JPEG
        quality: Image quality for JPEG (1-100). Defaults to 95
        recursive: If True, search subdirectories recursively. Defaults to False
        verbose: If True, print conversion progress. Defaults to True

    Returns:
        Tuple of (successful_conversions, failed_conversions)

    Raises:
        FileNotFoundError: If the input folder does not exist
    """
    input_folder = Path(input_folder)
    output_folder = Path(output_folder)

    if not input_folder.exists():
        raise FileNotFoundError(f"Input folder not found: {input_folder}")

    if not input_folder.is_dir():
        raise ValueError(f"Input path is not a directory: {input_folder}")

    output_folder.mkdir(parents=True, exist_ok=True)

    extension_map = {
        "JPEG": ".jpg",
        "PNG": ".png",
        "BMP": ".bmp",
        "TIFF": ".tiff"
    }
    output_ext = extension_map.get(output_format.upper(), f".{output_format.lower()}")

    pattern = "**/*.dcm" if recursive else "*.dcm"
    dicom_files = list(input_folder.glob(pattern))

    successful = 0
    failed = 0

    for dicom_path in dicom_files:
        try:
            relative_path = dicom_path.relative_to(input_folder)
            output_filename = relative_path.stem + output_ext
            output_path = output_folder / output_filename

            convert_dicom_to_image(dicom_path, output_path, output_format, quality)
            successful += 1

            if verbose:
                print(f"Converted {dicom_path.name} to {output_filename}")

        except Exception as e:
            failed += 1
            if verbose:
                print(f"Failed to convert {dicom_path.name}: {e}")

    return successful, failed

