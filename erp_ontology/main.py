"""
Main entry point for ERP Ontology framework.

Demonstrates usage of the modular ontology system.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from core.factory import OntologyFactory, ModularOntologyBuilder
from modules.finance import FinanceModule
from modules.hr import HRModule
from modules.supply_chain import SupplyChainModule
from utils.serializer import OntologySerializer
from utils.validator import OntologyValidator
from utils.reasoner import BasicReasoner


def main():
    """Main demonstration function."""
    print("\n" + "=" * 70)
    print("ERP ONTOLOGY FRAMEWORK - DEMONSTRATION")
    print("=" * 70)
    
    # 1. Build modular ontologies using Builder pattern
    print("\n[1] Building Modular Ontologies...")
    print("-" * 70)
    
    finance_module = FinanceModule()
    hr_module = HRModule()
    supply_chain_module = SupplyChainModule()
    
    finance_ontology = finance_module.build_ontology()
    hr_ontology = hr_module.build_ontology()
    sc_ontology = supply_chain_module.build_ontology()
    
    print(f"✓ Finance Ontology: {len(finance_ontology.get_concepts())} concepts")
    print(f"✓ HR Ontology: {len(hr_ontology.get_concepts())} concepts")
    print(f"✓ Supply Chain Ontology: {len(sc_ontology.get_concepts())} concepts")
    
    # 2. Merge ontologies into unified ERP ontology
    print("\n[2] Merging Ontologies...")
    print("-" * 70)
    
    builder = (ModularOntologyBuilder("Unified ERP Ontology", "http://erp-ontology.org/")
        .version("1.0.0")
        .add_module(finance_module)
        .add_module(hr_module)
        .add_module(supply_chain_module))
    
    unified_ontology = builder.build()
    print(f"✓ Unified ERP Ontology: {len(unified_ontology.get_concepts())} total concepts")
    
    # 3. Validate ontology
    print("\n[3] Validating Ontology...")
    print("-" * 70)
    
    validator = OntologyValidator()
    report = validator.validate_and_report(unified_ontology)
    
    print(f"✓ Validation Status: {'PASSED' if report['is_valid'] else 'FAILED'}")
    print(f"  - Total Checks: {report['summary']['total_checks']}")
    print(f"  - Passed: {report['summary']['passed']}")
    print(f"  - Errors: {report['summary']['errors']}")
    print(f"  - Warnings: {report['summary']['warnings']}")
    
    # 4. Perform reasoning
    print("\n[4] Running Reasoner...")
    print("-" * 70)
    
    reasoner = BasicReasoner()
    inferences = reasoner.reason(unified_ontology)
    
    print(f"✓ Generated {len(inferences)} inferences")
    print("Sample inferences:")
    for inf in inferences[:5]:
        print(f"    • {inf}")
    
    # 5. Serialize to different formats
    print("\n[5] Serializing Ontology...")
    print("-" * 70)
    
    # Turtle format
    turtle_output = OntologySerializer.serialize(
        unified_ontology, 
        format='turtle',
        output_file='output/erp_ontology.ttl'
    )
    print(f"✓ Turtle format: {len(turtle_output)} characters")
    
    # JSON-LD format
    jsonld_output = OntologySerializer.serialize(
        unified_ontology,
        format='json-ld',
        output_file='output/erp_ontology.jsonld'
    )
    print(f"✓ JSON-LD format: {len(jsonld_output)} characters")
    
    # 6. Query examples
    print("\n[6] Query Examples...")
    print("-" * 70)
    
    # Simple SPARQL-like query
    results = unified_ontology.query("SELECT ?s ?p ?o WHERE { ?s ?p ?o }")
    print(f"✓ Query returned {len(results)} results")
    
    # 7. Display ontology statistics
    print("\n[7] Ontology Statistics...")
    print("-" * 70)
    
    concepts = unified_ontology.get_concepts()
    relations = unified_ontology.get_all_relations()
    
    # Count by namespace
    ns_counts = {}
    for concept in concepts:
        ns = concept.get_uri().split('#')[0]
        ns_counts[ns] = ns_counts.get(ns, 0) + 1
    
    print("Concepts by namespace:")
    for ns, count in sorted(ns_counts.items()):
        short_ns = ns.split('/')[-1] or ns.split(':')[-1]
        print(f"    • {short_ns}: {count} concepts")
    
    print(f"\nTotal Relations: {len(relations)}")
    
    # Relation types
    obj_props = len([r for r in relations if r.get_relation_type() == 'object_property'])
    data_props = len([r for r in relations if r.get_relation_type() == 'datatype_property'])
    print(f"    • Object Properties: {obj_props}")
    print(f"    • Datatype Properties: {data_props}")
    
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE")
    print("=" * 70 + "\n")
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
