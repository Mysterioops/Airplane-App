# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        {
        "fieldname": "airport_name", 
        "label": "Airport Name", 
        "fieldtype": "Link", 
        "options": "Airport", 
        "width": 220
         },
        {
        "fieldname": "city", 
        "label": "City", 
        "fieldtype": "Data", 
        "width": 140
        },
        {
        "fieldname": "code", 
        "label": "Code", 
        "fieldtype": "Data", 
        "width": 80
        },
        {
        "fieldname": "total_shops",
        "label": "Total",
        "fieldtype": "Int",
        "width": 80,
        "align": "right"
        },
        {
        "fieldname": "available_for_lease",
        "label": "Available",
        "fieldtype": "Int",
        "width": 110,
        "align": "right"
        },
        {
        "fieldname": "occupied_shops",
        "label": "Occupied",
        "fieldtype": "Int",
        "width": 110,
        "align": "right"
        },
    ]

    data = []


    # Get Airport Details
    airports = frappe.db.get_all(
        "Airport Details",
        fields=["name", "airport_name", "city", "code", "total_shops"]
    )

    for airport in airports:
        shops = frappe.db.get_all(
            "Shop Details",
            filters={"parent": airport.name},
            fields=["status"]
        )
        
        available = sum(1 for s in shops if s.status == "Available")
        occupied = sum(1 for s in shops if s.status == "Occupied")
        total_from_child = available + occupied

        row = {
            "airport_name": airport.airport_name or airport.name,
            "city": airport.city or "",
            "code": airport.code or "",
            "total_shops": total_from_child or airport.total_shops or 0,
            "available_for_lease": available,
            "occupied_shops": occupied,
        }
        data.append(row)


    return columns, data




	# 