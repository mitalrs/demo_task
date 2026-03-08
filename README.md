# Demo Task — Custom Frappe App

A custom Frappe application built as part of a technical assessment. This app extends the **Item** doctype in ERPNext with the ability to send a summary email containing the latest 5 Sales Invoices for a given item, with each invoice attached as a PDF.

---

## Features

- **Send Email button** added under the Actions menu on the Item detail page
- Fetches the **last 5 submitted Sales Invoices** for the selected item using a server-side whitelisted API
- Generates a **PDF for each invoice** and attaches them to the email
- Uses a **Jinja-based Email Template** stored in the Email Template doctype for clean, maintainable templating
- Email is sent to the logged-in user's email address

---

## Tech Stack

- [Frappe Framework](https://frappeframework.com/) v15
- ERPNext v15
- Python 3
- Jinja2 (via Frappe's `render_template`)
- WeasyPrint (PDF generation via `frappe.get_print`)

---

## Project Structure

```
demo_task/
├── demo_task/
│   ├── api.py                  # Whitelisted server-side function
│   ├── hooks.py                # App hooks and fixture config
│   └── fixtures/
│       └── client_script.json  # Exported Client Script (Item doctype button)
```

---

## Installation

### Prerequisites

- Frappe Bench set up on Ubuntu
- ERPNext installed on your site

### Steps

```bash
# 1. Get the app
bench get-app https://github.com/YOUR_USERNAME/demo_task

# 2. Install on your site
bench --site your-site.localhost install-app demo_task

# 3. Run migrations
bench --site your-site.localhost migrate

# 4. Clear cache
bench --site your-site.localhost clear-cache
```

### After Installation

The Client Script is automatically loaded via fixtures. You will need to create the **Email Template** manually:

1. Go to `Settings > Email Template > New`
2. Set Name: `Sales Invoice Email`
3. Set Subject: `Sales Invoices`
4. Enable **Use HTML**
5. Paste the following in the Response field:

```
Hello,

Here are the latest 5 Sales Invoices for item {{ item_code }}:

{% for inv in invoices %}
{{ inv.name }} - {{ inv.posting_date }}
{% endfor %}

PDFs are attached.
```

6. Save

---

## How It Works

1. Open any **Item** record in ERPNext
2. Click **Actions > Send Email**
3. The app queries the last 5 submitted Sales Invoices containing that item
4. Generates a PDF for each invoice
5. Renders the Jinja email template with invoice names and dates
6. Sends the email with PDFs attached to the logged-in user

---

## API Reference

### `demo_task.api.send_sales_invoice_email`

**Method:** `@frappe.whitelist()`

**Arguments:**

| Parameter | Type | Description |
|---|---|---|
| `item_code` | `str` | The Item Code to fetch invoices for |

**Returns:**
```json
{"message": "Email sent successfully to user@example.com"}
```

---

## License

MIT
