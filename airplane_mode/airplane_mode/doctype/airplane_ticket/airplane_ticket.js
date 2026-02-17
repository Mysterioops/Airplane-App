// Copyright (c) 2026, Adhi and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {
        frm.add_custom_button(__('Set Seat'), () => {
            frappe.prompt([
                {fieldname:'seat', label:'Seat Number', fieldtype:'Data'}
            ], (values) => {
                frm.set_value('seat', values.seat);
                frm.save();
            }, __('Assign Seat'));
        });
    }
});
