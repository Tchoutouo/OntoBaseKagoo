"""Modules package for ERP Ontology domain-specific ontologies."""

from .finance import FinanceModule
from .hr import HRModule
from .supply_chain import SupplyChainModule

__all__ = [
    'FinanceModule',
    'HRModule',
    'SupplyChainModule'
]
