"""The repo-wide module contract, units, solver wrapper and coupling helper.

See CONTRACT.md. Nothing in here is specific to one layer; each layer lives under modules/ and is
brought into the contract by a wrapper in core/wrappers/.
"""
from .module import Module, Parameter, Quantity
from .units import UnitError, convert, factor, same_dimension

__all__ = ["Module", "Parameter", "Quantity", "UnitError", "convert", "factor", "same_dimension"]
