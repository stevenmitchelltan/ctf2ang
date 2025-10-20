"""
Validation script to verify CTF to ANG conversion accuracy.

This script compares the input CTF and output ANG files to ensure
proper conversion.
"""

import sys
import numpy as np
from pathlib import Path


def validate_conversion(ctf_file: str, ang_file: str):
    """
    Validate CTF to ANG conversion by comparing data.

    Args:
        ctf_file: Path to original CTF file.
        ang_file: Path to converted ANG file.
    """
    print("=" * 70)
    print("CTF to ANG Conversion Validation")
    print("=" * 70)

    # Read CTF data
    print(f"\nReading CTF file: {ctf_file}")
    ctf_data = parse_ctf_data(ctf_file)

    # Read ANG data
    print(f"Reading ANG file: {ang_file}")
    ang_data = parse_ang_data(ang_file)

    # Validation checks
    print("\n" + "-" * 70)
    print("VALIDATION CHECKS")
    print("-" * 70)

    errors = []

    # Check 1: Number of data points
    print(f"\n1. Data Point Count:")
    print(f"   CTF: {len(ctf_data)} points")
    print(f"   ANG: {len(ang_data)} points")
    if len(ctf_data) == len(ang_data):
        print("   [PASS] Same number of data points")
    else:
        error = f"Mismatch: CTF has {len(ctf_data)}, ANG has {len(ang_data)}"
        print(f"   [FAIL] {error}")
        errors.append(error)

    # Check 2: Euler angle conversion
    print(f"\n2. Euler Angle Conversion (degrees -> radians):")
    check_euler_conversion(ctf_data, ang_data, errors)

    # Check 3: Position data
    print(f"\n3. Position Data (X, Y):")
    check_positions(ctf_data, ang_data, errors)

    # Check 4: Phase data
    print(f"\n4. Phase Information:")
    check_phases(ctf_data, ang_data, errors)

    # Check 5: Quality metrics
    print(f"\n5. Quality Metrics (BC->IQ, BS->CI, MAD->FIT):")
    check_quality_metrics(ctf_data, ang_data, errors)

    # Summary
    print("\n" + "=" * 70)
    if errors:
        print(f"VALIDATION FAILED - {len(errors)} error(s) found:")
        for i, error in enumerate(errors, 1):
            print(f"  {i}. {error}")
    else:
        print("VALIDATION PASSED - All checks successful!")
        print("\nThe conversion appears to be accurate.")
        print("Orientation data should match the original CTF file.")
    print("=" * 70)

    return len(errors) == 0


def parse_ctf_data(filepath: str) -> np.ndarray:
    """Parse CTF file and extract data."""
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Find data start
    for i, line in enumerate(lines):
        if line.startswith("Phase\t"):
            data_start = i + 1
            break

    # Parse data rows
    data = []
    for line in lines[data_start:]:
        parts = line.strip().split("\t")
        if len(parts) >= 11:  # Valid data row
            data.append([float(x) for x in parts])

    return np.array(data)


def parse_ang_data(filepath: str) -> np.ndarray:
    """Parse ANG file and extract data."""
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Parse data (skip header lines starting with #)
    data = []
    for line in lines:
        if not line.startswith("#"):
            parts = line.strip().split("\t")
            if len(parts) == 10:  # Valid ANG data row
                data.append([float(x) for x in parts])

    return np.array(data)


def check_euler_conversion(
    ctf_data: np.ndarray, ang_data: np.ndarray, errors: list
):
    """Check Euler angle conversion (degrees to radians)."""
    # CTF columns: 0=Phase, 1=X, 2=Y, 3=Bands, 4=Error,
    #              5=Euler1, 6=Euler2, 7=Euler3, 8=MAD, 9=BC, 10=BS
    # ANG columns: 0=Euler1(rad), 1=Euler2(rad), 2=Euler3(rad),
    #              3=X, 4=Y, 5=IQ, 6=CI, 7=Phase, 8=Edge, 9=FIT

    # Sample 10 random points
    sample_indices = np.random.choice(
        len(ctf_data), min(10, len(ctf_data)), replace=False
    )

    all_match = True
    for idx in sample_indices:
        ctf_euler1 = ctf_data[idx, 5]  # degrees
        ctf_euler2 = ctf_data[idx, 6]
        ctf_euler3 = ctf_data[idx, 7]

        ang_euler1 = ang_data[idx, 0]  # radians
        ang_euler2 = ang_data[idx, 1]
        ang_euler3 = ang_data[idx, 2]

        # Convert CTF to radians and compare
        expected1 = np.radians(ctf_euler1)
        expected2 = np.radians(ctf_euler2)
        expected3 = np.radians(ctf_euler3)

        if not (
            np.isclose(expected1, ang_euler1, atol=1e-4)
            and np.isclose(expected2, ang_euler2, atol=1e-4)
            and np.isclose(expected3, ang_euler3, atol=1e-4)
        ):
            all_match = False
            break

    if all_match:
        print("   [PASS] Euler angles converted correctly (deg -> rad)")
        print(f"   Sample point {sample_indices[0]}:")
        print(f"     CTF: ({ctf_data[sample_indices[0], 5]:.2f}, "
              f"{ctf_data[sample_indices[0], 6]:.2f}, "
              f"{ctf_data[sample_indices[0], 7]:.2f}) degrees")
        print(f"     ANG: ({ang_data[sample_indices[0], 0]:.4f}, "
              f"{ang_data[sample_indices[0], 1]:.4f}, "
              f"{ang_data[sample_indices[0], 2]:.4f}) radians")
    else:
        error = "Euler angle conversion mismatch"
        print(f"   [FAIL] {error}")
        errors.append(error)


def check_positions(
    ctf_data: np.ndarray, ang_data: np.ndarray, errors: list
):
    """Check X, Y position data."""
    # CTF: columns 1, 2 (X, Y)
    # ANG: columns 3, 4 (X, Y)

    ctf_x = ctf_data[:, 1]
    ctf_y = ctf_data[:, 2]
    ang_x = ang_data[:, 3]
    ang_y = ang_data[:, 4]

    if np.allclose(ctf_x, ang_x) and np.allclose(ctf_y, ang_y):
        print("   [PASS] Position data preserved")
        print(f"   X range: {ctf_x.min():.3f} to {ctf_x.max():.3f}")
        print(f"   Y range: {ctf_y.min():.3f} to {ctf_y.max():.3f}")
    else:
        error = "Position data mismatch"
        print(f"   [FAIL] {error}")
        errors.append(error)


def check_phases(
    ctf_data: np.ndarray, ang_data: np.ndarray, errors: list
):
    """Check phase information."""
    # CTF: column 0 (Phase)
    # ANG: column 7 (Phase)

    ctf_phases = ctf_data[:, 0]
    ang_phases = ang_data[:, 7]

    if np.allclose(ctf_phases, ang_phases):
        print("   [PASS] Phase information preserved")
        unique_phases = np.unique(ctf_phases[ctf_phases > 0])
        print(f"   Phases present: {unique_phases.astype(int)}")
        for phase in unique_phases:
            count = np.sum(ctf_phases == phase)
            pct = (count / len(ctf_phases)) * 100
            print(f"     Phase {int(phase)}: {count} points ({pct:.1f}%)")
    else:
        error = "Phase data mismatch"
        print(f"   [FAIL] {error}")
        errors.append(error)


def check_quality_metrics(
    ctf_data: np.ndarray, ang_data: np.ndarray, errors: list
):
    """Check quality metric conversions."""
    # BC -> IQ (direct copy)
    ctf_bc = ctf_data[:, 9]  # Band Contrast
    ang_iq = ang_data[:, 5]  # Image Quality

    if np.allclose(ctf_bc, ang_iq):
        print("   [PASS] BC -> IQ (Band Contrast -> Image Quality)")
    else:
        error = "BC to IQ conversion mismatch"
        print(f"   [FAIL] {error}")
        errors.append(error)

    # BS -> CI (normalized)
    ctf_bs = ctf_data[:, 10]  # Band Slope
    ang_ci = ang_data[:, 6]  # Confidence Index

    max_bs = np.max(ctf_bs)
    expected_ci = ctf_bs / max_bs if max_bs > 0 else ctf_bs

    if np.allclose(expected_ci, ang_ci, atol=1e-4):
        print("   [PASS] BS -> CI (normalized by max)")
        print(f"   Max BS: {max_bs:.1f}, Sample CI: {ang_ci[0]:.4f}")
    else:
        error = "BS to CI conversion mismatch"
        print(f"   [FAIL] {error}")
        print(f"   Max difference: {np.max(np.abs(expected_ci - ang_ci))}")
        errors.append(error)

    # MAD -> FIT (direct copy)
    ctf_mad = ctf_data[:, 8]  # Mean Angular Deviation
    ang_fit = ang_data[:, 9]  # Fit

    if np.allclose(ctf_mad, ang_fit):
        print("   [PASS] MAD -> FIT (Mean Angular Deviation -> Fit)")
    else:
        error = "MAD to FIT conversion mismatch"
        print(f"   [FAIL] {error}")
        errors.append(error)

    # Edge (should always be 1)
    ang_edge = ang_data[:, 8]
    if np.all(ang_edge == 1):
        print("   [PASS] Edge values set to 1")
    else:
        error = "Edge values not all 1"
        print(f"   [FAIL] {error}")
        errors.append(error)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python validate_conversion.py <ctf_file> <ang_file>")
        print("\nExample:")
        print('  python validate_conversion.py "input.ctf" "output.ang"')
        sys.exit(1)

    ctf_file = sys.argv[1]
    ang_file = sys.argv[2]

    if not Path(ctf_file).exists():
        print(f"Error: CTF file not found: {ctf_file}")
        sys.exit(1)

    if not Path(ang_file).exists():
        print(f"Error: ANG file not found: {ang_file}")
        sys.exit(1)

    success = validate_conversion(ctf_file, ang_file)
    sys.exit(0 if success else 1)

