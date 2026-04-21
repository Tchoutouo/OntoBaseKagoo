"""
Factory pattern implementation for creating ontology components.

Following Factory Pattern and Dependency Inversion Principle.
Provides centralized creation of concepts, relations, and ontologies.
"""

from typing import Dict, Type, Any, Optional
from .interfaces import IConcept, IRelation, IOntology, IModule
from .base import BaseConcept, BaseRelation, BaseOntology


class OntologyFactory:
    """
    Factory class for creating ontology components.
    
    Implements Factory Method and Abstract Factory patterns.
    Provides flexible creation with configuration options.
    """
    
    _concept_registry: Dict[str, Type[IConcept]] = {}
    _relation_registry: Dict[str, Type[IRelation]] = {}
    _ontology_registry: Dict[str, Type[IOntology]] = {}
    
    @classmethod
    def register_concept(cls, name: str, concept_class: Type[IConcept]) -> None:
        """Register a custom concept class."""
        cls._concept_registry[name] = concept_class
    
    @classmethod
    def register_relation(cls, name: str, relation_class: Type[IRelation]) -> None:
        """Register a custom relation class."""
        cls._relation_registry[name] = relation_class
    
    @classmethod
    def register_ontology(cls, name: str, ontology_class: Type[IOntology]) -> None:
        """Register a custom ontology class."""
        cls._ontology_registry[name] = ontology_class
    
    @classmethod
    def create_concept(cls, uri: str, label: str, namespace: str = "", 
                      concept_type: str = "base", **kwargs) -> IConcept:
        """
        Create a concept using factory method.
        
        Args:
            uri: Unique identifier for the concept
            label: Human-readable label
            namespace: Namespace URI
            concept_type: Type of concept (uses registered classes)
            **kwargs: Additional properties
            
        Returns:
            IConcept instance
        """
        concept_class = cls._concept_registry.get(concept_type, BaseConcept)
        concept = concept_class(uri, label, namespace)
        
        # Add additional properties if provided
        for key, value in kwargs.items():
            concept.add_property(key, value)
        
        return concept
    
    @classmethod
    def create_relation(cls, subject: IConcept, predicate: str, obj: Any,
                       relation_type: str = "object_property",
                       relation_name: str = "base", **metadata) -> IRelation:
        """
        Create a relation using factory method.
        
        Args:
            subject: Subject concept
            predicate: Predicate/relation type
            obj: Object (concept or literal)
            relation_type: Type of relation
            relation_name: Name of registered relation class
            **metadata: Additional metadata
            
        Returns:
            IRelation instance
        """
        relation_class = cls._relation_registry.get(relation_name, BaseRelation)
        relation = relation_class(subject, predicate, obj, relation_type)
        
        # Add metadata
        for key, value in metadata.items():
            relation.add_metadata(key, value)
        
        return relation
    
    @classmethod
    def create_ontology(cls, name: str, namespace: str, version: str = "1.0",
                       ontology_type: str = "base") -> IOntology:
        """
        Create an ontology using factory method.
        
        Args:
            name: Ontology name
            namespace: Namespace URI
            version: Version string
            ontology_type: Type of ontology (uses registered classes)
            
        Returns:
            IOntology instance
        """
        ontology_class = cls._ontology_registry.get(ontology_type, BaseOntology)
        return ontology_class(name, namespace, version)
    
    @classmethod
    def create_module_ontology(cls, module: IModule) -> IOntology:
        """
        Create an ontology from a module.
        
        Uses Strategy pattern - delegates to module's build_ontology method.
        """
        return module.build_ontology()
    
    @classmethod
    def create_hierarchical_concept(cls, uri: str, label: str, 
                                   parent_uris: list = None,
                                   namespace: str = "") -> IConcept:
        """
        Create a concept with hierarchical relationships.
        
        Builder pattern for complex concept creation.
        """
        concept = cls.create_concept(uri, label, namespace)
        
        if parent_uris:
            # Note: Parents should be added after concept is added to ontology
            concept.add_property('_parent_uris', parent_uris)
        
        return concept


class ModularOntologyBuilder:
    """
    Builder pattern for constructing modular ontologies.
    
    Provides fluent interface for building complex ontology structures.
    """
    
    def __init__(self, name: str, namespace: str):
        self._name = name
        self._namespace = namespace
        self._version = "1.0"
        self._modules: list = []
        self._concepts: list = []
        self._relations: list = []
        self._prefixes: dict = {}
    
    def version(self, version: str) -> 'ModularOntologyBuilder':
        """Set ontology version."""
        self._version = version
        return self
    
    def add_module(self, module: IModule) -> 'ModularOntologyBuilder':
        """Add a module to the ontology."""
        self._modules.append(module)
        return self
    
    def add_concept(self, concept: IConcept) -> 'ModularOntologyBuilder':
        """Add a concept."""
        self._concepts.append(concept)
        return self
    
    def add_relation(self, relation: IRelation) -> 'ModularOntologyBuilder':
        """Add a relation."""
        self._relations.append(relation)
        return self
    
    def add_prefix(self, prefix: str, uri: str) -> 'ModularOntologyBuilder':
        """Add a namespace prefix."""
        self._prefixes[prefix] = uri
        return self
    
    def build(self) -> IOntology:
        """Build and return the final ontology."""
        ontology = OntologyFactory.create_ontology(
            self._name,
            self._namespace,
            self._version
        )
        
        # Add prefixes
        for prefix, uri in self._prefixes.items():
            ontology.add_prefix(prefix, uri)
        
        # Add concepts
        for concept in self._concepts:
            ontology.add_concept(concept)
        
        # Add relations
        for relation in self._relations:
            ontology.add_relation(relation)
        
        # Build and merge module ontologies
        for module in self._modules:
            module.initialize()
            module_ontology = module.build_ontology()
            ontology = ontology.merge(module_ontology)
        
        return ontology
