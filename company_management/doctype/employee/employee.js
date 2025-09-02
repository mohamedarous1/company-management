// Copyright (c) 2024, mohamed arous and contributors
// For license information, please see license.txt

frappe.ui.form.on('Employee', {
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
	
	hired_on: function(frm) {
		// Calculate days employed when hired_on changes
		if (frm.doc.hired_on) {
			const today = new Date();
			const hiredDate = new Date(frm.doc.hired_on);
			const diffTime = Math.abs(today - hiredDate);
			const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
			frm.set_value('days_employed', diffDays);
		} else {
			frm.set_value('days_employed', 0);
		}
	}
});
