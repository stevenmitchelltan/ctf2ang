"""
Example usage of ctf2ang library.

Demonstrates how to use the Python API to convert CTF files to ANG.
"""

from pathlib import Path
from ctf2ang import CTFParser, CTFtoANGConverter, ANGWriter


def simple_conversion(input_file: str, output_file: str):
    """
    Simple conversion example.

    Args:
        input_file: Path to CTF file.
        output_file: Path for output ANG file.
    """
    print("=" * 60)
    print("Simple CTF to ANG Conversion")
    print("=" * 60)

    # Parse CTF file
    print(f"\n1. Parsing CTF file: {input_file}")
    parser = CTFParser(input_file)
    ctf_data = parser.parse()

    print(f"   ✓ Loaded {len(parser.data)} data points")
    print(f"   ✓ Grid: {parser.header['XCells']} x "
          f"{parser.header['YCells']}")

    # Convert to ANG
    print("\n2. Converting to ANG format...")
    converter = CTFtoANGConverter(ctf_data)
    ang_data = converter.convert()

    print("   ✓ Conversion complete")

    # Write ANG file
    print(f"\n3. Writing ANG file: {output_file}")
    writer = ANGWriter(ang_data)
    writer.write(output_file)

    print("   ✓ File written successfully")
    print("\n" + writer.get_summary())


def detailed_inspection(input_file: str):
    """
    Detailed inspection of CTF file contents.

    Args:
        input_file: Path to CTF file.
    """
    print("=" * 60)
    print("Detailed CTF File Inspection")
    print("=" * 60)

    parser = CTFParser(input_file)
    ctf_data = parser.parse()

    print("\nHeader Information:")
    print("-" * 60)
    for key, value in parser.header.items():
        print(f"  {key}: {value}")

    print("\nPhase Information:")
    print("-" * 60)
    for i, phase in enumerate(parser.phases, 1):
        print(f"\nPhase {i}: {phase['name']}")
        print(f"  Lattice: a={phase['lattice_a']:.3f}, "
              f"b={phase['lattice_b']:.3f}, "
              f"c={phase['lattice_c']:.3f}")
        print(f"  Angles: α={phase['alpha']:.1f}°, "
              f"β={phase['beta']:.1f}°, "
              f"γ={phase['gamma']:.1f}°")
        print(f"  Space group: {phase['space_group']}")

    print("\nData Statistics:")
    print("-" * 60)
    converter = CTFtoANGConverter(ctf_data)
    info = converter.get_header_info()

    print(f"  Total data points: {len(parser.data)}")
    print(f"  Grid dimensions: {info['grid_size']}")
    print(f"  Step size: {info['step_size']}")
    print(f"  Phases detected: {info['num_phases']}")


def main():
    """Run examples."""
    # Example files
    input_ctf = "example_input.ctf"
    output_ang = "example_output.ang"

    # Check if example file exists
    if not Path(input_ctf).exists():
        print(f"Example file '{input_ctf}' not found.")
        print("Please provide a CTF file to run this example.")
        return

    # Run simple conversion
    simple_conversion(input_ctf, output_ang)

    print("\n" + "=" * 60)

    # Run detailed inspection
    detailed_inspection(input_ctf)


if __name__ == "__main__":
    main()

