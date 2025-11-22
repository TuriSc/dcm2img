"""dcm2img - DICOM to Image Converter

A Python module for converting DICOM medical imaging files to common image formats.
"""

__version__ = "1.0.2"
__author__ = "Turi Scandurra"

from .converter import convert_dicom_to_image, convert_directory

__all__ = ["convert_dicom_to_image", "convert_directory"]

