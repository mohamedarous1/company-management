import frappe
from frappe.model.document import Document
from datetime import date


class PerformanceReview(Document):
	def validate(self):
		self._set_company_department_from_employee()
		self._validate_dates()

	def before_submit(self):
		# Move to Under Approval when submitted from Feedback Provided
		if self.status == "Feedback Provided":
			self.status = "Under Approval"

	def on_submit(self):
		pass

	def _set_company_department_from_employee(self):
		if self.employee:
			emp = frappe.get_doc("Employee", self.employee)
			self.company = emp.company
			self.department = emp.department

	def _validate_dates(self):
		if self.review_period_start and self.review_period_end:
			if self.review_period_end < self.review_period_start:
				frappe.throw("Review Period End cannot be before Review Period Start")
	
	@staticmethod
	def get_permission_query_conditions(user):
		"""Custom permission query for Performance Review access"""
		if not user:
			user = frappe.session.user
		
		# System Manager and Company Admin can see all
		if "System Manager" in frappe.get_roles(user) or "Company Admin" in frappe.get_roles(user):
			return ""
		
		# Company Manager can see reviews for employees in their department
		if "Company Manager" in frappe.get_roles(user):
			manager_emp = frappe.db.get_value("Employee", {"user_id": user}, "name")
			if manager_emp:
				manager_dept = frappe.db.get_value("Employee", manager_emp, "department")
				if manager_dept:
					return f"(`tabPerformance Review`.department = '{manager_dept}')"
		
		# Company Employee can only see their own reviews
		if "Company Employee" in frappe.get_roles(user):
			employee_name = frappe.db.get_value("Employee", {"user_id": user}, "name")
			if employee_name:
				return f"(`tabPerformance Review`.employee = '{employee_name}')"
		
		# Default: no access
		return "(`tabPerformance Review`.name = '')"
	
	@staticmethod
	def has_permission(doc, user=None, permission_type="read"):
		"""Custom permission check for Performance Review access"""
		if not user:
			user = frappe.session.user
		
		# System Manager and Company Admin have full access
		if "System Manager" in frappe.get_roles(user) or "Company Admin" in frappe.get_roles(user):
			return True
		
		# Company Manager can access reviews for employees in their department
		if "Company Manager" in frappe.get_roles(user):
			manager_emp = frappe.db.get_value("Employee", {"user_id": user}, "name")
			if manager_emp:
				manager_dept = frappe.db.get_value("Employee", manager_emp, "department")
				if manager_dept and doc.department == manager_dept:
					return True
		
		# Company Employee can only access their own reviews
		if "Company Employee" in frappe.get_roles(user):
			employee_name = frappe.db.get_value("Employee", {"user_id": user}, "name")
			if employee_name and doc.employee == employee_name:
				return True
		
		return False
