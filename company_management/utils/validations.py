# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
import re
from datetime import datetime, date


def validate_email(email):
	"""Validate email format"""
	if not email:
		return True
	
	email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
	if not re.match(email_pattern, email):
		frappe.throw("Please enter a valid email address")
	return True


def validate_mobile_number(mobile):
	"""Validate mobile number format"""
	if not mobile:
		return True
	
	# Remove spaces and special characters
	mobile_clean = re.sub(r'[^\d+]', '', mobile)
	if len(mobile_clean) < 10:
		frappe.throw("Please enter a valid mobile number")
	return True


def validate_company_department_relationship(company, department):
	"""Validate that department belongs to the specified company"""
	if not department:
		return True
	
	department_doc = frappe.get_doc("Department", department)
	if department_doc.company != company:
		frappe.throw(f"Department must belong to the same company ({company})")
	return True


def validate_employee_company_relationship(employee, company):
	"""Validate that employee belongs to the specified company"""
	if not employee:
		return True
	
	employee_doc = frappe.get_doc("Employee", employee)
	if employee_doc.company != company:
		frappe.throw(f"Employee must belong to the same company ({company})")
	return True


def calculate_days_between_dates(start_date, end_date=None):
	"""Calculate days between two dates"""
	if not start_date:
		return 0
	
	if not end_date:
		end_date = date.today()
	
	if isinstance(start_date, str):
		start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
	if isinstance(end_date, str):
		end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
	
	delta = end_date - start_date
	return delta.days


def update_company_statistics(company_name):
	"""Update company statistics"""
	company = frappe.get_doc("Company", company_name)
	company.save()


def update_department_statistics(department_name):
	"""Update department statistics"""
	department = frappe.get_doc("Department", department_name)
	department.save()


def get_employee_count_by_company(company_name):
	"""Get employee count for a company"""
	return frappe.db.count("Employee", {"company": company_name})


def get_department_count_by_company(company_name):
	"""Get department count for a company"""
	return frappe.db.count("Department", {"company": company_name})


def get_project_count_by_company(company_name):
	"""Get project count for a company"""
	return frappe.db.count("Project", {"company": company_name})


def get_employee_count_by_department(department_name):
	"""Get employee count for a department"""
	return frappe.db.count("Employee", {"department": department_name})


def get_project_count_by_department(department_name):
	"""Get project count for a department"""
	return frappe.db.count("Project", {"department": department_name})
