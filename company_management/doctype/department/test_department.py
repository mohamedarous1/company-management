import unittest
import frappe
from frappe.tests.utils import FrappeTestCase
from .test_utils import make_company, make_department, make_employee, make_project  # type: ignore


class TestDepartment(FrappeTestCase):
	def test_department_statistics_update(self):
		company = make_company(company_code="TD1")
		dept = make_department(company=company.name)
		make_employee(company=company.name, department=dept.name)
		make_project(company=company.name, department=dept.name)

		dept.reload()
		self.assertGreaterEqual(dept.number_of_employees, 1)
		self.assertGreaterEqual(dept.number_of_projects, 1)
