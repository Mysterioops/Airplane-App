# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
from frappe import _

class AirplaneFlight(WebsiteGenerator):
    
    def before_validate(self):
        pass
    
    def before_submit(self):
        self.status = "Completed"
    
    def validate(self):
        if self.source_airport and self.gate_no:
            # Check if gate already assigned
            conflicting_flights = frappe.get_all("Airplane Flight",
                filters={
                    "source_airport": self.source_airport,
                    "gate_no": self.gate_no,
                    "date_of_departure": self.date_of_departure,
                    "name": ["!=", self.name or ""],
                    "docstatus": ["!=", 2]  # Not cancelled
                }
            )
            if conflicting_flights:
                frappe.throw(_("Gate {0} already assigned to another flight on {1}").format(
                    self.gate_no, self.date_of_departure))
    def on_update(self):
        # Trigger only if gate changed
        if self.has_value_changed("gate_no"):
            frappe.enqueue(
                "airplane_mode.airplane_mode.doctype.airplane_flight.airplane_flight.update_ticket_gate_numbers",
                queue="default",
                timeout=300,
                flight=self.name,
                new_gate=self.gate_no
            )


# ✅ MUST BE OUTSIDE THE CLASS (NO INDENTATION)
def update_ticket_gate_numbers(flight, new_gate):

    # Get all tickets linked to this flight
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"flight": flight},
        pluck="name"
    )

    # Update each ticket
    for ticket in tickets:
        frappe.db.set_value(
            "Airplane Ticket",
            ticket,
            "gate_no",
            new_gate,
            update_modified=False
        )

    frappe.db.commit()