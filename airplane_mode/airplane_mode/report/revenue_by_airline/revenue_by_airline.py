# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)

    return columns, data, None, get_chart(data), get_report_summary(data)


def get_columns():
    columns = [
        {
            "label": _("Airline"),
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": "150"
        },
        {
            "label": _("Revenue"),
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": "150"
        },
    ]
    return columns


def get_data(filters=None):
    # Get ALL airlines first (for 0 revenue inclusion)
    all_airlines = [d.name for d in frappe.get_all("Airline", fields=["name"])]
    
    # Step 1: Get submitted tickets with flight info
    tickets = frappe.get_all(
        "Airplane Ticket",
        fields=["flight", "total_amount"],
        filters={"docstatus": 1}
    )
    
    # Step 2: Aggregate in Python by airline (via flights)
    revenue_by_airline = {airline: 0 for airline in all_airlines}
    for ticket in tickets:
        flight = frappe.get_value("Airplane Flight", ticket.flight, "airplane")
        airline = frappe.get_value("Airplane", flight, "airline")
        if airline:
            revenue_by_airline[airline] += ticket.total_amount
    
    # Convert to report format
    data = [{"airline": airline, "revenue": revenue} 
            for airline, revenue in revenue_by_airline.items()]
    return data


def get_chart(data):
    # The report has a Donut Chart with the distribution of revenue by airlines.
    chart = {
        'data': {
            'labels': [d['airline'] for d in data],
            'datasets': [{
                'values': [d['revenue'] for d in data]
            }]
        },
        'type': 'donut'
    }
    return chart


def get_report_summary(data=None):
    # The report has a summary section which shows the Total Revenue. It also has a total row.
    total_revenue = sum(d['revenue'] for d in data or [])
    return [{"label": "Total Revenue", "value": total_revenue, "indicator": "Green"}]


# Airline is a Link type column and revenue is a Currency type column. (Already in get_columns)
# Even Airlines with 0 revenue are included. (Handled in get_data)
