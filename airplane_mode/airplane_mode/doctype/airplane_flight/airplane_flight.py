# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

# import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):
	pass
	def before_submit(self):
		
		self.status = f"Completed"