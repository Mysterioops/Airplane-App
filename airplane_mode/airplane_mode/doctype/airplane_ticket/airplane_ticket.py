# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
import random
import string
import frappe
from frappe import _

class AirplaneTicket(Document):

    def validate(self):
        if frappe.flags.in_background_job:
            return
        self.remove_duplicate_add_ons()
        self.calculate_total_amount()
        airline = frappe.db.get_value('Airplane Flight', {'name': self.flight}, 'airplane')
        capacity = frappe.db.get_value('Airplane', {'name': airline}, 'capacity')
        booked_seats = frappe.db.count('Airplane Ticket', {'flight': self.flight})
        if booked_seats >= capacity:
           frappe.throw(_("Capacity is full"))
        
    def on_update(self):
        if self.has_value_changed("gate"):
            frappe.enqueue_doc(
                "Airplane Ticket", self.name, "update_tickets_gate",
                queue="long", timeout=300
            )
        
    def calculate_total_amount(self):#total amount
        total = self.flight_price or 0

        for add_on in self.add_ons:
            total += add_on.amount or 0

        self.total_amount = total

    def remove_duplicate_add_ons(self):#unique
        seen = set()
        unique_add_ons = []

        for add_on in self.add_ons:
            if add_on.item not in seen:
                seen.add(add_on.item)
                unique_add_ons.append(add_on)

        self.add_ons = unique_add_ons

    def before_insert(self):
        number = random.randint(1, 99)
        letter = random.choice(["A", "B", "C", "D", "E"])
        self.seat = f"{number}{letter}"
    def before_submit(self):
        if self.status != "Boarded":
            frappe.throw("You cannot submit this document until you are 'Boarded'.")
    
