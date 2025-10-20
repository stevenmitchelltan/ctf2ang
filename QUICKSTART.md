# Quick Start Guide

## Installation

1. Navigate to the project directory:
```bash
cd ctf2ang
```

2. Install the package:
```bash
pip install -e .
```

## Convert Your First File

### Using Command Line

Convert a CTF file (output will have the same name with .ang extension):
```bash
ctf2ang "path/to/your/file.ctf"
```

Convert with custom output name:
```bash
ctf2ang "input.ctf" -o "output.ang"
```

Quiet mode (no output):
```bash
ctf2ang "input.ctf" --quiet
```

### Using Python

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

# Print summary
print(writer.get_summary())
```

## Example

The tool successfully converted:
- **File**: BlancaBD Ferrite 0_3 strain Site 1 Map Data 3.ctf
- **Grid**: 428 x 321 cells
- **Step**: 0.1 x 0.1 mm
- **Phases**: 2 (Fe-BCC and Fe-FCC)
- **Data points**: 137,388
- **Conversion time**: < 5 seconds

## Verification

After conversion, load the .ang file in your EBSD analysis software:
- TSL OIM Analysis
- EDAX APEX
- MTEX (MATLAB)
- DREAM.3D

Compare the orientation maps with the original CTF data to verify 
accuracy.

## Troubleshooting

**Problem**: Module not found error
- **Solution**: Make sure you ran `pip install -e .` in the ctf2ang 
  directory

**Problem**: UnicodeEncodeError on Windows
- **Solution**: This has been fixed in the current version

**Problem**: Output file looks wrong
- **Solution**: Check that your input file is a valid CTF format. 
  The first line should be "Channel Text File"

## Next Steps

- See `README.md` for detailed documentation
- Check `examples/example_usage.py` for more usage examples
- Run `python tests/test_converter.py` to validate installation

