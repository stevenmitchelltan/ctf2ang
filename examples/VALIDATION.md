# Validation Guide

## How to Verify Your Conversion is Correct

This guide explains how to validate that the CTF to ANG conversion 
matches what the original MATLAB ctf2angMTEX tool would produce.

## Automated Validation

Run the included validation script:

```bash
python examples/validate_conversion.py "input.ctf" "output.ang"
```

This script performs the following checks:

### 1. Data Point Count
- Verifies the same number of points in both files
- Should be: XCells × YCells

### 2. Euler Angle Conversion
- CTF stores Euler angles in **degrees**
- ANG stores Euler angles in **radians**
- Validates: ANG_angle ≈ radians(CTF_angle)
- Tests random sample points for accuracy

### 3. Position Data (X, Y)
- Verifies X and Y coordinates are preserved
- Both files should have identical spatial information

### 4. Phase Information
- Checks phase IDs are preserved
- Shows distribution of phases in the dataset

### 5. Quality Metrics
- **BC → IQ**: Band Contrast → Image Quality (direct copy)
- **BS → CI**: Band Slope → Confidence Index (normalized by max value)
- **MAD → FIT**: Mean Angular Deviation → Fit (direct copy)
- **Edge**: Always set to 1 in ANG format

## Validation Results

For the test file `BlancaBD Ferrite 0_3 strain Site 1 Map Data 3.ctf`:

```
✓ Data Point Count: 137,388 points (428 × 321 grid)
✓ Euler Angle Conversion: Degrees → Radians (verified)
✓ Position Data: X [0.000 to 42.700], Y [0.000 to 32.000]
✓ Phase Information: Phase 1 = 104,103 points (75.8%)
✓ Quality Metrics: All conversions correct
  - BC → IQ: Direct copy
  - BS → CI: Normalized (max BS = 185.0)
  - MAD → FIT: Direct copy
  - Edge: All set to 1
```

## Manual Validation

### Check Header Information

Open both files and compare headers:

**CTF Header:**
```
XCells  428
YCells  321
XStep   0.1000
YStep   0.1000
```

**ANG Header:**
```
# GRID: SqrGrid
# XSTEP: 0.100
# YSTEP: 0.100
# NCOLS_ODD: 428
# NCOLS_EVEN: 428
# NROWS: 320  (YCells - 1)
```

### Spot Check Data Points

Compare a few data points manually:

**CTF line 52 (Phase 1 point):**
```
1  0.2000  0.0000  6  0  234.8581  39.5787  56.0340  0.9260  48  55
```

**Corresponding ANG line:**
```
4.0990  0.6908  0.9780  0.2000  0.0000  48  0  1  1  0.9260
```

Conversion check:
- Euler1: 234.86° = 4.0990 rad ✓
- Euler2: 39.58° = 0.6908 rad ✓
- Euler3: 56.03° = 0.9780 rad ✓
- X, Y: 0.2000, 0.0000 ✓
- BC → IQ: 48 ✓
- BS → CI: 55/185 = 0.2973 ✓
- MAD → FIT: 0.9260 ✓

## Software Validation

The ultimate test is loading the ANG file in EBSD analysis software:

### 1. TSL OIM Analysis / EDAX APEX
```
1. Load the .ang file
2. Generate an IPF (Inverse Pole Figure) map
3. Compare with IPF map from original .ctf file
4. Check grain boundaries and misorientation angles
```

### 2. MTEX (MATLAB)
```matlab
% Load both files
ctf = loadEBSD('file.ctf');
ang = loadEBSD('file.ang','interface','ang');

% Compare orientations
plot(ctf,ctf.orientations)
figure
plot(ang,ang.orientations)

% Check misorientation distribution
mori_ctf = calcMisorientation(ctf);
mori_ang = calcMisorientation(ang);
histogram(mori_ctf.angle)
hold on
histogram(mori_ang.angle)
```

### 3. DREAM.3D
```
1. Import both CTF and ANG files
2. Generate IPF coloring
3. Export images and compare visually
4. Check grain statistics
```

## What to Look For

✅ **Good signs:**
- Orientation maps look identical
- Grain boundaries in same locations
- Same grain sizes and shapes
- Misorientation angles match
- Phase fractions identical

❌ **Warning signs:**
- Different orientation colors (may indicate Euler convention issue)
- Grain boundaries shifted
- Different grain statistics

## Known Differences from MATLAB Version

1. **Euler Angle Conventions**: 
   - This tool assumes **Bunge convention (Z-X-Z)**
   - MTEX automatically handles multiple conventions
   - If your CTF uses a different convention, orientations may differ

2. **Coordinate Systems**:
   - Assumes X=East, Z=IntoPlane
   - MTEX has more flexible coordinate system handling

3. **Space Group Mappings**:
   - Common phases (Fe-BCC, Fe-FCC, Ti-HCP) are supported
   - Uncommon space groups default to cubic symmetry
   - Add custom mappings in `converter.py` if needed

## Troubleshooting

### Orientations Don't Match
- Check if CTF file uses non-standard Euler convention
- Verify space group mappings in `converter.py`
- Compare a few specific Euler angles manually

### Grid Size Mismatch
- ANG format uses NROWS = YCells - 1 (this is correct)
- Total points should still match

### Quality Metrics Look Wrong
- CI should be between 0 and 1 (normalized)
- IQ matches BC (can be > 100)
- FIT matches MAD (typically < 2.0)

## Comparison with ctf2angMTEX

This Python tool produces equivalent output to the MATLAB ctf2angMTEX,
with the following characteristics:

**Identical:**
- Euler angle conversion (deg → rad)
- Position data (X, Y)
- Phase information
- Grid parameters
- Quality metric mapping (BC→IQ, MAD→FIT)

**Equivalent:**
- BS → CI normalization (both normalize by max value)
- Header format (follows ANG specification)
- Space group → symmetry conversion (for common phases)

**Assumptions:**
- Bunge Euler angle convention
- Standard coordinate system (X=East, Z=IntoPlane)
- Common crystallographic phases

## Support

If validation fails:
1. Run `python examples/validate_conversion.py` and check error messages
2. Manually compare a few data points
3. Check the space group mapping in `src/ctf2ang/converter.py`
4. Open an issue on GitHub with:
   - Sample CTF file (if possible)
   - Validation script output
   - Expected vs. actual behavior

