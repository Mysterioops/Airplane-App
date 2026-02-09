import frappe

def get_context(context):
    context.title = "Flights"

    context.flights = frappe.get_all(
        "Airplane Flight",
        fields=[
            "name",
            "airline",
            "source_airport",
            "destination_airport",
            "departure_date",
            "departure_time",
            "duration"
        ],
        order_by="departure_date asc"
    )
