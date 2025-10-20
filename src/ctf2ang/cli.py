"""
Command-line interface for ctf2ang converter.

Provides a simple CLI for converting CTF files to ANG format.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .parser import CTFParser
from .converter import CTFtoANGConverter
from .writer import ANGWriter


def convert_file(
    input_path: str, output_path: Optional[str] = None, verbose: bool = True
) -> None:
    """
    Convert a CTF file to ANG format.

    Args:
        input_path: Path to input CTF file.
        output_path: Path to output ANG file (optional).
        verbose: Print progress information.
    """
    input_file = Path(input_path)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # Determine output path
    if output_path is None:
        output_file = input_file.with_suffix(".ang")
    else:
        output_file = Path(output_path)

    if verbose:
        print(f"Converting: {input_file}")
        print(f"Output: {output_file}")
        print("-" * 60)

    # Parse CTF file
    if verbose:
        print("Parsing CTF file...")

    parser = CTFParser(str(input_file))
    ctf_data = parser.parse()

    if verbose:
        print(f"  Grid: {parser.header.get('XCells', 0)} x "
              f"{parser.header.get('YCells', 0)}")
        print(f"  Step: {parser.header.get('XStep', 0):.3f} x "
              f"{parser.header.get('YStep', 0):.3f}")
        print(f"  Phases: {len(parser.phases)}")
        for i, phase in enumerate(parser.phases, 1):
            print(f"    {i}. {phase['name']}")
        print(f"  Data points: {len(parser.data)}")

    # Convert to ANG format
    if verbose:
        print("\nConverting to ANG format...")

    converter = CTFtoANGConverter(ctf_data)
    ang_data = converter.convert()

    # Write ANG file
    if verbose:
        print("Writing ANG file...")

    writer = ANGWriter(ang_data)
    writer.write(str(output_file))

    if verbose:
        print(f"\nConversion complete!")
        print(f"Output saved to: {output_file}")
        print("-" * 60)
        print(writer.get_summary())


def main() -> None:
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Convert EBSD CTF files to ANG format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ctf2ang input.ctf
  ctf2ang input.ctf -o output.ang
  ctf2ang input.ctf --quiet

Inspired by ctf2angMTEX by Dr. Frank Niessen.
        """,
    )

    parser.add_argument(
        "input",
        type=str,
        help="Input CTF file path",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=None,
        help="Output ANG file path (default: same as input with .ang)",
    )

    parser.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="Suppress progress output",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version="%(prog)s 1.0.0",
    )

    args = parser.parse_args()

    try:
        convert_file(
            args.input, args.output, verbose=not args.quiet
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

