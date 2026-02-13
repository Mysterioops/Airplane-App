// Copyright (c) 2026, Adhi and contributors
// For license information, please see license.txt
frappe.ui.form.on('Airplane Flight', {
    refresh(frm) {
        if (frm.doc.name) {
            frm.add_custom_button(__('👥 Show Crew'), function() {
                load_crew_table(frm);
            });
        }
        // Update gates on refresh too
        frm.trigger("update_gate_options")
        
    },
    
    update_gate_options(frm) {
    if(frm.doc.source_airport) {
        frappe.db.get_value('Airport', frm.doc.source_airport, 'total_gates', function(r) {
            let total = parseInt(r.total_gates) || 0;
            let options = [];
            for(let i = 1; i <= total; i++) {
                options.push(i.toString());
            }
            frm.set_df_property('gate_no', 'options', options.join('\n'));
            frm.refresh_field('gate_no');
        });
    }
},
    // gate_no: function(frm) {
    //     // ✅ NEW: Check gate conflict when gate_no changes
    //     validate_gate_conflict(frm);
    // },
    
    // departure_time: function(frm) {
    //     // ✅ NEW: Check gate conflict when departure_time changes
    //     validate_gate_conflict(frm);
    // },
    
    source_airport: function(frm) {
        if(frm.doc.source_airport) {
            update_gate_options(frm);
        } else {
            // Clear if no source airport
            frm.set_df_property('gate_no', 'options', '');
            frm.set_value('gate_no', '');
            frm.refresh_field('gate_no');
        }
    }
});

// function validate_gate_conflict(frm) {
//     // Skip validation for new docs or empty fields

//     frappe.call({
//         method: 'frappe.client.get_list',
//         args: {
//             doctype: 'Airplane Flight',
//             filters: {
//                 'source_airport': frm.doc.source_airport,
//                 'gate_no': frm.doc.gate_no,
//                 'name': ['!=', frm.doc.name || '']  // Exclude current flight
//             },
//             fieldname: ['name', 'departure_time', 'arrival_time']
//         },
//         callback: function(r) {
//             if (r.message && r.message.length > 0) {
//                 let conflict = false;
//                 let conflict_msg = '';
                
//                 r.message.forEach(function(flight) {
//                     if (has_time_overlap(frm.doc.departure_time, frm.doc.arrival_time || frm.doc.departure_time, 
//                                        flight.departure_time, flight.arrival_time || flight.departure_time)) {
//                         conflict = true;
//                         conflict_msg += `<strong>${flight.name}</strong> (${flight.departure_time})<br>`;
//                     }
//                 });
                
//                 if (conflict) {
//                     frappe.msgprint({
//                         title: __('Gate Conflict Detected'),
//                         indicator: 'red',
//                         message: `
//                             <div>Gate ${frm.doc.gate_no} at ${frm.doc.source_airport} is already booked!</div>
//                             <br>
//                             <div style="max-height: 200px; overflow-y: auto;">
//                                 Conflicting flights:<br>${conflict_msg}
//                             </div>
//                             <br>
//                             <div>Please choose a different gate or time.</div>
//                         `
//                     });
                    
//                     // Clear the conflicting gate
//                     frm.set_value('gate_no', '');
//                 }
//             }
//         }
//     });
// }



function load_crew_table(frm) {
    frappe.call({
        method: 'frappe.client.get_list',
        args: {
            doctype: 'Crew Members',
            filters: { airplane_assigned: frm.doc.name },
            fields: ['name1', 'role', 'airline']
        },
        callback: function(r) {
            let html = '';
            
            if (!r.message || r.message.length === 0) {
                html = '<p class="text-muted"><em>No crew assigned</em></p>';
            } else {
                html = '<table class="table table-bordered table-sm"><thead><tr><th>Name</th><th>Role</th><th>Airline</th></tr></thead><tbody>';
                
                r.message.forEach(function(crew) {
                    html += '<tr>';
                    html += '<td><strong>' + (crew.name1 || '-') + '</strong></td>';
                    html += '<td>' + (crew.role || '-') + '</td>';
                    html += '<td>' + (crew.airline || '-') + '</td>';
                    html += '</tr>';
                });
                
                html += '</tbody></table>';
            }
            
            // Direct DOM injection for HTML field
            if (frm.fields_dict.crew_html && frm.fields_dict.crew_html.wrapper) {
                $(frm.fields_dict.crew_html.wrapper).html(html);
            }
        }
    });
}
