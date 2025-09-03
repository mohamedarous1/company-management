import unittest
import frappe
from frappe.tests.utils import FrappeTestCase
from datetime import date, timedelta
from ..test_utils import make_company, make_department, make_employee


class TestEmployee(FrappeTestCase):
	def test_email_validation(self):
		company = make_company(company_code="TE1")
		with self.assertRaises(frappe.ValidationError):
			make_employee(company=company.name, email_address="bad-email", designation="Dev")

	def test_days_employed_calculation(self):
		company = make_company(company_code="TE2")
		yesterday = date.today() - timedelta(days=1)
		emp = make_employee(company=company.name, hired_on=yesterday, designation="Dev")
		emp.reload()
		self.assertGreaterEqual(emp.days_employed, 1)

	def test_department_company_constraint(self):
		c1 = make_company(company_code="TE3")
		c2 = make_company(company_code="TE4")
		dept_other = make_department(company=c2.name)
		with self.assertRaises(frappe.ValidationError):
			make_employee(company=c1.name, department=dept_other.name, designation="Dev")
