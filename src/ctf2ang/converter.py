"""
Converter module for CTF to ANG format conversion.

Handles the transformation of CTF data to ANG format, including
column mapping and crystallographic conversions.
"""

from typing import Dict, List, Any
import numpy as np


class CTFtoANGConverter:
    """Convert CTF EBSD data to ANG format."""

    # Space group to point group symmetry mapping
    # Based on common EBSD phases
    SPACE_GROUP_TO_SYMMETRY = {
        225: 43,  # Fe-FCC (Fm-3m) -> m-3m (cubic)
        229: 43,  # Fe-BCC (Im-3m) -> m-3m (cubic)
        194: 62,  # Ti-HCP (P63/mmc) -> 6/mmm (hexagonal)
        166: 62,  # Mg-HCP (R-3m) -> 6/mmm (hexagonal)
    }

    def __init__(self, ctf_data: Dict[str, Any]):
        """
        Initialize converter.

        Args:
            ctf_data: Parsed CTF data from CTFParser.
        """
        self.header = ctf_data["header"]
        self.phases = ctf_data["phases"]
        self.data = ctf_data["data"]
        self.column_names = ctf_data["column_names"]

    def convert(self) -> Dict[str, Any]:
        """
        Convert CTF data to ANG format.

        Returns:
            Dictionary with ANG header and data.
        """
        ang_header = self._build_ang_header()
        ang_data = self._convert_data()

        return {"header": ang_header, "data": ang_data}

    def _build_ang_header(self) -> Dict[str, Any]:
        """Build ANG file header."""
        header = {
            "tem_pix_per_um": 1.0,
            "x_star": 0.5,
            "y_star": 0.5,
            "z_star": 0.5,
            "working_distance": 0.0,
            "phases": [],
            "grid": {},
        }

        # Convert phase information
        for i, phase in enumerate(self.phases, start=1):
            ang_phase = {
                "phase_number": i,
                "material_name": phase["name"],
                "symmetry": self._get_symmetry_id(
                    phase["space_group"]
                ),
                "lattice_constants": [
                    phase["lattice_a"],
                    phase["lattice_b"],
                    phase["lattice_c"],
                    phase["alpha"],
                    phase["beta"],
                    phase["gamma"],
                ],
            }
            header["phases"].append(ang_phase)

        # Grid information
        x_step = self.header.get("XStep", 0.1)
        y_step = self.header.get("YStep", 0.1)
        x_cells = self.header.get("XCells", 0)
        y_cells = self.header.get("YCells", 0)

        header["grid"] = {
            "x_step": x_step,
            "y_step": y_step,
            "n_cols": x_cells,
            "n_rows": y_cells - 1,  # ANG uses n_rows = y_cells - 1
        }

        return header

    def _get_symmetry_id(self, space_group: int) -> int:
        """
        Convert space group to point group symmetry ID.

        Args:
            space_group: Space group number.

        Returns:
            Point group symmetry ID for ANG format.
        """
        return self.SPACE_GROUP_TO_SYMMETRY.get(space_group, 43)

    def _convert_data(self) -> np.ndarray:
        """
        Convert CTF data rows to ANG format.

        ANG format: [Euler1, Euler2, Euler3, X, Y, IQ, CI,
                     Phase, Edge, FIT]

        CTF columns: Phase, X, Y, Bands, Error, Euler1, Euler2,
                     Euler3, MAD, BC, BS
        """
        # Get column indices
        col_idx = {
            name: self.column_names.index(name)
            for name in self.column_names
        }

        n_points = len(self.data)
        ang_data = np.zeros((n_points, 10))

        # Extract columns from CTF data
        euler1 = self.data[:, col_idx["Euler1"]]
        euler2 = self.data[:, col_idx["Euler2"]]
        euler3 = self.data[:, col_idx["Euler3"]]
        x = self.data[:, col_idx["X"]]
        y = self.data[:, col_idx["Y"]]
        bc = self.data[:, col_idx["BC"]]  # Band Contrast -> IQ
        bs = self.data[:, col_idx["BS"]]  # Band Slope -> CI
        phase = self.data[:, col_idx["Phase"]]
        mad = self.data[:, col_idx["MAD"]]  # Mean Angular Deviation

        # Convert Euler angles from degrees to radians for ANG
        ang_data[:, 0] = np.radians(euler1)  # Euler1
        ang_data[:, 1] = np.radians(euler2)  # Euler2 (Phi)
        ang_data[:, 2] = np.radians(euler3)  # Euler3

        # Positions (keep as-is)
        ang_data[:, 3] = x  # X
        ang_data[:, 4] = y  # Y

        # Image Quality (IQ) = Band Contrast (BC)
        ang_data[:, 5] = bc

        # Confidence Index (CI) = Normalized Band Slope
        max_bs = np.max(bs) if np.max(bs) > 0 else 1.0
        ang_data[:, 6] = bs / max_bs

        # Phase ID
        ang_data[:, 7] = phase

        # Edge detection (not used in CTF, set to 1)
        ang_data[:, 8] = 1

        # Fit (FIT) = Mean Angular Deviation (MAD)
        ang_data[:, 9] = mad

        return ang_data

    def get_header_info(self) -> Dict[str, Any]:
        """
        Get formatted header information.

        Returns:
            Dictionary with header information for display.
        """
        return {
            "project": self.header.get("Prj", "Unknown"),
            "grid_size": (
                self.header.get("XCells", 0),
                self.header.get("YCells", 0),
            ),
            "step_size": (
                self.header.get("XStep", 0.0),
                self.header.get("YStep", 0.0),
            ),
            "num_phases": len(self.phases),
            "phases": [p["name"] for p in self.phases],
        }

