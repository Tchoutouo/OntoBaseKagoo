"""
Supply Chain Module for ERP Ontology.

Implements supply chain domain concepts following:
- SCOR (Supply Chain Operations Reference) model
- Modular design principles
- SOLID principles
"""

from typing import List
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.interfaces import IModule, IOntology, IConcept, IRelation
from core.base import BaseOntology
from core.factory import OntologyFactory


class SupplyChainModule(IModule):
    """
    Supply Chain domain ontology module.
    
    Covers:
    - Products and materials
    - Suppliers and vendors
    - Inventory and warehouses
    - Orders and shipments
    - Logistics and transportation
    """
    
    MODULE_NAME = "supply_chain"
    NAMESPACE = "http://erp-ontology.org/supply-chain#"
    VERSION = "1.0.0"
    
    def __init__(self):
        self._initialized = False
        self._concepts: List[IConcept] = []
        self._relations: List[IRelation] = []
    
    def get_module_name(self) -> str:
        return self.MODULE_NAME
    
    def get_namespace(self) -> str:
        return self.NAMESPACE
    
    def get_dependencies(self) -> List[str]:
        return ["core"]
    
    def initialize(self) -> None:
        """Initialize the supply chain module."""
        if not self._initialized:
            self._build_concepts()
            self._build_relations()
            self._initialized = True
    
    def _build_concepts(self) -> None:
        """Build supply chain domain concepts."""
        factory = OntologyFactory
        
        # Root concept
        sc_entity = factory.create_concept(
            uri=f"{self.NAMESPACE}SupplyChainEntity",
            label="Supply Chain Entity",
            namespace=self.NAMESPACE,
            description="Root concept for all supply chain entities"
        )
        self._concepts.append(sc_entity)
        
        # Products
        product = factory.create_concept(
            uri=f"{self.NAMESPACE}Product",
            label="Product",
            namespace=self.NAMESPACE,
            description="A manufactured item"
        )
        product.add_parent(sc_entity)
        self._concepts.append(product)
        
        raw_material = factory.create_concept(
            uri=f"{self.NAMESPACE}RawMaterial",
            label="Raw Material",
            namespace=self.NAMESPACE
        )
        raw_material.add_parent(product)
        self._concepts.append(raw_material)
        
        finished_good = factory.create_concept(
            uri=f"{self.NAMESPACE}FinishedGood",
            label="Finished Good",
            namespace=self.NAMESPACE
        )
        finished_good.add_parent(product)
        self._concepts.append(finished_good)
        
        component = factory.create_concept(
            uri=f"{self.NAMESPACE}Component",
            label="Component",
            namespace=self.NAMESPACE
        )
        component.add_parent(product)
        self._concepts.append(component)
        
        # Parties
        party = factory.create_concept(
            uri=f"{self.NAMESPACE}Party",
            label="Party",
            namespace=self.NAMESPACE,
            description="An organization or individual in the supply chain"
        )
        party.add_parent(sc_entity)
        self._concepts.append(party)
        
        supplier = factory.create_concept(
            uri=f"{self.NAMESPACE}Supplier",
            label="Supplier",
            namespace=self.NAMESPACE
        )
        supplier.add_parent(party)
        self._concepts.append(supplier)
        
        manufacturer = factory.create_concept(
            uri=f"{self.NAMESPACE}Manufacturer",
            label="Manufacturer",
            namespace=self.NAMESPACE
        )
        manufacturer.add_parent(party)
        self._concepts.append(manufacturer)
        
        distributor = factory.create_concept(
            uri=f"{self.NAMESPACE}Distributor",
            label="Distributor",
            namespace=self.NAMESPACE
        )
        distributor.add_parent(party)
        self._concepts.append(distributor)
        
        customer = factory.create_concept(
            uri=f"{self.NAMESPACE}Customer",
            label="Customer",
            namespace=self.NAMESPACE
        )
        customer.add_parent(party)
        self._concepts.append(customer)
        
        # Locations
        location = factory.create_concept(
            uri=f"{self.NAMESPACE}Location",
            label="Location",
            namespace=self.NAMESPACE
        )
        location.add_parent(sc_entity)
        self._concepts.append(location)
        
        warehouse = factory.create_concept(
            uri=f"{self.NAMESPACE}Warehouse",
            label="Warehouse",
            namespace=self.NAMESPACE
        )
        warehouse.add_parent(location)
        self._concepts.append(warehouse)
        
        distribution_center = factory.create_concept(
            uri=f"{self.NAMESPACE}DistributionCenter",
            label="Distribution Center",
            namespace=self.NAMESPACE
        )
        distribution_center.add_parent(warehouse)
        self._concepts.append(distribution_center)
        
        retail_store = factory.create_concept(
            uri=f"{self.NAMESPACE}RetailStore",
            label="Retail Store",
            namespace=self.NAMESPACE
        )
        retail_store.add_parent(location)
        self._concepts.append(retail_store)
        
        # Inventory
        inventory = factory.create_concept(
            uri=f"{self.NAMESPACE}Inventory",
            label="Inventory",
            namespace=self.NAMESPACE,
            description="Stock of products"
        )
        self._concepts.append(inventory)
        
        stock_level = factory.create_concept(
            uri=f"{self.NAMESPACE}StockLevel",
            label="Stock Level",
            namespace=self.NAMESPACE
        )
        self._concepts.append(stock_level)
        
        # Orders
        order = factory.create_concept(
            uri=f"{self.NAMESPACE}Order",
            label="Order",
            namespace=self.NAMESPACE,
            description="A request for products"
        )
        self._concepts.append(order)
        
        purchase_order = factory.create_concept(
            uri=f"{self.NAMESPACE}PurchaseOrder",
            label="Purchase Order",
            namespace=self.NAMESPACE
        )
        purchase_order.add_parent(order)
        self._concepts.append(purchase_order)
        
        sales_order = factory.create_concept(
            uri=f"{self.NAMESPACE}SalesOrder",
            label="Sales Order",
            namespace=self.NAMESPACE
        )
        sales_order.add_parent(order)
        self._concepts.append(sales_order)
        
        order_item = factory.create_concept(
            uri=f"{self.NAMESPACE}OrderItem",
            label="Order Item",
            namespace=self.NAMESPACE
        )
        self._concepts.append(order_item)
        
        # Shipments
        shipment = factory.create_concept(
            uri=f"{self.NAMESPACE}Shipment",
            label="Shipment",
            namespace=self.NAMESPACE,
            description="A delivery of goods"
        )
        self._concepts.append(shipment)
        
        delivery = factory.create_concept(
            uri=f"{self.NAMESPACE}Delivery",
            label="Delivery",
            namespace=self.NAMESPACE
        )
        delivery.add_parent(shipment)
        self._concepts.append(delivery)
        
        # Transportation
        transportation = factory.create_concept(
            uri=f"{self.NAMESPACE}Transportation",
            label="Transportation",
            namespace=self.NAMESPACE
        )
        self._concepts.append(transportation)
        
        vehicle = factory.create_concept(
            uri=f"{self.NAMESPACE}Vehicle",
            label="Vehicle",
            namespace=self.NAMESPACE
        )
        vehicle.add_parent(transportation)
        self._concepts.append(vehicle)
        
        shipping_route = factory.create_concept(
            uri=f"{self.NAMESPACE}ShippingRoute",
            label="Shipping Route",
            namespace=self.NAMESPACE
        )
        self._concepts.append(shipping_route)
    
    def _build_relations(self) -> None:
        """Build relations between supply chain concepts."""
        factory = OntologyFactory
        
        # Supplier supplies Product
        supplier = self._get_concept_by_label("Supplier")
        product = self._get_concept_by_label("Product")
        
        if supplier and product:
            relation = factory.create_relation(
                subject=supplier,
                predicate=f"{self.NAMESPACE}supplies",
                obj=product,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Warehouse stores Inventory
        warehouse = self._get_concept_by_label("Warehouse")
        inventory = self._get_concept_by_label("Inventory")
        
        if warehouse and inventory:
            relation = factory.create_relation(
                subject=warehouse,
                predicate=f"{self.NAMESPACE}stores",
                obj=inventory,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Order contains OrderItem
        order = self._get_concept_by_label("Order")
        order_item = self._get_concept_by_label("Order Item")
        
        if order and order_item:
            relation = factory.create_relation(
                subject=order,
                predicate=f"{self.NAMESPACE}containsItem",
                obj=order_item,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Shipment delivers Order
        shipment = self._get_concept_by_label("Shipment")
        
        if shipment and order:
            relation = factory.create_relation(
                subject=shipment,
                predicate=f"{self.NAMESPACE}deliversOrder",
                obj=order,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Customer places Order
        customer = self._get_concept_by_label("Customer")
        
        if customer and order:
            relation = factory.create_relation(
                subject=customer,
                predicate=f"{self.NAMESPACE}placesOrder",
                obj=order,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Data properties
        if product:
            relation = factory.create_relation(
                subject=product,
                predicate=f"{self.NAMESPACE}hasSKU",
                obj="xsd:string",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
            
            relation = factory.create_relation(
                subject=product,
                predicate=f"{self.NAMESPACE}hasWeight",
                obj="xsd:decimal",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
        
        if order:
            relation = factory.create_relation(
                subject=order,
                predicate=f"{self.NAMESPACE}hasOrderDate",
                obj="xsd:dateTime",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
            
            relation = factory.create_relation(
                subject=order,
                predicate=f"{self.NAMESPACE}hasTotalAmount",
                obj="xsd:decimal",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
        
        if inventory:
            relation = factory.create_relation(
                subject=inventory,
                predicate=f"{self.NAMESPACE}hasQuantity",
                obj="xsd:integer",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
    
    def _get_concept_by_label(self, label: str) -> IConcept:
        """Helper to find concept by label."""
        for concept in self._concepts:
            if concept.get_label() == label:
                return concept
        return None
    
    def build_ontology(self) -> IOntology:
        """Build and return the supply chain ontology."""
        if not self._initialized:
            self.initialize()
        
        ontology = BaseOntology(
            name="ERP Supply Chain Ontology",
            namespace=self.NAMESPACE,
            version=self.VERSION
        )
        
        for concept in self._concepts:
            ontology.add_concept(concept)
        
        for relation in self._relations:
            ontology.add_relation(relation)
        
        ontology.add_prefix('sc', self.NAMESPACE)
        ontology.add_prefix('scar', 'http://purl.org/NET/scor/')
        
        return ontology
    
    def get_concepts(self) -> List[IConcept]:
        return self._concepts.copy()
    
    def get_relations(self) -> List[IRelation]:
        return self._relations.copy()
