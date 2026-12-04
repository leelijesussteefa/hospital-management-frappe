import frappe
from hospital_management.api import apply_no_cache_headers, get_user_landing_page

def get_context(context):
    apply_no_cache_headers(context)
    user = frappe.session.user

    # 1. Guest redirect to CarePlus login
    if not user or user == "Guest":
        frappe.local.flags.redirect_location = "/frontend?redirect-to=/receptionist_dashboard"
        raise frappe.Redirect

    roles = [r.lower() for r in frappe.get_roles(user)]
    is_admin = (
        user == "Administrator"
        or "system manager" in roles
        or "hospital administrator" in roles
        or "administrator" in roles
    )
    is_receptionist = (
        "receptionist" in roles
        or "front desk" in roles
        or user == "reception@careplus.com"
        or "reception" in user.lower()
    )

    # Route guard: prevent unauthorized cross-access
    if not is_admin and not is_receptionist:
        frappe.local.flags.redirect_location = get_user_landing_page(user)
        raise frappe.Redirect

    context.is_admin = is_admin
    context.is_receptionist = is_receptionist
    context.user = user
    user_doc = frappe.db.get_value("User", user, ["full_name", "first_name"], as_dict=True) or {}
    context.user_fullname = user_doc.get("full_name") or user_doc.get("first_name") or "Front Desk Receptionist"

    # Context Data
    # 1. Total Registered Patients count
    context.total_patients_count = frappe.db.count("Patient")
    
    # 2. Today's Appointments
    today_date = frappe.utils.today()
    context.today_date = today_date
    context.today_appointments = frappe.get_all(
        "Appointments",
        filters={"appointment_date": today_date},
        fields=["name", "patient", "doctor", "appointment_date", "appointment_time", "status", "reason_for_visit", "phone_number"],
        order_by="appointment_time asc"
    )
    context.today_appointments_count = len(context.today_appointments)

    # 3. Doctors list (for appointment booking and duty status)
    context.doctors = frappe.get_all(
        "Doctor",
        fields=["name", "doctor_name", "department", "specialization", "consultation_fee", "is_active", "phone"],
        order_by="doctor_name asc"
    )
    context.active_doctors_count = sum(1 for d in context.doctors if d.get("is_active"))

    # 4. Recently registered patients (latest 25)
    context.recent_patients = frappe.get_all(
        "Patient",
        fields=["name", "patient_name", "email", "phone", "gender", "blood_group", "date_of_birth", "status", "creation"],
        order_by="creation desc",
        limit=25
    )

    context.no_cache = 1
    return context

