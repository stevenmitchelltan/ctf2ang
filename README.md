# ctf2ang

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/stevenmitchelltan/ctf2ang?style=social)](https://github.com/stevenmitchelltan/ctf2ang/stargazers)

A Python tool for converting EBSD (Electron Backscatter Diffraction) data 
from **CTF format** (HKL/Oxford Instruments) to **ANG format** 
(TSL/EDAX).

## Overview

This tool provides a lightweight, pure Python solution for CTF to ANG 
conversion without requiring MATLAB or the MTEX toolbox. It's designed 
for materials scientists and researchers working with EBSD data who need 
to convert between different vendor formats.

**Inspired by** [ctf2angMTEX](https://github.com/frankNiessen/ctf2ang) 
by Dr. Frank Niessen.

## Features

- ✅ Pure Python implementation (no MATLAB required)
- ✅ Minimal dependencies (only NumPy)
- ✅ Command-line interface for easy use
- ✅ Python API for integration into workflows
- ✅ Handles multiple phases
- ✅ Preserves crystallographic orientation data
- ✅ Automatic grid parameter detection

## Installation

### From GitHub

```bash
git clone https://github.com/stevenmitchelltan/ctf2ang.git
cd ctf2ang
pip install -e .
```

### Using pip (once published to PyPI)

```bash
pip install ctf2ang
```

### Development installation

```bash
git clone https://github.com/stevenmitchelltan/ctf2ang.git
cd ctf2ang
pip install -e ".[dev]"
```

## Quick Start

### Command Line

Convert a CTF file to ANG format:

```bash
ctf2ang input.ctf
```

Specify output filename:

```bash
ctf2ang input.ctf -o output.ang
```

Quiet mode (suppress output):

```bash
ctf2ang input.ctf --quiet
```

### Python API

```python
from ctf2ang import CTFParser, CTFtoANGConverter, ANGWriter

# Parse CTF file
parser = CTFParser("input.ctf")
ctf_data = parser.parse()

# Convert to ANG format
converter = CTFtoANGConverter(ctf_data)
ang_data = converter.convert()

# Write ANG file
writer = ANGWriter(ang_data)
writer.write("output.ang")

# Get summary
print(writer.get_summary())
```

## File Format Details

### CTF Format (Input)

Channel Text File format from HKL/Oxford Instruments containing:
- Header with scan parameters
- Phase definitions (lattice parameters, space groups)
- Data columns: Phase, X, Y, Bands, Error, Euler angles, MAD, BC, BS

### ANG Format (Output)

TSL/EDAX orientation file format containing:
- Header with scan and phase information
- Data columns: Euler angles (radians), X, Y, IQ, CI, Phase, Edge, FIT

### Column Mapping

| CTF Field | ANG Field | Conversion |
|-----------|-----------|------------|
| Euler1, Euler2, Euler3 | φ1, Φ, φ2 | Degrees → Radians |
| X, Y | X, Y | Direct copy |
| BC (Band Contrast) | IQ (Image Quality) | Direct copy |
| BS (Band Slope) | CI (Confidence Index) | Normalized by max |
| MAD (Mean Angular Deviation) | FIT | Direct copy |
| Phase | Phase | Direct copy |
| - | Edge | Always 1 |

## Coordinate System

The converter assumes:
- **X-axis**: East (right)
- **Z-axis**: Into plane
- **Euler angles**: Bunge convention (Z-X-Z rotation)

## Limitations

1. **Euler Angle Conventions**: The converter assumes Bunge convention. 
   Different EBSD software may use different conventions (Kocks, Roe, 
   etc.). MTEX handles these conversions automatically, but this tool 
   does not.

2. **Space Group Mapping**: The converter includes mappings for common 
   phases (Fe-BCC, Fe-FCC, Ti-HCP, etc.). Less common space groups 
   default to cubic symmetry (m-3m).

3. **Pattern Center**: Default pattern center values (0.5, 0.5, 0.5) 
   are used. Adjust these in the header if needed for your specific 
   detector setup.

## Validation

**Automated Validation:**
```bash
python examples/validate_conversion.py input.ctf output.ang
```

This validates:
- Data point count
- Euler angle conversion (degrees → radians)
- Position data preservation  
- Phase information
- Quality metric conversions (BC→IQ, BS→CI, MAD→FIT)

**Manual Validation:**
1. Load the ANG file in your EBSD analysis software
2. Compare orientation maps with the original CTF data
3. Check phase distributions and grain structures
4. Verify that misorientation angles are preserved

See [examples/VALIDATION.md](examples/VALIDATION.md) for detailed validation procedures.

## Project Structure

```
ctf2ang/
├── src/ctf2ang/
│   ├── __init__.py      # Package initialization
│   ├── parser.py        # CTF file parsing
│   ├── converter.py     # Conversion logic
│   ├── writer.py        # ANG file writing
│   └── cli.py           # Command-line interface
├── tests/               # Unit tests
├── examples/            # Examples and validation tools
│   ├── example_usage.py
│   ├── validate_conversion.py
│   ├── VALIDATION.md
│   └── EXAMPLE_VALIDATION.md
├── README.md            # This file
├── CHANGELOG.md         # Version history
├── CONTRIBUTING.md      # Contribution guide
├── LICENSE              # MIT License
├── requirements.txt     # Dependencies
└── pyproject.toml       # Package configuration
```

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure code follows PEP 8 (88 character line limit)
5. Submit a pull request

## Credits

This project is inspired by 
[ctf2angMTEX](https://github.com/frankNiessen/ctf2ang) 
by **Dr. Frank Niessen** (University of Wollongong, Australia).

The original MATLAB implementation provided the foundation for 
understanding the CTF to ANG conversion process.

## License

MIT License - see [LICENSE](LICENSE) file for details.

This project is independently developed but acknowledges the inspiration 
from ctf2angMTEX, which is also MIT licensed.

## Citation

If you use this tool in your research, please cite:

```
ctf2ang - Python CTF to ANG Converter
https://github.com/stevenmitchelltan/ctf2ang
Inspired by ctf2angMTEX by Dr. Frank Niessen
```

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check existing documentation
- Review the examples directory

## Version History

### 1.0.0 (2025)
- Initial release
- Basic CTF to ANG conversion
- Command-line interface
- Python API
- Support for multiple phases

## Related Projects

- [MTEX](https://mtex-toolbox.github.io/) - MATLAB toolbox for texture 
  analysis
- [ctf2angMTEX](https://github.com/frankNiessen/ctf2ang) - Original 
  MATLAB converter
- [pyEBSDIndex](https://github.com/USNavalResearchLaboratory/PyEBSDIndex) 
  - Python EBSD indexing

## Frequently Asked Questions

**Q: Why create this when MTEX exists?**

A: MTEX is excellent but requires MATLAB. This tool provides a 
lightweight, free alternative for simple format conversion.

**Q: Will the orientations be exactly the same?**

A: The Euler angles are copied directly, so orientations should match. 
However, different software may interpret Euler angle conventions 
differently.

**Q: Can I convert ANG back to CTF?**

A: Not with this tool. You could create a reverse converter using the 
same approach.

**Q: What about other EBSD formats (HDF5, OXD, etc.)?**

A: Currently only CTF is supported. Additional formats could be added 
in future versions.

