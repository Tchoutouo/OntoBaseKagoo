"""Core module for ERP Ontology framework."""

from .interfaces import IOntology, IConcept, IRelation, IModule
from .base import BaseOntology, BaseConcept, BaseRelation
from .factory import OntologyFactory

__all__ = [
    'IOntology',
    'IConcept', 
    'IRelation',
    'IModule',
    'BaseOntology',
    'BaseConcept',
    'BaseRelation',
    'OntologyFactory'
]
