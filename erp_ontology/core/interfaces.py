"""
Interfaces for the ERP Ontology framework.

Following Interface Segregation Principle (ISP) and Dependency Inversion Principle (DIP).
These interfaces define contracts that all implementations must follow.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Set, Optional, Any
from datetime import datetime


class IConcept(ABC):
    """Interface representing an ontology concept/class."""
    
    @abstractmethod
    def get_uri(self) -> str:
        """Return the unique URI of the concept."""
        pass
    
    @abstractmethod
    def get_label(self) -> str:
        """Return human-readable label."""
        pass
    
    @abstractmethod
    def get_parent_concepts(self) -> List['IConcept']:
        """Return parent concepts (superclasses)."""
        pass
    
    @abstractmethod
    def get_child_concepts(self) -> List['IConcept']:
        """Return child concepts (subclasses)."""
        pass
    
    @abstractmethod
    def add_property(self, property_name: str, property_value: Any) -> None:
        """Add a data or object property to the concept."""
        pass
    
    @abstractmethod
    def get_properties(self) -> Dict[str, Any]:
        """Return all properties of the concept."""
        pass


class IRelation(ABC):
    """Interface representing a relationship between concepts."""
    
    @abstractmethod
    def get_subject(self) -> IConcept:
        """Return the subject of the relation."""
        pass
    
    @abstractmethod
    def get_predicate(self) -> str:
        """Return the predicate/relation type."""
        pass
    
    @abstractmethod
    def get_object(self) -> Any:
        """Return the object of the relation."""
        pass
    
    @abstractmethod
    def get_relation_type(self) -> str:
        """Return the type of relation (object property, data property, etc.)."""
        pass


class IOntology(ABC):
    """Interface for the main ontology container."""
    
    @abstractmethod
    def add_concept(self, concept: IConcept) -> None:
        """Add a concept to the ontology."""
        pass
    
    @abstractmethod
    def get_concept(self, uri: str) -> Optional[IConcept]:
        """Retrieve a concept by its URI."""
        pass
    
    @abstractmethod
    def remove_concept(self, uri: str) -> bool:
        """Remove a concept from the ontology."""
        pass
    
    @abstractmethod
    def add_relation(self, relation: IRelation) -> None:
        """Add a relation between concepts."""
        pass
    
    @abstractmethod
    def get_relations(self, concept_uri: str) -> List[IRelation]:
        """Get all relations for a specific concept."""
        pass
    
    @abstractmethod
    def query(self, sparql_query: str) -> List[Dict[str, Any]]:
        """Execute a SPARQL query on the ontology."""
        pass
    
    @abstractmethod
    def validate(self) -> List[str]:
        """Validate ontology consistency and return errors."""
        pass
    
    @abstractmethod
    def serialize(self, format: str = 'turtle') -> str:
        """Serialize ontology to specified RDF format."""
        pass
    
    @abstractmethod
    def merge(self, other: 'IOntology') -> 'IOntology':
        """Merge with another ontology."""
        pass


class IModule(ABC):
    """Interface for modular ontology components."""
    
    @abstractmethod
    def get_module_name(self) -> str:
        """Return the name of the module."""
        pass
    
    @abstractmethod
    def get_namespace(self) -> str:
        """Return the namespace URI for the module."""
        pass
    
    @abstractmethod
    def build_ontology(self) -> IOntology:
        """Build and return the module's ontology."""
        pass
    
    @abstractmethod
    def get_dependencies(self) -> List[str]:
        """Return list of dependent module names."""
        pass
    
    @abstractmethod
    def initialize(self) -> None:
        """Initialize the module."""
        pass
