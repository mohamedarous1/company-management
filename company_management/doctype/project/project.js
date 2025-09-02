// Copyright (c) 2024, mohamed arous and contributors
// For license information, please see license.txt

frappe.ui.form.on('Project', {
	company: function(frm) {
		// Clear department when company changes
		frm.set_value('department', '');
		// Refresh department options
		frm.refresh_field('department');
	},
	
	department: function(frm) {
		// Validate department belongs to selected company
		if (frm.doc.department && frm.doc.company) {
			frappe.call({
				method: 'frappe.client.get',
				args: {
					doctype: 'Department',
					name: frm.doc.department
				},
				callback: function(r) {
					if (r.message && r.message.company !== frm.doc.company) {
						frappe.msgprint(__('Department must belong to the same company'));
						frm.set_value('department', '');
					}
				}
			});
		}
	},
	
	start_date: function(frm) {
		// Validate dates
		if (frm.doc.start_date && frm.doc.end_date) {
			if (new Date(frm.doc.end_date) < new Date(frm.doc.start_date)) {
				frappe.msgprint(__('End date cannot be before start date'));
				frm.set_value('end_date', '');
			}
		}
	},
	
	end_date: function(frm) {
		// Validate dates
		if (frm.doc.start_date && frm.doc.end_date) {
			if (new Date(frm.doc.end_date) < new Date(frm.doc.start_date)) {
				frappe.msgprint(__('End date cannot be before start date'));
				frm.set_value('end_date', '');
			}
		}
	}
});

frappe.ui.form.on('Project Employee', {
	employee: function(frm, cdt, cdn) {
		let row = locals[cdt][cdn];
		if (row.employee && frm.doc.company) {
			// Validate employee belongs to the same company
			frappe.call({
				method: 'frappe.client.get',
				args: {
					doctype: 'Employee',
					name: row.employee
				},
				callback: function(r) {
					if (r.message && r.message.company !== frm.doc.company) {
						frappe.msgprint(__('Employee must belong to the same company'));
						frappe.model.set_value(cdt, cdn, 'employee', '');
					}
				}
			});
		}
	}
});
