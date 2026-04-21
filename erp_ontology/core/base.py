"""
Base implementations of core ontology classes.

Following Open/Closed Principle (OCP) - open for extension, closed for modification.
These classes implement the interfaces and provide reusable base functionality.
"""

from typing import Dict, List, Set, Optional, Any
from datetime import datetime
from .interfaces import IConcept, IRelation, IOntology


class BaseConcept(IConcept):
    """
    Base implementation of IConcept using Builder Pattern for flexible construction.
    
    Represents an ontology concept/class with properties and relationships.
    """
    
    def __init__(self, uri: str, label: str, namespace: str = ""):
        self._uri = uri
        self._label = label
        self._namespace = namespace
        self._parent_concepts: List[IConcept] = []
        self._child_concepts: List[IConcept] = []
        self._properties: Dict[str, Any] = {}
        self._annotations: Dict[str, str] = {
            'created': datetime.now().isoformat(),
            'modified': datetime.now().isoformat()
        }
    
    def get_uri(self) -> str:
        return self._uri
    
    def get_label(self) -> str:
        return self._label
    
    def get_parent_concepts(self) -> List[IConcept]:
        return self._parent_concepts.copy()
    
    def get_child_concepts(self) -> List[IConcept]:
        return self._child_concepts.copy()
    
    def add_property(self, property_name: str, property_value: Any) -> None:
        self._properties[property_name] = property_value
        self._annotations['modified'] = datetime.now().isoformat()
    
    def get_properties(self) -> Dict[str, Any]:
        return self._properties.copy()
    
    def add_parent(self, parent: IConcept) -> None:
        """Add a parent concept (superclass)."""
        if parent not in self._parent_concepts:
            self._parent_concepts.append(parent)
            if self not in parent.get_child_concepts():
                parent._child_concepts.append(self)
    
    def add_child(self, child: IConcept) -> None:
        """Add a child concept (subclass)."""
        if child not in self._child_concepts:
            self._child_concepts.append(child)
            if self not in child.get_parent_concepts():
                child._parent_concepts.append(self)
    
    def add_annotation(self, key: str, value: str) -> None:
        """Add metadata annotation to the concept."""
        self._annotations[key] = value
    
    def get_annotations(self) -> Dict[str, str]:
        """Return all annotations."""
        return self._annotations.copy()
    
    def __str__(self) -> str:
        return f"Concept({self._label}: {self._uri})"
    
    def __repr__(self) -> str:
        return self.__str__()
    
    def __eq__(self, other) -> bool:
        if isinstance(other, BaseConcept):
            return self._uri == other._uri
        return False
    
    def __hash__(self) -> int:
        return hash(self._uri)


class BaseRelation(IRelation):
    """
    Base implementation of IRelation.
    
    Represents a relationship between two concepts or a concept and a literal value.
    """
    
    def __init__(self, subject: IConcept, predicate: str, obj: Any, 
                 relation_type: str = "object_property"):
        self._subject = subject
        self._predicate = predicate
        self._object = obj
        self._relation_type = relation_type
        self._metadata: Dict[str, Any] = {}
    
    def get_subject(self) -> IConcept:
        return self._subject
    
    def get_predicate(self) -> str:
        return self._predicate
    
    def get_object(self) -> Any:
        return self._object
    
    def get_relation_type(self) -> str:
        return self._relation_type
    
    def add_metadata(self, key: str, value: Any) -> None:
        """Add metadata to the relation (e.g., confidence, source)."""
        self._metadata[key] = value
    
    def get_metadata(self) -> Dict[str, Any]:
        """Return relation metadata."""
        return self._metadata.copy()
    
    def __str__(self) -> str:
        return f"Relation({self._subject.get_label()} --[{self._predicate}]--> {self._object})"
    
    def __repr__(self) -> str:
        return self.__str__()


class BaseOntology(IOntology):
    """
    Base implementation of IOntology using composite pattern.
    
    Main container for concepts and relations with support for:
    - SPARQL-like queries
    - Validation
    - Serialization
    - Merging
    """
    
    def __init__(self, name: str, namespace: str, version: str = "1.0"):
        self._name = name
        self._namespace = namespace
        self._version = version
        self._concepts: Dict[str, IConcept] = {}
        self._relations: List[IRelation] = []
        self._prefixes: Dict[str, str] = {}
        self._metadata: Dict[str, Any] = {
            'created': datetime.now().isoformat(),
            'modified': datetime.now().isoformat(),
            'author': 'ERP Ontology System'
        }
        
        # Add default prefixes
        self.add_prefix('rdf', 'http://www.w3.org/1999/02/22-rdf-syntax-ns#')
        self.add_prefix('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
        self.add_prefix('owl', 'http://www.w3.org/2002/07/owl#')
        self.add_prefix('xsd', 'http://www.w3.org/2001/XMLSchema#')
    
    def add_concept(self, concept: IConcept) -> None:
        """Add a concept to the ontology (Single Responsibility)."""
        uri = concept.get_uri()
        if uri not in self._concepts:
            self._concepts[uri] = concept
            self._metadata['modified'] = datetime.now().isoformat()
    
    def get_concept(self, uri: str) -> Optional[IConcept]:
        """Retrieve a concept by URI."""
        return self._concepts.get(uri)
    
    def remove_concept(self, uri: str) -> bool:
        """Remove a concept and its associated relations."""
        if uri in self._concepts:
            del self._concepts[uri]
            # Remove relations involving this concept
            self._relations = [
                r for r in self._relations 
                if r.get_subject().get_uri() != uri
            ]
            self._metadata['modified'] = datetime.now().isoformat()
            return True
        return False
    
    def add_relation(self, relation: IRelation) -> None:
        """Add a relation between concepts."""
        self._relations.append(relation)
        self._metadata['modified'] = datetime.now().isoformat()
    
    def get_relations(self, concept_uri: str) -> List[IRelation]:
        """Get all relations for a specific concept."""
        return [
            r for r in self._relations 
            if r.get_subject().get_uri() == concept_uri
        ]
    
    def get_all_relations(self) -> List[IRelation]:
        """Get all relations in the ontology."""
        return self._relations.copy()
    
    def query(self, sparql_query: str) -> List[Dict[str, Any]]:
        """
        Execute a simplified SPARQL-like query.
        For production, integrate with rdflib or similar.
        """
        # Simplified query engine - extend for full SPARQL support
        results = []
        
        # Basic pattern matching (simplified)
        if 'SELECT' in sparql_query.upper():
            # Parse and execute basic SELECT queries
            results = self._execute_select_query(sparql_query)
        
        return results
    
    def _execute_select_query(self, query: str) -> List[Dict[str, Any]]:
        """Execute a basic SELECT query (simplified implementation)."""
        results = []
        
        # Simple pattern: SELECT ?s ?p ?o WHERE { ?s ?p ?o }
        if '?s' in query and '?p' in query and '?o' in query:
            for relation in self._relations:
                results.append({
                    's': relation.get_subject().get_uri(),
                    'p': relation.get_predicate(),
                    'o': str(relation.get_object())
                })
        
        return results
    
    def validate(self) -> List[str]:
        """
        Validate ontology consistency.
        Returns list of validation errors/warnings.
        """
        errors = []
        
        # Check for duplicate URIs
        uris = [c.get_uri() for c in self._concepts.values()]
        if len(uris) != len(set(uris)):
            errors.append("Duplicate URIs detected")
        
        # Check for orphan relations
        for relation in self._relations:
            subject_uri = relation.get_subject().get_uri()
            if subject_uri not in self._concepts:
                errors.append(f"Relation with missing subject: {subject_uri}")
        
        # Check for circular hierarchies (simplified)
        for concept in self._concepts.values():
            if self._has_circular_hierarchy(concept, set()):
                errors.append(f"Circular hierarchy detected for: {concept.get_uri()}")
        
        return errors
    
    def _has_circular_hierarchy(self, concept: IConcept, visited: Set[str]) -> bool:
        """Check if there's a circular hierarchy."""
        uri = concept.get_uri()
        if uri in visited:
            return True
        
        visited.add(uri)
        
        for parent in concept.get_parent_concepts():
            if self._has_circular_hierarchy(parent, visited.copy()):
                return True
        
        return False
    
    def serialize(self, format: str = 'turtle') -> str:
        """Serialize ontology to RDF format."""
        # In production, use rdflib for proper serialization
        output = []
        output.append(f"# Ontology: {self._name}")
        output.append(f"# Namespace: {self._namespace}")
        output.append(f"# Version: {self._version}")
        output.append("")
        
        if format.lower() == 'turtle':
            # Generate Turtle format
            for prefix, uri in self._prefixes.items():
                output.append(f"@prefix {prefix}: <{uri}> .")
            
            output.append("")
            
            for concept in self._concepts.values():
                output.append(f"<{concept.get_uri()}> a owl:Class ;")
                output.append(f"    rdfs:label \"{concept.get_label()}\" .")
                output.append("")
            
            for relation in self._relations:
                subj = relation.get_subject().get_uri()
                pred = relation.get_predicate()
                obj = relation.get_object()
                if hasattr(obj, 'get_uri'):
                    obj = obj.get_uri()
                output.append(f"<{subj}> <{pred}> <{obj}> .")
        
        return "\n".join(output)
    
    def merge(self, other: IOntology) -> IOntology:
        """Merge with another ontology."""
        merged = BaseOntology(
            f"{self._name}_merged_{other._name}",
            self._namespace,
            f"{self._version}_merged"
        )
        
        # Copy all concepts from both ontologies
        for concept in self._concepts.values():
            merged.add_concept(concept)
        
        for concept in other._concepts.values():
            merged.add_concept(concept)
        
        # Copy all relations
        for relation in self._relations:
            merged.add_relation(relation)
        
        for relation in other.get_all_relations():
            merged.add_relation(relation)
        
        return merged
    
    def add_prefix(self, prefix: str, uri: str) -> None:
        """Add a namespace prefix."""
        self._prefixes[prefix] = uri
    
    def get_concepts(self) -> List[IConcept]:
        """Get all concepts."""
        return list(self._concepts.values())
    
    def get_name(self) -> str:
        """Get ontology name."""
        return self._name
    
    def get_namespace(self) -> str:
        """Get ontology namespace."""
        return self._namespace
    
    def __len__(self) -> int:
        return len(self._concepts)
    
    def __str__(self) -> str:
        return f"Ontology({self._name}, {len(self._concepts)} concepts)"
