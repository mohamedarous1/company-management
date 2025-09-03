import frappe
import json
from datetime import datetime


def log_doctype_operation(doc, method):
	"""
	Log CRUD operations for configured DocTypes
	Excludes sensitive fields as configured in hooks.py
	"""
	if not hasattr(frappe.get_hooks(), 'log_settings'):
		return
		
	log_settings = frappe.get_hooks().log_settings
	doctype_config = next((config for config in log_settings if config.get("doctype") == doc.doctype), None)
	
	if not doctype_config:
		return
		
	operation = method.replace("on_", "").replace("_", " ").title()
	
	if operation.lower() not in doctype_config.get("log_operations", []):
		return
		
	# Prepare log data, excluding sensitive fields
	log_data = {
		"doctype": doc.doctype,
		"name": doc.name,
		"operation": operation,
		"user": frappe.session.user,
		"timestamp": datetime.now().isoformat(),
		"changes": {}
	}
	
	# For updates, log changed fields
	if method == "on_update" and hasattr(doc, '_doc_before_save'):
		exclude_fields = doctype_config.get("exclude_fields", [])
		exclude_fields.extend(['modified', 'modified_by', 'creation', 'owner'])
		
		for field in doc.meta.get_valid_columns():
			if field in exclude_fields:
				continue
				
			old_value = getattr(doc._doc_before_save, field, None)
			new_value = getattr(doc, field, None)
			
			if old_value != new_value:
				log_data["changes"][field] = {
					"old": str(old_value) if old_value is not None else None,
					"new": str(new_value) if new_value is not None else None
				}
	
	# Log to Frappe's built-in logging system
	frappe.logger().info(f"Company Management - {operation}: {doc.doctype} {doc.name}", extra=log_data)


def log_workflow_transition(doc, method):
	"""
	Log workflow state transitions
	"""
	if method != "on_update" or not hasattr(doc, 'workflow_state'):
		return
		
	if hasattr(doc, '_doc_before_save') and doc._doc_before_save.workflow_state != doc.workflow_state:
		log_data = {
			"doctype": doc.doctype,
			"name": doc.name,
			"workflow_transition": {
				"from": doc._doc_before_save.workflow_state,
				"to": doc.workflow_state
			},
			"user": frappe.session.user,
			"timestamp": datetime.now().isoformat()
		}
		
		frappe.logger().info(f"Company Management - Workflow Transition: {doc.doctype} {doc.name}", extra=log_data)
