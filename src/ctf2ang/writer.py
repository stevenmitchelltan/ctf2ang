"""
ANG file writer module.

Writes EBSD data in TSL/EDAX ANG format.
"""

from typing import Dict, Any, TextIO
import numpy as np


class ANGWriter:
    """Writer for ANG (TSL/EDAX) EBSD data format."""

    def __init__(self, ang_data: Dict[str, Any]):
        """
        Initialize ANG writer.

        Args:
            ang_data: Converted ANG data from CTFtoANGConverter.
        """
        self.header = ang_data["header"]
        self.data = ang_data["data"]

    def write(self, filepath: str) -> None:
        """
        Write ANG file.

        Args:
            filepath: Output file path for ANG file.
        """
        with open(filepath, "w", encoding="utf-8") as f:
            self._write_header(f)
            self._write_data(f)

    def _write_header(self, f: TextIO) -> None:
        """Write ANG file header."""
        # TEM_PIXperUM
        f.write(
            f"# TEM_PIXperUM    "
            f"{self.header['tem_pix_per_um']:.6f}\n"
        )

        # Pattern center
        f.write(
            f"# x-star    {self.header['x_star']:.6f}\n"
        )
        f.write(
            f"# y-star    {self.header['y_star']:.6f}\n"
        )
        f.write(
            f"# z-star    {self.header['z_star']:.6f}\n"
        )

        # Working distance
        f.write(
            f"# WorkingDistance    "
            f"{self.header['working_distance']:.6f}\n"
        )

        # Write phase information
        for phase in self.header["phases"]:
            self._write_phase(f, phase)

        # Grid information
        grid = self.header["grid"]
        f.write("#\n")
        f.write("# GRID: SqrGrid\n")
        f.write(f"# XSTEP: {grid['x_step']:.3f}\n")
        f.write(f"# YSTEP: {grid['y_step']:.3f}\n")
        f.write(f"# NCOLS_ODD: {grid['n_cols']}\n")
        f.write(f"# NCOLS_EVEN: {grid['n_cols']}\n")
        f.write(f"# NROWS: {grid['n_rows']}\n")
        f.write("#\n")

        # Operator and sample info
        f.write("# OPERATOR:     Unknown\n")
        f.write("#\n")
        f.write("# SAMPLEID:     \n")
        f.write("#\n")
        f.write("# SCANID:       \n")
        f.write("#\n")

    def _write_phase(self, f: TextIO, phase: Dict[str, Any]) -> None:
        """Write phase header section."""
        f.write(f"# Phase {phase['phase_number']}\n")
        f.write(f"# MaterialName  \t{phase['material_name']}\n")
        f.write("# Formula  \t\n")
        f.write("# Info  \t\n")

        # Symmetry
        f.write(f"# Symmetry              {phase['symmetry']}\n")

        # Lattice constants
        lc = phase["lattice_constants"]
        f.write(
            f"# LatticeConstants      "
            f"{lc[0]:.3f} {lc[1]:.3f} {lc[2]:.3f}  "
            f"{lc[3]:.3f}  {lc[4]:.3f}  {lc[5]:.3f}\n"
        )

        # Number of families
        f.write("# NumberFamilies        0\n")

        # Elastic constants (placeholder zeros)
        for _ in range(6):
            f.write(
                "# ElasticConstants \t"
                "0.000000 0.000000 0.000000 "
                "0.000000 0.000000 0.000000\n"
            )

        # Categories
        f.write("# Categories1 1 1 1 1\n")
        f.write("#\n")

    def _write_data(self, f: TextIO) -> None:
        """Write data section."""
        for row in self.data:
            # Format: Euler1 Euler2 Euler3 X Y IQ CI Phase Edge FIT
            # Euler angles in radians (4 decimals)
            # X, Y positions (4 decimals)
            # IQ as integer, CI as float (4 decimals)
            # Phase, Edge as integers
            # FIT (4 decimals)
            f.write(
                f"{row[0]:0.4f}\t{row[1]:0.4f}\t{row[2]:0.4f}\t"
                f"{row[3]:0.4f}\t{row[4]:0.4f}\t"
                f"{int(row[5])}\t{row[6]:0.4f}\t"
                f"{int(row[7])}\t{int(row[8])}\t"
                f"{row[9]:0.4f}\n"
            )

    def get_summary(self) -> str:
        """
        Get summary of the ANG file.

        Returns:
            String summary of the file contents.
        """
        grid = self.header["grid"]
        num_phases = len(self.header["phases"])
        num_points = len(self.data)

        summary = f"ANG File Summary:\n"
        summary += f"  Grid: {grid['n_cols']} x {grid['n_rows']}\n"
        summary += (
            f"  Step size: {grid['x_step']:.3f} x "
            f"{grid['y_step']:.3f}\n"
        )
        summary += f"  Total points: {num_points}\n"
        summary += f"  Number of phases: {num_phases}\n"

        for phase in self.header["phases"]:
            summary += (
                f"    Phase {phase['phase_number']}: "
                f"{phase['material_name']}\n"
            )

        return summary

