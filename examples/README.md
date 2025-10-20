# Examples

This directory contains example usage and validation tools.

## Files

### `example_usage.py`
Demonstrates how to use the ctf2ang library in Python code:
- Simple conversion workflow
- Detailed file inspection
- Error handling

**Usage:**
```bash
python examples/example_usage.py
```

### `validate_conversion.py`
Automated validation script to verify conversion accuracy:
- Compares CTF and ANG files point-by-point
- Checks Euler angles, positions, phases, quality metrics
- Provides detailed pass/fail report

**Usage:**
```bash
python examples/validate_conversion.py input.ctf output.ang
```

### `VALIDATION.md`
Comprehensive guide to validating conversions:
- How to use the validation script
- Manual verification methods
- Using EBSD software (MTEX, OIM, DREAM.3D)
- Troubleshooting tips

### `EXAMPLE_VALIDATION.md`
Shows validation results from converting a real EBSD dataset:
- 137,388 data points
- 428 × 321 grid
- Fe-BCC and Fe-FCC phases

This serves as proof that the converter produces accurate results.

## Running Examples

To run the examples, make sure ctf2ang is installed:

```bash
pip install -e .
```

Then place a CTF file in the examples directory and run:

```bash
python example_usage.py
```

