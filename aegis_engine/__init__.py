"""aegis_engine — one engine package for the UFE field work (built 29 Nov 2026 after the D2585-D2612 wiring review).
Layout: constants (single source of truth) · registry (fields as plug-in modules in a tree) · solvers (exact derivatives, adiabatic switch)
· compass (three vectors in parallel + voter = triple modular redundancy) · store (one run database, cache-first, self-registering) · fields/* · applications/*."""
from . import constants, registry, store, compass, solvers  # noqa
