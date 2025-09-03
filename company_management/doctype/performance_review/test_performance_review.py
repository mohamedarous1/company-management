import unittest
import frappe
from frappe.tests.utils import FrappeTestCase
from datetime import date, timedelta
from ..test_utils import make_company, make_department, make_employee


class TestPerformanceReview(FrappeTestCase):
	def test_dates_validation(self):
		company = make_company(company_code="TR1")
		dept = make_department(company=company.name)
		emp = make_employee(company=company.name, department=dept.name)
		rev = frappe.get_doc({
			"doctype": "Performance Review",
			"employee": emp.name,
			"review_period_start": date.today(),
			"review_period_end": date.today() + timedelta(days=1)
		}).insert()
		rev.review_period_end = date.today() - timedelta(days=1)
		with self.assertRaises(frappe.ValidationError):
			rev.save()
