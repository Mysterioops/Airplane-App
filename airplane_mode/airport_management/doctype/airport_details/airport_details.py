# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _
from frappe.utils import today

class AirportDetails(Document):
    def validate(self):
        for row in self.shop_details:
            if not row.shop_no:
                continue
            
            # Check if shop_no already assigned to another airport
            existing = frappe.db.exists(
                "Shop Details",
                {
                    "shop_no": row.shop_no,
                    "parent": ["!=", self.name]
                }
            )
            #Throw errow for selecting a selected assigned shop
            if existing:
                frappe.throw(
                    _("Shop is already assigned.")
                    .format(row.shop_no, self.airport_name)
                )

        