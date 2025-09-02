# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from datetime import datetime, date


class Project(Document):
	def validate(self):
		"""Validate project data"""
		self.validate_dates()
		self.validate_department_company()
		self.validate_assigned_employees()
		self.update_project_summary()
	
	def validate_dates(self):
		"""Validate start and end dates"""
		if self.start_date and self.end_date:
			if self.end_date < self.start_date:
				frappe.throw("End date cannot be before start date")
	
	def validate_department_company(self):
		"""Validate department belongs to the same company"""
		if self.department:
			department = frappe.get_doc("Department", self.department)
			if department.company != self.company:
				frappe.throw(f"Department must belong to the same company ({self.company})")
	
	def validate_assigned_employees(self):
		"""Validate assigned employees belong to the same company"""
		if self.assigned_employees:
			for emp in self.assigned_employees:
				if emp.employee:
					employee = frappe.get_doc("Employee", emp.employee)
					if employee.company != self.company:
						frappe.throw(f"Employee {employee.employee_name} must belong to the same company ({self.company})")
	
	def update_project_summary(self):
		"""Update project summary HTML"""
		employee_count = len(self.assigned_employees) if self.assigned_employees else 0
		
		# Calculate project duration
		duration = ""
		if self.start_date and self.end_date:
			delta = self.end_date - self.start_date
			duration = f"{delta.days} days"
		elif self.start_date:
			today = date.today()
			delta = today - self.start_date
			duration = f"{delta.days} days (ongoing)"
		
		# Get status badge color
		status_colors = {
			"Planning": "badge-secondary",
			"In Progress": "badge-primary",
			"On Hold": "badge-warning",
			"Completed": "badge-success",
			"Cancelled": "badge-danger"
		}
		status_color = status_colors.get(self.project_status, "badge-secondary")
		
		html = f"""
		<div class="row">
			<div class="col-md-6">
				<div class="card">
					<div class="card-body">
						<h6 class="card-title">Company</h6>
						<p class="card-text">{self.company}</p>
					</div>
				</div>
			</div>
			<div class="col-md-6">
				<div class="card">
					<div class="card-body">
						<h6 class="card-title">Department</h6>
						<p class="card-text">{self.department or 'Not Assigned'}</p>
					</div>
				</div>
			</div>
		</div>
		<div class="row mt-3">
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h6 class="card-title">Status</h6>
						<span class="badge {status_color}">{self.project_status}</span>
					</div>
				</div>
			</div>
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h6 class="card-title">Team Size</h6>
						<h4 class="text-primary">{employee_count}</h4>
						<p class="text-muted">Employees</p>
					</div>
				</div>
			</div>
			<div class="col-md-4">
				<div class="card">
					<div class="card-body text-center">
						<h6 class="card-title">Duration</h6>
						<p class="card-text">{duration or 'Not specified'}</p>
					</div>
				</div>
			</div>
		</div>
		"""
		self.project_summary = html
	
	def on_update(self):
		"""Called after document is updated"""
		self.update_project_summary()
		# Update company and department statistics
		company = frappe.get_doc("Company", self.company)
		company.save()
		
		if self.department:
			department = frappe.get_doc("Department", self.department)
			department.save()
	
	def on_trash(self):
		"""Called before document is deleted"""
		# No specific validation needed for project deletion
		pass
