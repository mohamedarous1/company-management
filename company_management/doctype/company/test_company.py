import unittest
import frappe
from frappe.tests.utils import FrappeTestCase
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


class TestCompany(FrappeTestCase):
	def test_company_statistics_update(self):
		company = make_company(company_code="TC1")
		dept = make_department(company=company.name)
		emp = make_employee(company=company.name, department=dept.name)
		proj = make_project(company=company.name, department=dept.name)

		company.reload()
		self.assertGreaterEqual(company.number_of_departments, 1)
		self.assertGreaterEqual(company.number_of_employees, 1)
		self.assertGreaterEqual(company.number_of_projects, 1)

	def test_company_code_validation(self):
		with self.assertRaises(frappe.ValidationError):
			make_company(company_code="x")
