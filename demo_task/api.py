import frappe              
from frappe import _
                                                                                
   
@frappe.whitelist()                                                           
def send_sales_invoice_email(item_code):
    # Step 1: Fetch last 5 submitted Sales Invoices containing this item
    invoices = frappe.db.sql(
        """
        SELECT DISTINCT
              si.name,
              si.posting_date,
              si.customer,
              si.grand_total
          FROM
              `tabSales Invoice` si
              INNER JOIN `tabSales Invoice Item` sii ON sii.parent = si.name
          WHERE
              sii.item_code = %(item_code)s
              AND si.docstatus = 1
          ORDER BY
              si.posting_date DESC
          LIMIT 5
        """,
        {"item_code": item_code},
        as_dict=True,
    )

    if not invoices:
        frappe.throw(_("No submitted Sales Invoices found for item:{0}").format(item_code))

    # Step 2: Generate PDF for each invoice and collect as  attachments     
    attachments = []
    for inv in invoices:
      try:
          pdf_content = frappe.get_print(
              doctype="Sales Invoice",
              name=inv["name"],
              print_format="Standard",
              as_pdf=True,
              no_letterhead=1,
          )
          attachments.append({
              "fname": "{0}.pdf".format(inv["name"]),
              "fcontent": pdf_content,
          })
      except Exception:
          pass


    # Step 3: Render Jinja email template from Email Template doctype
    template = frappe.get_doc("Email Template", "Sales Invoice Email")
    email_body = frappe.render_template(
        template.response_html,
        {
          "item_code": item_code,
          "invoices": invoices,
        },
    )


    # Step 4: Send email to the logged-in user
    recipient = frappe.db.get_value("User",frappe.session.user, "email")

    frappe.sendmail(
        recipients=[recipient],
        subject=_("Sales Invoices for Item: {0}").format(item_code),
        message=email_body,
        attachments=attachments,
        now=True,
    )

    return {"message": "Email sent successfully to {0}".format(recipient)}
