"""
Ontology Validator - Validation utilities.

Provides validation strategies for ontology consistency checking.
Follows Single Responsibility and Open/Closed Principles.
"""

from typing import List, Dict, Any
from datetime import datetime


class ValidationResult:
    """Represents a validation result."""
    
    def __init__(self, is_valid: bool, message: str, 
                 severity: str = "error", details: Dict[str, Any] = None):
        self.is_valid = is_valid
        self.message = message
        self.severity = severity  # error, warning, info
        self.details = details or {}
        self.timestamp = datetime.now().isoformat()
    
    def __str__(self) -> str:
        status = "✓" if self.is_valid else "✗"
        return f"[{status}] {self.severity.upper()}: {self.message}"
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'is_valid': self.is_valid,
            'message': self.message,
            'severity': self.severity,
            'details': self.details,
            'timestamp': self.timestamp
        }


class OntologyValidator:
    """
    Validator for ontology consistency and quality.
    
    Implements multiple validation rules following
    the Chain of Responsibility pattern.
    """
    
    def __init__(self):
        self._rules = []
        self._register_default_rules()
    
    def _register_default_rules(self) -> None:
        """Register default validation rules."""
        self._rules = [
            self._validate_unique_uris,
            self._validate_concept_labels,
            self._validate_relations,
            self._validate_hierarchy,
            self._validate_namespaces,
            self._validate_datatypes,
        ]
    
    def validate(self, ontology) -> List[ValidationResult]:
        """
        Run all validation rules on the ontology.
        
        Returns:
            List of ValidationResult objects
        """
        results = []
        
        for rule in self._rules:
            try:
                rule_results = rule(ontology)
                results.extend(rule_results)
            except Exception as e:
                results.append(ValidationResult(
                    is_valid=False,
                    message=f"Validation rule failed: {rule.__name__}",
                    severity="error",
                    details={'exception': str(e)}
                ))
        
        return results
    
    def validate_and_report(self, ontology) -> Dict[str, Any]:
        """
        Validate and generate a comprehensive report.
        
        Returns:
            Dictionary with validation summary and details
        """
        results = self.validate(ontology)
        
        errors = [r for r in results if not r.is_valid and r.severity == "error"]
        warnings = [r for r in results if not r.is_valid and r.severity == "warning"]
        infos = [r for r in results if r.severity == "info"]
        
        return {
            'is_valid': len(errors) == 0,
            'summary': {
                'total_checks': len(results),
                'passed': len([r for r in results if r.is_valid]),
                'errors': len(errors),
                'warnings': len(warnings),
                'info': len(infos)
            },
            'results': [r.to_dict() for r in results],
            'timestamp': datetime.now().isoformat()
        }
    
    def _validate_unique_uris(self, ontology) -> List[ValidationResult]:
        """Validate that all concept URIs are unique."""
        results = []
        
        concepts = ontology.get_concepts()
        uris = [c.get_uri() for c in concepts]
        
        seen = set()
        duplicates = set()
        
        for uri in uris:
            if uri in seen:
                duplicates.add(uri)
            seen.add(uri)
        
        if duplicates:
            results.append(ValidationResult(
                is_valid=False,
                message=f"Found {len(duplicates)} duplicate URIs",
                severity="error",
                details={'duplicates': list(duplicates)}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="All URIs are unique",
                severity="info"
            ))
        
        return results
    
    def _validate_concept_labels(self, ontology) -> List[ValidationResult]:
        """Validate that all concepts have labels."""
        results = []
        
        concepts_without_labels = []
        
        for concept in ontology.get_concepts():
            label = concept.get_label()
            if not label or label.strip() == "":
                concepts_without_labels.append(concept.get_uri())
        
        if concepts_without_labels:
            results.append(ValidationResult(
                is_valid=False,
                message=f"{len(concepts_without_labels)} concepts missing labels",
                severity="warning",
                details={'missing_labels': concepts_without_labels}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="All concepts have labels",
                severity="info"
            ))
        
        return results
    
    def _validate_relations(self, ontology) -> List[ValidationResult]:
        """Validate that all relations reference existing concepts."""
        results = []
        
        concept_uris = {c.get_uri() for c in ontology.get_concepts()}
        orphan_relations = []
        
        for relation in ontology.get_all_relations():
            subject_uri = relation.get_subject().get_uri()
            
            # Check if subject exists
            if subject_uri not in concept_uris:
                orphan_relations.append({
                    'relation': str(relation),
                    'missing': 'subject',
                    'uri': subject_uri
                })
            
            # Check if object exists (for object properties)
            obj = relation.get_object()
            if hasattr(obj, 'get_uri'):
                obj_uri = obj.get_uri()
                if obj_uri not in concept_uris:
                    orphan_relations.append({
                        'relation': str(relation),
                        'missing': 'object',
                        'uri': obj_uri
                    })
        
        if orphan_relations:
            results.append(ValidationResult(
                is_valid=False,
                message=f"Found {len(orphan_relations)} relations with missing references",
                severity="error",
                details={'orphan_relations': orphan_relations}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="All relations reference valid concepts",
                severity="info"
            ))
        
        return results
    
    def _validate_hierarchy(self, ontology) -> List[ValidationResult]:
        """Validate concept hierarchy for cycles."""
        results = []
        
        def has_cycle(concept, visited, rec_stack):
            uri = concept.get_uri()
            visited.add(uri)
            rec_stack.add(uri)
            
            for parent in concept.get_parent_concepts():
                parent_uri = parent.get_uri()
                if parent_uri not in visited:
                    if has_cycle(parent, visited, rec_stack):
                        return True
                elif parent_uri in rec_stack:
                    return True
            
            rec_stack.remove(uri)
            return False
        
        cycles_found = []
        visited = set()
        
        for concept in ontology.get_concepts():
            if concept.get_uri() not in visited:
                if has_cycle(concept, visited.copy(), set()):
                    cycles_found.append(concept.get_uri())
        
        if cycles_found:
            results.append(ValidationResult(
                is_valid=False,
                message=f"Circular hierarchy detected involving {len(cycles_found)} concepts",
                severity="error",
                details={'cycles': cycles_found}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="No circular hierarchies detected",
                severity="info"
            ))
        
        return results
    
    def _validate_namespaces(self, ontology) -> List[ValidationResult]:
        """Validate namespace consistency."""
        results = []
        
        namespace = ontology.get_namespace()
        concepts_with_wrong_ns = []
        
        for concept in ontology.get_concepts():
            uri = concept.get_uri()
            if not uri.startswith(namespace):
                concepts_with_wrong_ns.append({
                    'uri': uri,
                    'expected_prefix': namespace
                })
        
        if concepts_with_wrong_ns:
            results.append(ValidationResult(
                is_valid=False,
                message=f"{len(concepts_with_wrong_ns)} concepts have inconsistent namespaces",
                severity="warning",
                details={'inconsistent': concepts_with_wrong_ns}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="All concepts use consistent namespaces",
                severity="info"
            ))
        
        return results
    
    def _validate_datatypes(self, ontology) -> List[ValidationResult]:
        """Validate datatype property values."""
        results = []
        
        invalid_datatypes = []
        
        for relation in ontology.get_all_relations():
            if relation.get_relation_type() == "datatype_property":
                obj = relation.get_object()
                # Basic check - should be a string representing a datatype
                if isinstance(obj, str) and not obj.startswith("xsd:"):
                    if not any(obj.startswith(prefix) for prefix in 
                             ['http://www.w3.org/2001/XMLSchema#', 'xsd:']):
                        invalid_datatypes.append({
                            'relation': str(relation),
                            'value': obj
                        })
        
        if invalid_datatypes:
            results.append(ValidationResult(
                is_valid=False,
                message=f"{len(invalid_datatypes)} datatype properties may be invalid",
                severity="warning",
                details={'invalid': invalid_datatypes}
            ))
        else:
            results.append(ValidationResult(
                is_valid=True,
                message="Datatype properties appear valid",
                severity="info"
            ))
        
        return results
    
    def add_rule(self, rule_func) -> None:
        """Add a custom validation rule."""
        self._rules.append(rule_func)
    
    def clear_rules(self) -> None:
        """Clear all validation rules."""
        self._rules = []
