"""Persona 730 (v3.10.1789, Pete Spence 15 Dec 2026: contrast must be accessible every time): the Vital visual theme on each of the five base themes keeps every visible piece of text on the main screens at WCAG AA (4.5:1, 3:1 for large text). See contrast_lib.py."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from contrast_lib import *
f = Findings()
run_contrast(['midnight', 'aurora', 'carbon', 'slate', 'light'], ['vital'], f, wait=320)
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
