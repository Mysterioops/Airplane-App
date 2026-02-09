import random
import frappe

def execute():
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"seat": ["is", "not set"]},
        pluck="name"
    )

    for ticket_name in tickets:
        number = random.randint(1, 99)
        letter = random.choice(["A", "B", "C", "D", "E"])
        seat = f"{number}{letter}"

        frappe.db.set_value(
            "Airplane Ticket",
            ticket_name,
            "seat",
            seat
        )

    frappe.db.commit()
