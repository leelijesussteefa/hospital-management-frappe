import frappe

def get_context(context):
    user = frappe.session.user
    if user and user != "Guest":
        redirect_to = frappe.form_dict.get("redirect-to")
        if redirect_to and redirect_to.startswith("/") and not redirect_to.startswith("//"):
            frappe.local.flags.redirect_location = redirect_to
            raise frappe.Redirect

        roles = [r.lower() for r in frappe.get_roles(user)]
        is_admin = user == "Administrator" or "system manager" in roles or "administrator" in roles or "hospital administrator" in roles
        is_receptionist = (
            "receptionist" in roles
            or "front desk" in roles
            or user == "reception@careplus.com"
            or user.lower().startswith("reception@")
        )
        is_pharmacy = (
            "pharmacist" in roles
            or "pharmacy staff" in roles
            or user == "pharmacy@careplus.com"
            or user.lower().startswith("pharmacy@")
        )
        is_billing = (
            any(r in roles for r in ["billing", "billing staff", "accounts user", "accounts manager"])
            or user == "billing@careplus.com"
            or user.lower().startswith("billing@")
        )
        is_doctor = (
            "doctor" in roles
            or "healthcare practitioner" in roles
            or frappe.db.exists("Doctor", {"user_id": user})
        )
        is_patient = (
            "patient" in roles
            or frappe.db.exists("Patient", {"user_id": user})
            or frappe.db.exists("Patient", {"email": user})
        )

        if is_admin:
            frappe.local.flags.redirect_location = "/admin_dashboard"
            raise frappe.Redirect
        elif is_receptionist:
            frappe.local.flags.redirect_location = "/receptionist_dashboard"
            raise frappe.Redirect
        elif is_pharmacy:
            frappe.local.flags.redirect_location = "/pharmacy_dashboard"
            raise frappe.Redirect
        elif is_billing:
            frappe.local.flags.redirect_location = "/billing"
            raise frappe.Redirect
        elif is_doctor:
            frappe.local.flags.redirect_location = "/doctor_dashboard"
            raise frappe.Redirect
        elif is_patient:
            frappe.local.flags.redirect_location = "/patient_dashboard"
            raise frappe.Redirect
        else:
            frappe.local.flags.redirect_location = "/patient_dashboard"
            raise frappe.Redirect

    try:
        context.no_cache = 1
    except AttributeError:
        if isinstance(context, dict):
            context["no_cache"] = 1
    return context
