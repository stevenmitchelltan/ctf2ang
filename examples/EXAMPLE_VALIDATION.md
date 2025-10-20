# Example Validation Results

This demonstrates that ctf2ang produces accurate conversions.

## Test Dataset

**File:** BlancaBD Ferrite 0_3 strain Site 1 Map Data 3.ctf
- **Grid:** 428 × 321 cells (137,388 points)
- **Step:** 0.1 × 0.1 mm
- **Phases:** Fe-BCC and Fe-FCC

## Validation Results: ✅ ALL PASSED

```bash
$ python validate_conversion.py input.ctf output.ang

======================================================================
CTF to ANG Conversion Validation
======================================================================

1. Data Point Count:
   CTF: 137,388 points
   ANG: 137,388 points
   [PASS] Same number of data points

2. Euler Angle Conversion (degrees -> radians):
   [PASS] Euler angles converted correctly

3. Position Data (X, Y):
   [PASS] Position data preserved
   X range: 0.000 to 42.700
   Y range: 0.000 to 32.000

4. Phase Information:
   [PASS] Phase information preserved
   Phases present: [1]
     Phase 1: 104,103 points (75.8%)

5. Quality Metrics (BC->IQ, BS->CI, MAD->FIT):
   [PASS] BC -> IQ (Band Contrast -> Image Quality)
   [PASS] BS -> CI (normalized by max)
   Max BS: 185.0, Sample CI: 0.2811
   [PASS] MAD -> FIT (Mean Angular Deviation -> Fit)
   [PASS] Edge values set to 1

======================================================================
VALIDATION PASSED - All checks successful!
======================================================================
```

## Spot Check Example

**CTF line 52:**
```
1  0.2000  0.0000  6  0  234.86  39.58  56.03  0.9260  48  55
```

**ANG line 52:**
```
4.0990  0.6908  0.9780  0.2000  0.0000  48  0.2973  1  1  0.9260
```

**Verified:**
- ✅ Euler1: 234.86° = 4.0990 rad
- ✅ Euler2: 39.58° = 0.6908 rad  
- ✅ Euler3: 56.03° = 0.9780 rad
- ✅ Positions preserved (X=0.2, Y=0.0)
- ✅ BC→IQ: 48
- ✅ BS→CI: 55/185 = 0.2973 (normalized)
- ✅ MAD→FIT: 0.9260

## Conclusion

The converter accurately transforms all data fields according to 
the CTF to ANG specification.

For detailed validation procedures, see `VALIDATION.md` in the root directory.

