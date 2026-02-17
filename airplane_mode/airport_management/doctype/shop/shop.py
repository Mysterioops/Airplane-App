# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class Shop(WebsiteGenerator):
	def before_insert(self):
		if not self.rent_amount:
			settings = frappe.get_single("Rent Settings")
			self.rent_amount = settings.rent_amount * self.area
