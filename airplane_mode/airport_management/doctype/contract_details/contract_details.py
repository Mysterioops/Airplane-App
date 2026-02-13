# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document
from frappe.utils import date_diff, getdate

class Contractdetails(Document):
    def validate(self):
        if self.start_date and self.end_date:
            days = date_diff(getdate(self.end_date), getdate(self.start_date))
            self.contract_period = f"{days} days" if days > 0 else "0 days"
            if self.end_date < self.start_date:
                frappe.throw("End Date cannot be before Start Date")
    def on_submit(self):
        self.status = "Occupied"
	