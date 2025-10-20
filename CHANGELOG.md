# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2025-10-20

### Added
- Initial release of ctf2ang Python converter
- CTF file parser supporting HKL/Oxford Instruments format
- Converter module for CTF to ANG format transformation
- ANG file writer supporting TSL/EDAX format
- Command-line interface for easy file conversion
- Python API for programmatic usage
- Support for multiple phases (Fe-BCC, Fe-FCC, etc.)
- Automatic grid parameter detection
- Comprehensive documentation (README with Quick Start)
- Example usage scripts
- Automated validation tools
- Unit tests for parser, converter, and writer
- MIT License

### Features
- Pure Python implementation (no MATLAB required)
- Minimal dependencies (only NumPy)
- Proper Euler angle conversion (degrees to radians)
- Column mapping: BC→IQ, BS→CI, MAD→FIT
- Space group to point group symmetry conversion
- Progress reporting for large files
- Validated with real EBSD data (137k+ data points)

### Limitations
- Assumes Bunge convention for Euler angles
- Limited space group mappings (common phases covered)
- Default pattern center values used

### Credits
- Inspired by ctf2angMTEX by Dr. Frank Niessen
- Original MATLAB implementation provided reference for conversion logic

## [Unreleased]

### Planned
- Additional space group mappings
- Support for other EBSD formats (HDF5, OXD)
- Batch conversion support
- GUI interface
- More comprehensive testing
- Performance optimizations for very large files

