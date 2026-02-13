# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	columns = [
		{
			"fieldname" : "name",
			"label" : "Airline",
			"fieldtype" : "Link",
			"options" : "Airline",
			"width" : "350"
		},
		{
			"fieldname" : "revenue",
			"label" : "Revenue",
			"fieldtype" : "Currency",
			"options" : "RS",
			"width" : "150"
		}
	]

	a = frappe.get_all("Airplane Ticket",fields=[{"SUM":"total_amount", "AS": "revenue"},"flight.airplane"],group_by="flight")
	data = frappe.get_all("Airline")

	for i in range(len(data)):
		data[i]['revenue'] = 0

	total_revenue = 0
	for i in range(len(a)) :
		t = frappe.get_doc("Airplane",a[i]['airplane'])
		for j in range(len(data)):
			if data[j]['name'] == t.airline :
				data[j]['revenue'] += a[i]['revenue']
				total_revenue += a[i]['revenue']
	

	chart = {
		"data" : {
			"labels" : [x.name for x in data],
			"datasets" : [{ "values" : [x.revenue for x in data]}],
		},
	}
	chart['type'] = 'donut'

	report_summary = [{
		"value" : total_revenue,
		"indicator" : "Green",
		"label" : "Total Revenue",
		"datatype" : "Currency",
	}]

	return columns, data, None , chart, report_summary