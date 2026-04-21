"""
Human Resources Module for ERP Ontology.

Implements HR domain concepts following:
- HR Open Standards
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


class HRModule(IModule):
    """
    Human Resources domain ontology module.
    
    Covers:
    - Employees and roles
    - Departments and organizations
    - Skills and competencies
    - Recruitment and onboarding
    - Performance management
    """
    
    MODULE_NAME = "hr"
    NAMESPACE = "http://erp-ontology.org/hr#"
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
        """Initialize the HR module."""
        if not self._initialized:
            self._build_concepts()
            self._build_relations()
            self._initialized = True
    
    def _build_concepts(self) -> None:
        """Build HR domain concepts."""
        factory = OntologyFactory
        
        # Root concept
        hr_entity = factory.create_concept(
            uri=f"{self.NAMESPACE}HREntity",
            label="HR Entity",
            namespace=self.NAMESPACE,
            description="Root concept for all HR entities"
        )
        self._concepts.append(hr_entity)
        
        # Person/Employees
        person = factory.create_concept(
            uri=f"{self.NAMESPACE}Person",
            label="Person",
            namespace=self.NAMESPACE
        )
        person.add_parent(hr_entity)
        self._concepts.append(person)
        
        employee = factory.create_concept(
            uri=f"{self.NAMESPACE}Employee",
            label="Employee",
            namespace=self.NAMESPACE,
            description="A person employed by the organization"
        )
        employee.add_parent(person)
        self._concepts.append(employee)
        
        contractor = factory.create_concept(
            uri=f"{self.NAMESPACE}Contractor",
            label="Contractor",
            namespace=self.NAMESPACE
        )
        contractor.add_parent(person)
        self._concepts.append(contractor)
        
        # Job Roles
        job_role = factory.create_concept(
            uri=f"{self.NAMESPACE}JobRole",
            label="Job Role",
            namespace=self.NAMESPACE,
            description="A position or role in the organization"
        )
        self._concepts.append(job_role)
        
        manager_role = factory.create_concept(
            uri=f"{self.NAMESPACE}ManagerRole",
            label="Manager Role",
            namespace=self.NAMESPACE
        )
        manager_role.add_parent(job_role)
        self._concepts.append(manager_role)
        
        developer_role = factory.create_concept(
            uri=f"{self.NAMESPACE}DeveloperRole",
            label="Developer Role",
            namespace=self.NAMESPACE
        )
        developer_role.add_parent(job_role)
        self._concepts.append(developer_role)
        
        # Organization Structure
        department = factory.create_concept(
            uri=f"{self.NAMESPACE}Department",
            label="Department",
            namespace=self.NAMESPACE,
            description="Organizational unit"
        )
        department.add_parent(hr_entity)
        self._concepts.append(department)
        
        team = factory.create_concept(
            uri=f"{self.NAMESPACE}Team",
            label="Team",
            namespace=self.NAMESPACE
        )
        team.add_parent(department)
        self._concepts.append(team)
        
        division = factory.create_concept(
            uri=f"{self.NAMESPACE}Division",
            label="Division",
            namespace=self.NAMESPACE
        )
        division.add_parent(department)
        self._concepts.append(division)
        
        # Skills and Competencies
        skill = factory.create_concept(
            uri=f"{self.NAMESPACE}Skill",
            label="Skill",
            namespace=self.NAMESPACE,
            description="An ability or competency"
        )
        self._concepts.append(skill)
        
        technical_skill = factory.create_concept(
            uri=f"{self.NAMESPACE}TechnicalSkill",
            label="Technical Skill",
            namespace=self.NAMESPACE
        )
        technical_skill.add_parent(skill)
        self._concepts.append(technical_skill)
        
        soft_skill = factory.create_concept(
            uri=f"{self.NAMESPACE}SoftSkill",
            label="Soft Skill",
            namespace=self.NAMESPACE
        )
        soft_skill.add_parent(skill)
        self._concepts.append(soft_skill)
        
        qualification = factory.create_concept(
            uri=f"{self.NAMESPACE}Qualification",
            label="Qualification",
            namespace=self.NAMESPACE
        )
        self._concepts.append(qualification)
        
        # Employment Details
        employment_contract = factory.create_concept(
            uri=f"{self.NAMESPACE}EmploymentContract",
            label="Employment Contract",
            namespace=self.NAMESPACE
        )
        self._concepts.append(employment_contract)
        
        salary = factory.create_concept(
            uri=f"{self.NAMESPACE}Salary",
            label="Salary",
            namespace=self.NAMESPACE
        )
        self._concepts.append(salary)
        
        benefit = factory.create_concept(
            uri=f"{self.NAMESPACE}Benefit",
            label="Benefit",
            namespace=self.NAMESPACE
        )
        self._concepts.append(benefit)
        
        # Performance
        performance_review = factory.create_concept(
            uri=f"{self.NAMESPACE}PerformanceReview",
            label="Performance Review",
            namespace=self.NAMESPACE
        )
        self._concepts.append(performance_review)
        
        goal = factory.create_concept(
            uri=f"{self.NAMESPACE}Goal",
            label="Goal",
            namespace=self.NAMESPACE
        )
        self._concepts.append(goal)
        
        # Recruitment
        job_posting = factory.create_concept(
            uri=f"{self.NAMESPACE}JobPosting",
            label="Job Posting",
            namespace=self.NAMESPACE
        )
        self._concepts.append(job_posting)
        
        candidate = factory.create_concept(
            uri=f"{self.NAMESPACE}Candidate",
            label="Candidate",
            namespace=self.NAMESPACE
        )
        candidate.add_parent(person)
        self._concepts.append(candidate)
        
        interview = factory.create_concept(
            uri=f"{self.NAMESPACE}Interview",
            label="Interview",
            namespace=self.NAMESPACE
        )
        self._concepts.append(interview)
    
    def _build_relations(self) -> None:
        """Build relations between HR concepts."""
        factory = OntologyFactory
        
        # Employee works in Department
        employee = self._get_concept_by_label("Employee")
        department = self._get_concept_by_label("Department")
        
        if employee and department:
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}worksIn",
                obj=department,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Employee has JobRole
        job_role = self._get_concept_by_label("Job Role")
        if employee and job_role:
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}hasRole",
                obj=job_role,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Employee has Skills
        skill = self._get_concept_by_label("Skill")
        if employee and skill:
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}hasSkill",
                obj=skill,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Employee has Salary
        salary = self._get_concept_by_label("Salary")
        if employee and salary:
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}hasSalary",
                obj=salary,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Department has employees (inverse)
        if department and employee:
            relation = factory.create_relation(
                subject=department,
                predicate=f"{self.NAMESPACE}hasEmployee",
                obj=employee,
                relation_type="object_property"
            )
            self._relations.append(relation)
        
        # Data properties
        if employee:
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}hasEmployeeID",
                obj="xsd:string",
                relation_type="datatype_property"
            )
            self._relations.append(relation)
            
            relation = factory.create_relation(
                subject=employee,
                predicate=f"{self.NAMESPACE}hasHireDate",
                obj="xsd:date",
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
        """Build and return the HR ontology."""
        if not self._initialized:
            self.initialize()
        
        ontology = BaseOntology(
            name="ERP HR Ontology",
            namespace=self.NAMESPACE,
            version=self.VERSION
        )
        
        for concept in self._concepts:
            ontology.add_concept(concept)
        
        for relation in self._relations:
            ontology.add_relation(relation)
        
        ontology.add_prefix('hr', self.NAMESPACE)
        ontology.add_prefix('hr-std', 'http://www.hr-standards.org/ontology/')
        
        return ontology
    
    def get_concepts(self) -> List[IConcept]:
        return self._concepts.copy()
    
    def get_relations(self) -> List[IRelation]:
        return self._relations.copy()
