"""
Ontology Serializer - Strategy Pattern Implementation.

Provides multiple serialization strategies for ontologies.
Follows Strategy Pattern and Open/Closed Principle.
"""

from typing import Protocol, Optional
import json
import xml.etree.ElementTree as ET
from datetime import datetime


class SerializationStrategy(Protocol):
    """Strategy interface for serialization."""
    
    def serialize(self, ontology) -> str:
        """Serialize ontology to string format."""
        pass
    
    def get_format_name(self) -> str:
        """Return the format name."""
        pass


class TurtleSerializer:
    """Turtle RDF format serializer."""
    
    def serialize(self, ontology) -> str:
        """Serialize to Turtle format."""
        return ontology.serialize(format='turtle')
    
    def get_format_name(self) -> str:
        return "turtle"


class JSONLDSerializer:
    """JSON-LD format serializer."""
    
    def serialize(self, ontology) -> str:
        """Serialize to JSON-LD format."""
        data = {
            "@context": {
                "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
                "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
                "owl": "http://www.w3.org/2002/07/owl#",
                "xsd": "http://www.w3.org/2001/XMLSchema#"
            },
            "@graph": []
        }
        
        # Add ontology metadata
        data["@graph"].append({
            "@id": ontology.get_namespace(),
            "@type": "owl:Ontology",
            "rdfs:label": ontology.get_name(),
            "owl:versionInfo": ontology._version if hasattr(ontology, '_version') else "1.0"
        })
        
        # Add concepts
        for concept in ontology.get_concepts():
            concept_data = {
                "@id": concept.get_uri(),
                "@type": "owl:Class",
                "rdfs:label": concept.get_label()
            }
            
            # Add properties
            props = concept.get_properties()
            for key, value in props.items():
                concept_data[key] = str(value)
            
            data["@graph"].append(concept_data)
        
        # Add relations
        for relation in ontology.get_all_relations():
            relation_data = {
                "@id": f"{relation.get_subject().get_uri()}_{relation.get_predicate()}",
                "@type": "owl:ObjectProperty" if relation.get_relation_type() == "object_property" else "owl:DatatypeProperty",
                "rdfs:domain": relation.get_subject().get_uri(),
                "rdfs:range": str(relation.get_object()) if not hasattr(relation.get_object(), 'get_uri') else relation.get_object().get_uri()
            }
            data["@graph"].append(relation_data)
        
        return json.dumps(data, indent=2, ensure_ascii=False)
    
    def get_format_name(self) -> str:
        return "json-ld"


class RDFXMLSerializer:
    """RDF/XML format serializer."""
    
    def serialize(self, ontology) -> str:
        """Serialize to RDF/XML format."""
        root = ET.Element("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}RDF")
        
        # Add namespaces
        namespaces = {
            'rdf': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#',
            'rdfs': 'http://www.w3.org/2000/01/rdf-schema#',
            'owl': 'http://www.w3.org/2002/07/owl#'
        }
        
        # Add ontology description
        ont_elem = ET.SubElement(root, "{http://www.w3.org/2002/07/owl#}Ontology")
        ont_elem.set("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about", ontology.get_namespace())
        
        label_elem = ET.SubElement(ont_elem, "{http://www.w3.org/2000/01/rdf-schema#}label")
        label_elem.text = ontology.get_name()
        
        # Add classes
        for concept in ontology.get_concepts():
            class_elem = ET.SubElement(root, "{http://www.w3.org/2002/07/owl#}Class")
            class_elem.set("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about", concept.get_uri())
            
            label_elem = ET.SubElement(class_elem, "{http://www.w3.org/2000/01/rdf-schema#}label")
            label_elem.text = concept.get_label()
        
        # Pretty print
        xml_str = ET.tostring(root, encoding='unicode')
        return '<?xml version="1.0" encoding="UTF-8"?>\n' + xml_str
    
    def get_format_name(self) -> str:
        return "rdf-xml"


class OntologySerializer:
    """
    Context class that uses serialization strategies.
    
    Follows Strategy Pattern - delegates to specific serializers.
    Open for extension (add new serializers), closed for modification.
    """
    
    _strategies = {
        'turtle': TurtleSerializer(),
        'json-ld': JSONLDSerializer(),
        'rdf-xml': RDFXMLSerializer(),
        'json': JSONLDSerializer()  # Alias
    }
    
    @classmethod
    def register_strategy(cls, name: str, strategy: SerializationStrategy) -> None:
        """Register a new serialization strategy."""
        cls._strategies[name.lower()] = strategy
    
    @classmethod
    def serialize(cls, ontology, format: str = 'turtle', 
                  output_file: Optional[str] = None) -> str:
        """
        Serialize ontology using specified format.
        
        Args:
            ontology: The ontology to serialize
            format: Output format (turtle, json-ld, rdf-xml)
            output_file: Optional file path to write output
            
        Returns:
            Serialized string
        """
        strategy = cls._strategies.get(format.lower())
        
        if not strategy:
            available = ', '.join(cls._strategies.keys())
            raise ValueError(f"Unknown format: {format}. Available: {available}")
        
        result = strategy.serialize(ontology)
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(result)
        
        return result
    
    @classmethod
    def get_supported_formats(cls) -> list:
        """Return list of supported formats."""
        return list(cls._strategies.keys())
