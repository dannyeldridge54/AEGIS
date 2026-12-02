import os
os.environ["SYMPY_GROUND_TYPES"] = "python"   # must precede any sympy import: python-flint switches sympy backends and breaks Poly.monoms(order=...)
