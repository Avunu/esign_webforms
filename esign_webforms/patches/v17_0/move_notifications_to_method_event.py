# Copyright (c) 2026, Avunu LLC and contributors
# For license information, please see license.txt

import frappe


def execute() -> None:
	"""Move eSign web forms' Notifications from the Custom event, which Frappe 17 dropped, to Method."""
	names = frappe.get_all(
		"Web Form", filters={"esign_notification": ["is", "set"]}, pluck="esign_notification"
	)
	for name in set(names):
		if frappe.db.get_value("Notification", name, "event") == "Custom":
			frappe.db.set_value("Notification", name, "event", "Method")
