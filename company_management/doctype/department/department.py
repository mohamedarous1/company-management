# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Department(Document):
	def validate(self):
		"""Validate department data"""
		self.validate_department_head()
		self.update_statistics()
	
	def validate_department_head(self):
		"""Validate department head belongs to the same company"""
		if self.department_head:
			employee = frappe.get_doc("Employee", self.department_head)
			if employee.company != self.company:
				frappe.throw(f"Department head must belong to the same company ({self.company})")
	
	def update_statistics(self):
		"""Update auto-calculated statistics"""
		self.calculate_employee_count()
		self.calculate_project_count()
		self.update_statistics_html()
	
	def calculate_employee_count(self):
		"""Calculate number of employees in this department"""
		count = frappe.db.count("Employee", {"department": self.name})
		self.number_of_employees = count
	
	def calculate_project_count(self):
		"""Calculate number of projects in this department"""
		count = frappe.db.count("Project", {"department": self.name})
		self.number_of_projects = count
	
	def update_statistics_html(self):
		"""Update statistics HTML display"""
		html = f"""
		<div class="row">
			<div class="col-md-6">
				<div class="card">
					<div class="card-body text-center">
						<h3 class="text-success">{self.number_of_employees}</h3>
						<p class="text-muted">Employees</p>
					</div>
				</div>
			</div>
			<div class="col-md-6">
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
	
	def on_update(self):
		"""Called after document is updated"""
		self.update_statistics()
		# Update company statistics
		company = frappe.get_doc("Company", self.company)
		company.save()
	
	def on_trash(self):
		"""Called before document is deleted"""
		# Check if there are any employees or projects linked to this department
		employees = frappe.db.count("Employee", {"department": self.name})
		projects = frappe.db.count("Project", {"department": self.name})
		
		if employees > 0 or projects > 0:
			frappe.throw(f"Cannot delete department. It has {employees} employees and {projects} projects.")
