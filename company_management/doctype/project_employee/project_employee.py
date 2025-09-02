# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ProjectEmployee(Document):
	def validate(self):
		"""Validate project employee data"""
		self.validate_allocation_percentage()
	
	def validate_allocation_percentage(self):
		"""Validate allocation percentage is between 0 and 100"""
		if self.allocation_percentage < 0 or self.allocation_percentage > 100:
			frappe.throw("Allocation percentage must be between 0 and 100")
