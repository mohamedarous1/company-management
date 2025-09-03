import unittest
import frappe
from frappe.tests.utils import FrappeTestCase
from datetime import date, timedelta
from ..test_utils import make_company, make_department, make_employee, make_project


class TestProject(FrappeTestCase):
	def test_date_validation(self):
		company = make_company(company_code="TP1")
		dept = make_department(company=company.name)
		with self.assertRaises(frappe.ValidationError):
			make_project(company=company.name, department=dept.name, start_date=date.today(), end_date=date.today() - timedelta(days=1))

	def test_assigned_employees_same_company(self):
		company = make_company(company_code="TP2")
		dept = make_department(company=company.name)
		proj = make_project(company=company.name, department=dept.name)
		# Create employee from another company
		company2 = make_company(company_code="TP3")
		emp_other = make_employee(company=company2.name)
		row = proj.append("assigned_employees", {})
		row.employee = emp_other.name
		with self.assertRaises(frappe.ValidationError):
			proj.save()
