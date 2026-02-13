import frappe
from frappe.utils import today, add_days

def send_rent_reminders():
    doc = frappe.new_doc("ToDo")
    doc.description = "Test Scheduler from f.py"
    doc.save()
    # settings = frappe.get_single("Rent Reminder Settings")
    # if not settings.enable_rent_reminder:
    #     return
        
    # reminder_days = settings.reminder_days_before_due
    # due_date = add_days(today(), reminder_days)
    
    # payments = frappe.get_all("Rent Payment",
    #     filters={"due_date": due_date, "docstatus": 0},
    #     fields=["*"]
    # )
    
    # for payment in payments:
    #     tenant = frappe.get_doc("Tenant Details", payment.tenant_name)
    #     frappe.sendmail(
    #         recipients=tenant.email,
    #         template="Rent Due Reminder",
    #         doc=settings,
    #         context={"doc": payment, "tenant": tenant}
    #     )