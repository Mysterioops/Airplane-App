// Copyright (c) 2026, Adhi and contributors
// For license information, please see license.txt

frappe.ui.form.on('Airplane Ticket', {
    refresh: function(frm) {
        if (frm.doc.crew_members && frm.doc.crew_members.length > 0) {
            frm.add_custom_button(__('View Crew'), function() {
                // Dialog code from previous response
                let dialog = new frappe.ui.Dialog({
                    title: __('Crew Members Details'),
                    fields: [ /* table fields as before */ ],
                    // ... rest of dialog
                });
                dialog.show();
            }, __('Seats'));  // Group label to place near "Set Seat"
        }
    }
});
