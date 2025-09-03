# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from company_management.company_management.utils.logging import log_doctype_operation, log_workflow_transition


class Company(Document):
	def validate(self):
		"""Validate company data"""
		self.validate_company_code()
		self.update_statistics()
	
	def validate_company_code(self):
		"""Validate company code format"""
		if self.company_code:
			if len(self.company_code) < 2:
				frappe.throw("Company code must be at least 2 characters long")
			
			# Check for special characters
			import re
			if not re.match(r'^[A-Z0-9]+$', self.company_code):
				frappe.throw("Company code can only contain uppercase letters and numbers")
	
	def update_statistics(self):
		"""Update auto-calculated statistics"""
		self.calculate_department_count()
		self.calculate_employee_count()
		self.calculate_project_count()
		self.update_statistics_html()
	
	def calculate_department_count(self):
		"""Calculate number of departments"""
		count = frappe.db.count("Department", {"company": self.name})
		self.number_of_departments = count
	
	def calculate_employee_count(self):
		"""Calculate number of employees"""
		count = frappe.db.count("Employee", {"company": self.name})
		self.number_of_employees = count
	
	def calculate_project_count(self):
		"""Calculate number of projects"""
		count = frappe.db.count("Project", {"company": self.name})
		self.number_of_projects = count
	
	def update_statistics_html(self):
		"""Update statistics HTML display"""
		html = f"""
		<div class="row">
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h3 class="text-primary">{self.number_of_departments}</h3>
						<p class="text-muted">Departments</p>
					</div>
				</div>
			</div>
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h3 class="text-success">{self.number_of_employees}</h3>
						<p class="text-muted">Employees</p>
					</div>
				</div>
			</div>
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h3 class="text-info">{self.number_of_projects}</h3>
						<p class="text-muted">Projects</p>
					</div>
				</div>
			</div>
		</div>
		"""
		self.statistics = html
	
	def on_create(self):
		log_doctype_operation(self, "on_create")

	def on_update(self):
		"""Called after document is updated"""
		self.update_statistics()
		log_doctype_operation(self, "on_update")
		log_workflow_transition(self, "on_update")
	
	def on_trash(self):
		"""Called before document is deleted"""
		# Check if there are any departments, employees, or projects linked to this company
		departments = frappe.db.count("Department", {"company": self.name})
		employees = frappe.db.count("Employee", {"company": self.name})
		projects = frappe.db.count("Project", {"company": self.name})
		
		if departments > 0 or employees > 0 or projects > 0:
			frappe.throw(f"Cannot delete company. It has {departments} departments, {employees} employees, and {projects} projects.")
		
		log_doctype_operation(self, "on_delete")
