# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from datetime import datetime, date


class Employee(Document):
	def validate(self):
		"""Validate employee data"""
		self.validate_email()
		self.validate_mobile()
		self.validate_department_company()
		self.calculate_days_employed()
		self.update_employment_summary()
	
	def validate_email(self):
		"""Validate email format"""
		import re
		email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
		if not re.match(email_pattern, self.email_address):
			frappe.throw("Please enter a valid email address")
	
	def validate_mobile(self):
		"""Validate mobile number format"""
		if self.mobile_number:
			import re
			# Remove spaces and special characters
			mobile = re.sub(r'[^\d+]', '', self.mobile_number)
			if len(mobile) < 10:
				frappe.throw("Please enter a valid mobile number")
	
	def validate_department_company(self):
		"""Validate department belongs to the same company"""
		if self.department:
			department = frappe.get_doc("Department", self.department)
			if department.company != self.company:
				frappe.throw(f"Department must belong to the same company ({self.company})")
	
	def calculate_days_employed(self):
		"""Calculate days employed if hired_on is provided"""
		if self.hired_on:
			today = date.today()
			delta = today - self.hired_on
			self.days_employed = delta.days
		else:
			self.days_employed = 0
	
	def update_employment_summary(self):
		"""Update employment summary HTML"""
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
			<div class="col-md-6">
				<div class="card">
					<div class="card-body">
						<h6 class="card-title">Designation</h6>
						<p class="card-text">{self.designation}</p>
					</div>
				</div>
			</div>
			<div class="col-md-6">
				<div class="card">
					<div class="card-body">
						<h6 class="card-title">Days Employed</h6>
						<p class="card-text">
							<span class="badge badge-primary">{self.days_employed} days</span>
						</p>
					</div>
				</div>
			</div>
		</div>
		"""
		self.employment_details = html
	
	def on_update(self):
		"""Called after document is updated"""
		self.calculate_days_employed()
		self.update_employment_summary()
		# Update company and department statistics
		company = frappe.get_doc("Company", self.company)
		company.save()
		
		if self.department:
			department = frappe.get_doc("Department", self.department)
			department.save()
	
	def on_trash(self):
		"""Called before document is deleted"""
		# Check if employee is assigned to any projects
		projects = frappe.db.count("Project", {"assigned_employees": ["like", f"%{self.name}%"]})
		if projects > 0:
			frappe.throw(f"Cannot delete employee. They are assigned to {projects} project(s).")
