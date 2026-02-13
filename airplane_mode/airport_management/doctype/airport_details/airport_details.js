// Copyright (c) 2026, Adhi and contributors
// For license information, please see license.txt

//Add shop of child table row and put it into 
// frappe.ui.form.on('Airport Details', {
//     shop_details_add: function(frm, cdt, cdn) {
//         let selected_shops = frm.doc.shop_details?.map(row => row.shop_no).filter(s => s) || [];
//         frm.fields_dict.shop_details.grid.get_field('shop_no').get_query = function() {
//             return {
//                 filters: {
//                     "name": ["not in", selected_shops]
//                 }
//             };
//         };
//         frm.fields_dict.shop_details.grid.refresh();
//     }
// });
