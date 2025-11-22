"""Command-line interface for dcm2img."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .converter import convert_directory, convert_dicom_to_image


def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Convert DICOM medical imaging files to common image formats",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"dcm2img {__version__}",
    )

    parser.add_argument(
        "input",
        type=str,
        help="Input DICOM file or directory containing DICOM files",
    )

    parser.add_argument(
        "output",
        type=str,
        help="Output image file or directory for converted images",
    )

    parser.add_argument(
        "-f",
        "--format",
        type=str,
        default="JPEG",
        choices=["JPEG", "PNG", "BMP", "TIFF"],
        help="Output image format (default: JPEG)",
    )

    parser.add_argument(
        "-q",
        "--quality",
        type=int,
        default=95,
        help="JPEG quality (1-100, default: 95)",
    )

    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Process subdirectories recursively",
    )

    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress progress output",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        print(f"Error: Input path does not exist: {input_path}", file=sys.stderr)
        sys.exit(1)

    try:
        if input_path.is_file():
            convert_dicom_to_image(
                input_path, output_path, args.format, args.quality
            )
            if not args.quiet:
                print(f"Successfully converted {input_path.name} to {output_path.name}")
        elif input_path.is_dir():
            successful, failed = convert_directory(
                input_path,
                output_path,
                args.format,
                args.quality,
                args.recursive,
                not args.quiet,
            )

            if not args.quiet:
                print(f"\nConversion complete:")
                print(f"  Successful: {successful}")
                print(f"  Failed: {failed}")

            if failed > 0:
                sys.exit(1)
        else:
            print(f"Error: Invalid input path: {input_path}", file=sys.stderr)
            sys.exit(1)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

