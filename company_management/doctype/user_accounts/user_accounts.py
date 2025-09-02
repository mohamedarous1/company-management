# Copyright (c) 2024, mohamed arous and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class UserAccounts(Document):
	def validate(self):
		"""Validate user account data"""
		self.validate_email()
		self.validate_username()
	
	def validate_email(self):
		"""Validate email format"""
		import re
		email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
		if not re.match(email_pattern, self.email_address):
			frappe.throw("Please enter a valid email address")
	
	def validate_username(self):
		"""Validate username format"""
		if len(self.username) < 3:
			frappe.throw("Username must be at least 3 characters long")
		
		# Check for special characters
		import re
		if not re.match(r'^[a-zA-Z0-9_]+$', self.username):
			frappe.throw("Username can only contain letters, numbers, and underscores")
