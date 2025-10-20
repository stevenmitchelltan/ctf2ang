# Examples

This directory contains example usage and validation demonstrations.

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

