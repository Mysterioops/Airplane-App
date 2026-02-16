import frappe

def send_rent_reminders():
    
    settings = frappe.get_single("Reminder Settings")

    # Stop if disabled
    if not settings.enable:
        return

    tenants = frappe.get_all(
        "Tenant Details",
        filters={"email": ["!=", ""]},
        fields=["email"]
    )

    # Extract only email values into a list
    email_list = [tenant.email for tenant in tenants]

    if email_list:
        frappe.sendmail(
            recipients=email_list,
            subject="Rent Reminder",
            message="""
            Dear Tenant,

            This is a reminder to pay your monthly rent.

            Thank you,
            Airport Management
            """
        )
