"""
Finance Module for ERP Ontology.

Implements financial domain concepts following:
- FIBO (Financial Industry Business Ontology) standards
- Modular design principles
- SOLID principles
"""

from typing import List
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.interfaces import IModule, IOntology, IConcept, IRelation
from core.base import BaseConcept, BaseRelation, BaseOntology
from core.factory import OntologyFactory


class FinanceModule(IModule):
    """
    Finance domain ontology module.
    
    Covers:
    - Financial instruments
    - Accounts and transactions
    - Budgets and forecasting
    - Assets and liabilities
    """
    
    MODULE_NAME = "finance"
    NAMESPACE = "http://erp-ontology.org/finance#"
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
        """Finance module depends on core ontology only."""
        return ["core"]
    
    def initialize(self) -> None:
        """Initialize the finance module."""
        if not self._initialized:
            self._build_concepts()
            self._build_relations()
            self._initialized = True
    
    def _build_concepts(self) -> None:
        """Build finance domain concepts."""
        factory = OntologyFactory
        
        # Root concept
        financial_entity = factory.create_concept(
            uri=f"{self.NAMESPACE}FinancialEntity",
            label="Financial Entity",
            namespace=self.NAMESPACE,
            description="Root concept for all financial entities"
        )
        self._concepts.append(financial_entity)
        
        # Financial Instruments
        financial_instrument = factory.create_concept(
            uri=f"{self.NAMESPACE}FinancialInstrument",
            label="Financial Instrument",
            namespace=self.NAMESPACE,
            description="A monetary contract between parties"
        )
        financial_instrument.add_parent(financial_entity)
        self._concepts.append(financial_instrument)
        
        # Specific instruments
        currency = factory.create_concept(
            uri=f"{self.NAMESPACE}Currency",
            label="Currency",
            namespace=self.NAMESPACE
        )
        currency.add_parent(financial_instrument)
        self._concepts.append(currency)
        
        stock = factory.create_concept(
            uri=f"{self.NAMESPACE}Stock",
            label="Stock",
            namespace=self.NAMESPACE
        )
        stock.add_parent(financial_instrument)
        self._concepts.append(stock)
        
        bond = factory.create_concept(
            uri=f"{self.NAMESPACE}Bond",
            label="Bond",
            namespace=self.NAMESPACE
        )
        bond.add_parent(financial_instrument)
        self._concepts.append(bond)
        
        # Accounts
        account = factory.create_concept(
            uri=f"{self.NAMESPACE}Account",
            label="Account",
            namespace=self.NAMESPACE,
            description="Financial account for tracking transactions"
        )
        account.add_parent(financial_entity)
        self._concepts.append(account)
        
        asset_account = factory.create_concept(
            uri=f"{self.NAMESPACE}AssetAccount",
            label="Asset Account",
            namespace=self.NAMESPACE
        )
        asset_account.add_parent(account)
        self._concepts.append(asset_account)
        
        liability_account = factory.create_concept(
            uri=f"{self.NAMESPACE}LiabilityAccount",
            label="Liability Account",
            namespace=self.NAMESPACE
        )
        liability_account.add_parent(account)
        self._concepts.append(liability_account)
        
        # Transactions
        transaction = factory.create_concept(
            uri=f"{self.NAMESPACE}Transaction",
            label="Transaction",
            namespace=self.NAMESPACE,
            description="Financial transaction event"
        )
        self._concepts.append(transaction)
        
        payment = factory.create_concept(
            uri=f"{self.NAMESPACE}Payment",
            label="Payment",
            namespace=self.NAMESPACE
        )
        payment.add_parent(transaction)
        self._concepts.append(payment)
        
        invoice = factory.create_concept(
            uri=f"{self.NAMESPACE}Invoice",
            label="Invoice",
            namespace=self.NAMESPACE
        )
        invoice.add_parent(transaction)
        self._concepts.append(invoice)
        
        # Budget
        budget = factory.create_concept(
            uri=f"{self.NAMESPACE}Budget",
            label="Budget",
            namespace=self.NAMESPACE,
            description="Financial plan for a period"
        )
        self._concepts.append(budget)
        
        # Financial Statement
        financial_statement = factory.create_concept(
            uri=f"{self.NAMESPACE}FinancialStatement",
            label="Financial Statement",
            namespace=self.NAMESPACE
        )
        self._concepts.append(financial_statement)
        
        balance_sheet = factory.create_concept(
            uri=f"{self.NAMESPACE}BalanceSheet",
            label="Balance Sheet",
            namespace=self.NAMESPACE
        )
        balance_sheet.add_parent(financial_statement)
        self._concepts.append(balance_sheet)
        
        income_statement = factory.create_concept(
            uri=f"{self.NAMESPACE}IncomeStatement",
            label="Income Statement",
            namespace=self.NAMESPACE
        )
        income_statement.add_parent(financial_statement)
        self._concepts.append(income_statement)
    
    def _build_relations(self) -> None:
        """Build relations between finance concepts."""
        factory = OntologyFactory
        
        # Find concepts
        account = self._get_concept_by_label("Account")
        transaction = self._get_concept_by_label("Transaction")
        financial_instrument = self._get_concept_by_label("Financial Instrument")
        
        if account and transaction:
            # Account has transactions
            relation = factory.create_relation(
                subject=account,
                predicate=f"{self.NAMESPACE}hasTransaction",
                obj=transaction,
                relation_type="object_property",
                domain=account.get_uri(),
                range=transaction.get_uri()
            )
            self._relations.append(relation)
        
        if transaction and financial_instrument:
            # Transaction involves instrument
            relation = factory.create_relation(
                subject=transaction,
                predicate=f"{self.NAMESPACE}involvesInstrument",
                obj=financial_instrument,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Transaction has amount (data property)
        if transaction:
            relation = factory.create_relation(
                subject=transaction,
                predicate=f"{self.NAMESPACE}hasAmount",
                obj="xsd:decimal",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
            
            relation = factory.create_relation(
                subject=transaction,
                predicate=f"{self.NAMESPACE}hasDate",
                obj="xsd:dateTime",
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
        """Build and return the finance ontology."""
        if not self._initialized:
            self.initialize()
        
        ontology = BaseOntology(
            name="ERP Finance Ontology",
            namespace=self.NAMESPACE,
            version=self.VERSION
        )
        
        # Add all concepts
        for concept in self._concepts:
            ontology.add_concept(concept)
        
        # Add all relations
        for relation in self._relations:
            ontology.add_relation(relation)
        
        # Add module-specific prefixes
        ontology.add_prefix('fin', self.NAMESPACE)
        ontology.add_prefix('fibo', 'http://spec.edmcouncil.org/fibo/ontology/')
        
        return ontology
    
    def get_concepts(self) -> List[IConcept]:
        """Return all concepts in the module."""
        return self._concepts.copy()
    
    def get_relations(self) -> List[IRelation]:
        """Return all relations in the module."""
        return self._relations.copy()
