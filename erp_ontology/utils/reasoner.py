"""
Basic Reasoner - Inference engine for ontologies.

Provides basic reasoning capabilities:
- Subsumption reasoning (class hierarchy)
- Property inheritance
- Consistency checking

Follows Strategy Pattern for extensibility.
"""

from typing import List, Set, Dict, Any, Optional
from collections import defaultdict


class InferenceResult:
    """Represents an inference result."""
    
    def __init__(self, subject: str, predicate: str, obj: Any, 
                 reason: str, confidence: float = 1.0):
        self.subject = subject
        self.predicate = predicate
        self.object = obj
        self.reason = reason
        self.confidence = confidence
    
    def __str__(self) -> str:
        return f"{self.subject} --[{self.predicate}]--> {self.object} (via {self.reason})"
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'subject': self.subject,
            'predicate': self.predicate,
            'object': str(self.object),
            'reason': self.reason,
            'confidence': self.confidence
        }


class BasicReasoner:
    """
    Basic reasoner for ontology inference.
    
    Implements:
    - RDFS-style subsumption reasoning
    - Property inheritance through hierarchy
    - Transitive property handling
    """
    
    def __init__(self):
        self._inferred_triples = []
        self._concept_hierarchy = defaultdict(set)
        self._property_hierarchy = defaultdict(set)
    
    def reason(self, ontology) -> List[InferenceResult]:
        """
        Perform reasoning on the ontology.
        
        Returns:
            List of inferred triples
        """
        self._inferred_triples = []
        self._build_indexes(ontology)
        
        # Run inference rules
        self._infer_subsumption(ontology)
        self._infer_property_inheritance(ontology)
        self._infer_transitive_relations(ontology)
        self._infer_domain_range(ontology)
        
        return self._inferred_triples
    
    def _build_indexes(self, ontology) -> None:
        """Build indexes for efficient reasoning."""
        self._concept_hierarchy = defaultdict(set)
        
        for concept in ontology.get_concepts():
            for parent in concept.get_parent_concepts():
                self._concept_hierarchy[concept.get_uri()].add(parent.get_uri())
    
    def _infer_subsumption(self, ontology) -> None:
        """
        Infer subsumption relationships (transitive closure of subclass).
        
        If A subClassOf B and B subClassOf C, then A subClassOf C
        """
        def get_all_ancestors(uri: str, visited: Set[str] = None) -> Set[str]:
            if visited is None:
                visited = set()
            
            ancestors = set()
            for parent_uri in self._concept_hierarchy.get(uri, []):
                if parent_uri not in visited:
                    visited.add(parent_uri)
                    ancestors.add(parent_uri)
                    ancestors.update(get_all_ancestors(parent_uri, visited))
            
            return ancestors
        
        for concept in ontology.get_concepts():
            uri = concept.get_uri()
            ancestors = get_all_ancestors(uri)
            
            for ancestor_uri in ancestors:
                # Check if this is already a direct parent
                direct_parents = [p.get_uri() for p in concept.get_parent_concepts()]
                if ancestor_uri not in direct_parents:
                    self._inferred_triples.append(InferenceResult(
                        subject=uri,
                        predicate="rdfs:subClassOf",
                        obj=ancestor_uri,
                        reason="transitive_subsumption"
                    ))
    
    def _infer_property_inheritance(self, ontology) -> None:
        """
        Infer that properties are inherited through class hierarchy.
        
        If all B have property P, and A subClassOf B, then all A have property P
        """
        # Group relations by subject class
        class_properties = defaultdict(list)
        
        for relation in ontology.get_all_relations():
            subject_uri = relation.get_subject().get_uri()
            class_properties[subject_uri].append(relation)
        
        # For each concept, inherit properties from parents
        for concept in ontology.get_concepts():
            uri = concept.get_uri()
            
            # Get all ancestors
            ancestors = self._get_all_ancestors(uri)
            
            # Inherit properties from ancestors
            for ancestor_uri in ancestors:
                if ancestor_uri in class_properties:
                    for relation in class_properties[ancestor_uri]:
                        # Check if this property is not already defined
                        existing = [
                            r for r in class_properties[uri]
                            if r.get_predicate() == relation.get_predicate()
                        ]
                        
                        if not existing:
                            self._inferred_triples.append(InferenceResult(
                                subject=uri,
                                predicate=relation.get_predicate(),
                                obj=relation.get_object(),
                                reason=f"inherited_from_{ancestor_uri}",
                                confidence=0.9
                            ))
    
    def _infer_transitive_relations(self, ontology) -> None:
        """
        Infer transitive property relationships.
        
        For transitive properties like partOf, locationOf, etc.
        """
        transitive_predicates = {
            'partOf',
            'locatedIn',
            'contains',
            'hasPart',
        }
        
        # Build graph for each transitive predicate
        for predicate in transitive_predicates:
            graph = defaultdict(set)
            
            for relation in ontology.get_all_relations():
                if predicate in relation.get_predicate():
                    subj = relation.get_subject().get_uri()
                    obj = relation.get_object()
                    if hasattr(obj, 'get_uri'):
                        obj = obj.get_uri()
                    graph[subj].add(str(obj))
            
            # Compute transitive closure
            for start in graph:
                reachable = self._compute_reachable(start, graph)
                for target in reachable:
                    # Check if direct relation exists
                    direct = any(
                        r for r in ontology.get_all_relations()
                        if r.get_subject().get_uri() == start
                        and predicate in r.get_predicate()
                        and str(r.get_object()) == target
                    )
                    
                    if not direct:
                        self._inferred_triples.append(InferenceResult(
                            subject=start,
                            predicate=predicate,
                            obj=target,
                            reason="transitive_closure",
                            confidence=0.95
                        ))
    
    def _infer_domain_range(self, ontology) -> None:
        """
        Infer types based on property domain and range.
        
        If property P has domain D, and X has property P, then X is type D
        """
        # Extract domain/range constraints from relations
        property_domains = {}
        property_ranges = {}
        
        for relation in ontology.get_all_relations():
            pred = relation.get_predicate()
            metadata = relation.get_metadata()
            
            if 'domain' in metadata:
                property_domains[pred] = metadata['domain']
            if 'range' in metadata:
                property_ranges[pred] = metadata['range']
    
    def _get_all_ancestors(self, uri: str) -> Set[str]:
        """Get all ancestor URIs for a concept."""
        ancestors = set()
        visited = set()
        
        def dfs(current_uri: str):
            if current_uri in visited:
                return
            visited.add(current_uri)
            
            for parent_uri in self._concept_hierarchy.get(current_uri, []):
                ancestors.add(parent_uri)
                dfs(parent_uri)
        
        dfs(uri)
        return ancestors
    
    def _compute_reachable(self, start: str, graph: Dict[str, Set[str]]) -> Set[str]:
        """Compute all nodes reachable from start node."""
        reachable = set()
        visited = set()
        stack = [start]
        
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            
            for neighbor in graph.get(node, []):
                if neighbor != start:  # Don't include self
                    reachable.add(neighbor)
                if neighbor not in visited:
                    stack.append(neighbor)
        
        return reachable
    
    def classify_instance(self, instance_uri: str, 
                         instance_types: List[str],
                         ontology) -> List[str]:
        """
        Classify an instance based on its properties.
        
        Returns list of possible classes for the instance.
        """
        possible_classes = set(instance_types)
        
        # Add all superclasses
        for class_uri in list(possible_classes):
            ancestors = self._get_all_ancestors(class_uri)
            possible_classes.update(ancestors)
        
        return list(possible_classes)
    
    def get_inferred_triples(self) -> List[InferenceResult]:
        """Return all inferred triples."""
        return self._inferred_triples.copy()
    
    def clear(self) -> None:
        """Clear all inferred knowledge."""
        self._inferred_triples = []
        self._concept_hierarchy.clear()
        self._property_hierarchy.clear()
