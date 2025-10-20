"""
Unit tests for ctf2ang converter.

Basic tests to validate parser, converter, and writer functionality.
"""

import tempfile
from pathlib import Path
import numpy as np

# Note: These tests require pytest to run
# Run with: pytest tests/


def create_sample_ctf():
    """Create a minimal CTF file for testing."""
    ctf_content = """Channel Text File
Prj	TestProject
Author	
JobMode	Grid
XCells	3
YCells	3
XStep	0.1000
YStep	0.1000
AcqE1	0.0000
AcqE2	0.0000
AcqE3	0.0000
Euler angles refer to Sample Coordinate system (CS0)!	Mag	3000
Phases	1
2.931;2.931;2.931	90.000;90.000;90.000	Fe-BCC	11	229
Phase	X	Y	Bands	Error	Euler1	Euler2	Euler3	MAD	BC	BS
1	0.0000	0.0000	8	0	45.0	30.0	60.0	0.5	100	120
1	0.1000	0.0000	7	0	50.0	35.0	65.0	0.6	95	115
1	0.2000	0.0000	6	0	55.0	40.0	70.0	0.7	90	110
1	0.0000	0.1000	8	0	46.0	31.0	61.0	0.5	101	121
1	0.1000	0.1000	7	0	51.0	36.0	66.0	0.6	96	116
1	0.2000	0.1000	6	0	56.0	41.0	71.0	0.7	91	111
1	0.0000	0.2000	8	0	47.0	32.0	62.0	0.5	102	122
1	0.1000	0.2000	7	0	52.0	37.0	67.0	0.6	97	117
1	0.2000	0.2000	6	0	57.0	42.0	72.0	0.7	92	112
"""
    return ctf_content


def test_parser():
    """Test CTF parser."""
    from ctf2ang.parser import CTFParser

    # Create temporary CTF file
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ctf", delete=False
    ) as f:
        f.write(create_sample_ctf())
        temp_file = f.name

    try:
        # Parse file
        parser = CTFParser(temp_file)
        data = parser.parse()

        # Check header
        assert data["header"]["XCells"] == 3
        assert data["header"]["YCells"] == 3
        assert data["header"]["XStep"] == 0.1

        # Check phases
        assert len(data["phases"]) == 1
        assert data["phases"][0]["name"] == "Fe-BCC"
        assert data["phases"][0]["space_group"] == 229

        # Check data
        assert len(data["data"]) == 9  # 3x3 grid

        print("[PASS] Parser test passed")

    finally:
        Path(temp_file).unlink()


def test_converter():
    """Test CTF to ANG converter."""
    from ctf2ang.parser import CTFParser
    from ctf2ang.converter import CTFtoANGConverter

    # Create and parse temporary CTF file
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ctf", delete=False
    ) as f:
        f.write(create_sample_ctf())
        temp_file = f.name

    try:
        parser = CTFParser(temp_file)
        ctf_data = parser.parse()

        # Convert
        converter = CTFtoANGConverter(ctf_data)
        ang_data = converter.convert()

        # Check header
        assert len(ang_data["header"]["phases"]) == 1
        assert ang_data["header"]["grid"]["n_cols"] == 3

        # Check data shape (9 points, 10 columns)
        assert ang_data["data"].shape == (9, 10)

        # Check Euler angle conversion (degrees to radians)
        # First point: Euler1 = 45° = 0.7854 rad
        assert np.isclose(ang_data["data"][0, 0], np.radians(45.0))

        print("[PASS] Converter test passed")

    finally:
        Path(temp_file).unlink()


def test_writer():
    """Test ANG writer."""
    from ctf2ang.parser import CTFParser
    from ctf2ang.converter import CTFtoANGConverter
    from ctf2ang.writer import ANGWriter

    # Create and parse temporary CTF file
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ctf", delete=False
    ) as f:
        f.write(create_sample_ctf())
        ctf_file = f.name

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ang", delete=False
    ) as f:
        ang_file = f.name

    try:
        # Parse and convert
        parser = CTFParser(ctf_file)
        ctf_data = parser.parse()
        converter = CTFtoANGConverter(ctf_data)
        ang_data = converter.convert()

        # Write
        writer = ANGWriter(ang_data)
        writer.write(ang_file)

        # Check file exists and has content
        ang_path = Path(ang_file)
        assert ang_path.exists()
        assert ang_path.stat().st_size > 0

        # Read and check header
        with open(ang_file, "r") as f:
            content = f.read()
            assert "# TEM_PIXperUM" in content
            assert "# Phase 1" in content
            assert "Fe-BCC" in content
            assert "# GRID: SqrGrid" in content

        print("[PASS] Writer test passed")

    finally:
        Path(ctf_file).unlink()
        if Path(ang_file).exists():
            Path(ang_file).unlink()


def test_full_workflow():
    """Test complete conversion workflow."""
    from ctf2ang.cli import convert_file

    # Create temporary files
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".ctf", delete=False
    ) as f:
        f.write(create_sample_ctf())
        ctf_file = f.name

    ang_file = ctf_file.replace(".ctf", ".ang")

    try:
        # Convert using CLI function
        convert_file(ctf_file, ang_file, verbose=False)

        # Verify output
        assert Path(ang_file).exists()

        print("[PASS] Full workflow test passed")

    finally:
        Path(ctf_file).unlink()
        if Path(ang_file).exists():
            Path(ang_file).unlink()


if __name__ == "__main__":
    """Run all tests."""
    print("Running ctf2ang tests...")
    print("=" * 60)

    test_parser()
    test_converter()
    test_writer()
    test_full_workflow()

    print("=" * 60)
    print("All tests passed!")

