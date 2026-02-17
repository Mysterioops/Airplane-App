# Copyright (c) 2026, Adhi and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestShop(IntegrationTestCase):

	def test_rent_amount(self):
		test_shop = frappe.new_doc("Shop")
		test_shop.rent_amount = 1000
		test_shop.shop_no = "R21"
		test_shop.shop_location = "Test Location"
		test_shop.area = 10
		test_shop.status = "Occupied"
		test_shop.airport = "Chennai International"
		test_shop.shop_type = "Stall"
		test_shop.save()
		self.assertEqual(test_shop.rent_amount, 50000)
