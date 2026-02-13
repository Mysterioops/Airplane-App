# Copyright (c) 2026, Adhi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _

class CrewMembers(Document):
    
    def validate(self):
        """Custom validation - runs before save"""
        if self.airplane_assigned and self.airline:
            self.validate_crew_composition()
    
    def validate_crew_composition(self):
        """Validate AFTER accounting for current record"""
        airplane = self.airplane_assigned
        airline = self.airline
        
        # Get EXISTING crew (excluding current unsaved record)
        existing_crew = frappe.get_all("Crew Members",
            filters={
                "airplane_assigned": airplane,
                "airline": airline,
                "name": ["!=", self.name or ""]  # Exclude current record
            },
            fields=["role"]
        )
        
        # Count CURRENT record + existing records
        current_role_counts = {
            "Captain": 0,
            "First Officer": 0, 
            "Flight Engineer": 0,
            "Passenger Cabin Crew": 0
        }
        
        # Add current record to count
        if self.role in current_role_counts:
            current_role_counts[self.role] += 1
        
        # Add existing records
        for crew in existing_crew:
            if crew.role in current_role_counts:
                current_role_counts[crew.role] += 1
        
        # Validation rules
        errors = []
        if current_role_counts["Captain"] > 1:
            errors.append(f"Only 1 Captain allowed: {current_role_counts['Captain']}/1")
        if current_role_counts["First Officer"] > 1:
            errors.append(f"Only 1 First Officer allowed: {current_role_counts['First Officer']}/1")
        if current_role_counts["Flight Engineer"] > 2:
            errors.append(f"Max 2 Flight Engineers: {current_role_counts['Flight Engineer']}/2")
        if current_role_counts["Passenger Cabin Crew"] > 8:
            errors.append(f"Max 8 Cabin Crew: {current_role_counts['Passenger Cabin Crew']}/8")
        
        if errors:
            frappe.throw("<br>".join(errors), title="Crew Validation Failed")
