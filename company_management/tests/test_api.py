import json
import frappe
from frappe.tests.utils import FrappeTestCase
from datetime import date

from company_management.company_management.doctype.test_utils import (
	make_company,
	make_department,
	make_employee,
	make_project,
)


class TestAPI(FrappeTestCase):
	def setUp(self):
		self.company = make_company(company_code="API1")
		self.department = make_department(company=self.company.name)
		self.employee = make_employee(
			company=self.company.name,
			department=self.department.name,
			designation="Engineer",
		)
		frappe.db.commit()

	def test_company_list_and_get(self):
		res = frappe.respond_as_web_page  # noqa: keep import path alive
		# List
		resp = self.client.get("/api/resource/Company", data={"fields": json.dumps(["name","company_name"])})
		self.assertEqual(resp.status_code, 200)
		data = resp.json()
		self.assertIn("data", data)
		# Single
		resp = self.client.get(f"/api/resource/Company/{self.company.name}")
		self.assertEqual(resp.status_code, 200)

	def test_employee_crud(self):
		# Create
		payload = {
			"employee_name": "API Emp",
			"email_address": "api.emp@example.com",
			"company": self.company.name,
			"department": self.department.name,
			"designation": "Analyst"
		}
		resp = self.client.post("/api/resource/Employee", data=json.dumps(payload), content_type="application/json")
		self.assertEqual(resp.status_code, 200)
		created = resp.json()["data"]["name"]

		# List
		resp = self.client.get("/api/resource/Employee")
		self.assertEqual(resp.status_code, 200)

		# Get
		resp = self.client.get(f"/api/resource/Employee/{created}")
		self.assertEqual(resp.status_code, 200)

		# Patch
		resp = self.client.put(
			f"/api/resource/Employee/{created}",
			data=json.dumps({"designation": "Senior Analyst"}),
			content_type="application/json",
		)
		self.assertEqual(resp.status_code, 200)

		# Delete
		resp = self.client.delete(f"/api/resource/Employee/{created}")
		self.assertEqual(resp.status_code, 202)

	def test_project_crud(self):
		payload = {
			"project_name": "API Proj",
			"company": self.company.name,
			"department": self.department.name,
			"project_status": "Planning"
		}
		resp = self.client.post("/api/resource/Project", data=json.dumps(payload), content_type="application/json")
		self.assertEqual(resp.status_code, 200)
		proj_name = resp.json()["data"]["name"]

		# Get
		resp = self.client.get(f"/api/resource/Project/{proj_name}")
		self.assertEqual(resp.status_code, 200)

		# Patch
		resp = self.client.put(
			f"/api/resource/Project/{proj_name}",
			data=json.dumps({"project_status": "In Progress"}),
			content_type="application/json",
		)
		self.assertEqual(resp.status_code, 200)

		# Delete
		resp = self.client.delete(f"/api/resource/Project/{proj_name}")
		self.assertEqual(resp.status_code, 202)
