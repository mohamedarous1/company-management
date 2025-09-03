import frappe
from datetime import date


def _unique(s: str) -> str:
	return f"{s}-{frappe.generate_hash(length=5)}"


def make_company(**overrides):
	name = overrides.get("company_name") or _unique("Test Co")
	doc = frappe.get_doc({
		"doctype": "Company",
		"company_name": name,
		"company_code": overrides.get("company_code", "TC")
	}).insert()
	return doc


def make_department(company: str, **overrides):
	name = overrides.get("department_name") or _unique("Dept")
	doc = frappe.get_doc({
		"doctype": "Department",
		"department_name": name,
		"company": company,
	}).insert()
	return doc


def make_employee(company: str, department: str | None = None, **overrides):
	name = overrides.get("employee_name") or _unique("Emp")
	doc = frappe.get_doc({
		"doctype": "Employee",
		"employee_name": name,
		"email_address": overrides.get("email_address", f"{name.lower()}@example.com"),
		"company": company,
		"department": department,
		"designation": overrides.get("designation", "Engineer"),
		"hired_on": overrides.get("hired_on")
	}).insert()
	return doc


def make_project(company: str, department: str | None = None, **overrides):
	name = overrides.get("project_name") or _unique("Proj")
	doc = frappe.get_doc({
		"doctype": "Project",
		"project_name": name,
		"company": company,
		"department": department,
		"project_status": overrides.get("project_status", "Planning"),
		"start_date": overrides.get("start_date"),
		"end_date": overrides.get("end_date"),
	}).insert()
	return doc
