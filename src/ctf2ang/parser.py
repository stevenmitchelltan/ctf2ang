"""
CTF file parser module.

Reads and parses EBSD CTF (Channel Text File) format from
HKL/Oxford Instruments.
"""

from typing import Dict, List, Tuple, Any
import numpy as np


class CTFParser:
    """Parser for CTF (Channel Text File) EBSD data format."""

    def __init__(self, filepath: str):
        """
        Initialize CTF parser.

        Args:
            filepath: Path to the CTF file to parse.
        """
        self.filepath = filepath
        self.header: Dict[str, Any] = {}
        self.phases: List[Dict[str, Any]] = []
        self.data: np.ndarray = np.array([])
        self.column_names: List[str] = []

    def parse(self) -> Dict[str, Any]:
        """
        Parse the CTF file.

        Returns:
            Dictionary containing header, phases, and data.
        """
        with open(self.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        line_idx = 0

        # Parse header
        line_idx = self._parse_header(lines, line_idx)

        # Parse phases
        line_idx = self._parse_phases(lines, line_idx)

        # Parse column names
        line_idx = self._parse_column_names(lines, line_idx)

        # Parse data
        self._parse_data(lines, line_idx)

        return {
            "header": self.header,
            "phases": self.phases,
            "data": self.data,
            "column_names": self.column_names,
        }

    def _parse_header(
        self, lines: List[str], start_idx: int
    ) -> int:
        """Parse CTF header section."""
        idx = start_idx

        # Skip first line (Channel Text File)
        idx += 1

        # Parse simple key-value pairs
        while idx < len(lines):
            line = lines[idx].strip()

            if line.startswith("Phases"):
                break

            if "\t" in line:
                parts = line.split("\t")
                key = parts[0]
                value = parts[1] if len(parts) > 1 else ""

                # Convert numeric values
                if key in ["XCells", "YCells"]:
                    self.header[key] = int(value)
                elif key in ["XStep", "YStep", "AcqE1", "AcqE2", "AcqE3"]:
                    self.header[key] = float(value)
                else:
                    self.header[key] = value
            idx += 1

        return idx

    def _parse_phases(
        self, lines: List[str], start_idx: int
    ) -> int:
        """Parse phase definitions."""
        idx = start_idx

        # Get number of phases
        if lines[idx].startswith("Phases"):
            num_phases = int(lines[idx].split("\t")[1])
            idx += 1

            # Parse each phase
            for _ in range(num_phases):
                phase_line = lines[idx].strip()
                parts = phase_line.split("\t")

                # Parse lattice parameters
                lattice = parts[0].split(";")
                angles = parts[1].split(";")

                phase = {
                    "name": parts[2],
                    "lattice_a": float(lattice[0]),
                    "lattice_b": float(lattice[1]),
                    "lattice_c": float(lattice[2]),
                    "alpha": float(angles[0]),
                    "beta": float(angles[1]),
                    "gamma": float(angles[2]),
                    "atomic_number": int(parts[3]),
                    "space_group": int(parts[4]),
                }

                self.phases.append(phase)
                idx += 1

        return idx

    def _parse_column_names(
        self, lines: List[str], start_idx: int
    ) -> int:
        """Parse data column names."""
        idx = start_idx

        # Find line starting with "Phase"
        while idx < len(lines):
            line = lines[idx].strip()
            if line.startswith("Phase\t"):
                self.column_names = line.split("\t")
                idx += 1
                break
            idx += 1

        return idx

    def _parse_data(self, lines: List[str], start_idx: int) -> None:
        """Parse data rows."""
        data_lines = []

        for idx in range(start_idx, len(lines)):
            line = lines[idx].strip()
            if not line:
                continue

            parts = line.split("\t")
            if len(parts) == len(self.column_names):
                # Convert to appropriate types
                row = []
                for i, val in enumerate(parts):
                    col_name = self.column_names[i]
                    if col_name in ["Phase", "Bands", "Error"]:
                        row.append(int(val))
                    else:
                        row.append(float(val))
                data_lines.append(row)

        self.data = np.array(data_lines)

    def get_column_index(self, column_name: str) -> int:
        """
        Get the index of a column by name.

        Args:
            column_name: Name of the column.

        Returns:
            Index of the column.
        """
        return self.column_names.index(column_name)

    def get_grid_dimensions(self) -> Tuple[int, int]:
        """
        Get grid dimensions (columns, rows).

        Returns:
            Tuple of (x_cells, y_cells).
        """
        return (self.header["XCells"], self.header["YCells"])

    def get_step_size(self) -> Tuple[float, float]:
        """
        Get step size in X and Y.

        Returns:
            Tuple of (x_step, y_step).
        """
        return (self.header["XStep"], self.header["YStep"])

