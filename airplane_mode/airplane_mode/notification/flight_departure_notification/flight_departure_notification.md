Flight {{ doc.name }} departs on
{{ frappe.utils.format_date(doc.date_of_departure, "d MMM yyyy") }}.

[View Flight]({{ frappe.utils.get_url() }}/desk#Form/Airplane%20Flight/{{ doc.name }})
