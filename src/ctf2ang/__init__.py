"""
ctf2ang - Convert EBSD CTF files to ANG format.

A Python tool for converting HKL/Oxford Instruments CTF files to
TSL/EDAX ANG format for EBSD data analysis.

Inspired by ctf2angMTEX by Dr. Frank Niessen.
"""

__version__ = "1.0.0"
__author__ = "Steven Mitchell Tan"

from .parser import CTFParser
from .converter import CTFtoANGConverter
from .writer import ANGWriter

__all__ = ["CTFParser", "CTFtoANGConverter", "ANGWriter"]

