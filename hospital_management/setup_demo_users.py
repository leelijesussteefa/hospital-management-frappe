import frappe
from frappe.utils.password import update_password


def ensure_role(role_name):
    """Ensure that the role exists and has appropriate desk access and casing."""
    if not frappe.db.exists("Role", role_name):
        role = frappe.get_doc({
            "doctype": "Role",
            "role_name": role_name,
            "desk_access": 1
        })
        role.insert(ignore_permissions=True)
        print(f"Created Role: {role_name}")
    else:
        actual_name = frappe.db.get_value("Role", role_name, "name")
        if actual_name and actual_name != role_name:
            frappe.db.sql(
                "UPDATE `tabRole` SET `name`=%s, `role_name`=%s WHERE `name`=%s",
                (role_name, role_name, actual_name)
            )
            frappe.db.sql(
                "UPDATE `tabHas Role` SET `role`=%s WHERE `role`=%s",
                (role_name, actual_name)
            )
            frappe.db.sql(
                "UPDATE `tabDocPerm` SET `role`=%s WHERE `role`=%s",
                (role_name, actual_name)
            )
            frappe.db.sql(
                "UPDATE `tabCustom DocPerm` SET `role`=%s WHERE `role`=%s",
                (role_name, actual_name)
            )
        print(f"Role already exists: {role_name}")


def ensure_user(email, first_name, last_name, password, roles):
    """Ensure user exists, is enabled, has correct names and roles, and reset password."""
    for r in roles:
        ensure_role(r)
    valid_roles = [r for r in roles if frappe.db.exists("Role", r)]

    if not frappe.db.exists("User", email):
        user = frappe.get_doc({
            "doctype": "User",
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
            "enabled": 1,
            "send_welcome_email": 0,
            "roles": [{"role": r} for r in valid_roles]
        })
        user.insert(ignore_permissions=True)
        print(f"Created User: {email}")
    else:
        user = frappe.get_doc("User", email)
        user.enabled = 1
        user.first_name = first_name
        user.last_name = last_name
        existing_roles = {r.role for r in user.roles}
        for r in valid_roles:
            if r not in existing_roles:
                user.append("roles", {"role": r})
        user.save(ignore_permissions=True)
        print(f"Updated User: {email}")

    update_password(email, password)
    print(f"Updated password for: {email}")


def ensure_patient_doc(email="tharun@gmail.com", name="Tharun K."):
    """Link or create matching Patient document named Tharun K."""
    if frappe.db.exists("Patient", name):
        patient = frappe.get_doc("Patient", name)
        patient.patient_name = name
        patient.email = email
        patient.user_id = email
        if not patient.phone:
            patient.phone = "9876543210"
        patient.status = "Active"
        patient.save(ignore_permissions=True)
        print(f"Updated Patient document: {patient.name}")
        return patient

    old_patient_name = (
        frappe.db.get_value("Patient", {"user_id": email}, "name")
        or frappe.db.get_value("Patient", {"email": email}, "name")
        or ("tharun" if frappe.db.exists("Patient", "tharun") else None)
    )

    if old_patient_name and old_patient_name != name:
        try:
            frappe.rename_doc("Patient", old_patient_name, name, force=True)
            patient = frappe.get_doc("Patient", name)
            patient.patient_name = name
            patient.email = email
            patient.user_id = email
            if not patient.phone:
                patient.phone = "9876543210"
            if not patient.status:
                patient.status = "Active"
            patient.save(ignore_permissions=True)
            print(f"Renamed and updated Patient document to: {name}")
            return patient
        except Exception as e:
            print(f"Could not rename Patient {old_patient_name}: {e}")

    patient = frappe.get_doc({
        "doctype": "Patient",
        "patient_name": name,
        "email": email,
        "user_id": email,
        "phone": "9876543210",
        "gender": "Male",
        "status": "Active"
    })
    patient.insert(ignore_permissions=True)
    print(f"Created Patient document: {patient.name}")
    return patient


def ensure_doctor_doc(email="amali@gmail.com", name="Dr. Amali"):
    """Link or ensure Doctor document for Dr. Amali."""
    doc = None
    if frappe.db.exists("Doctor", name):
        doc = frappe.get_doc("Doctor", name)
    elif frappe.db.exists("Doctor", "Dr.amali"):
        doc = frappe.get_doc("Doctor", "Dr.amali")
    elif frappe.db.exists("Doctor", {"email": email}):
        doc = frappe.get_doc("Doctor", {"email": email})
    elif frappe.db.exists("Doctor", {"user_id": email}):
        doc = frappe.get_doc("Doctor", {"user_id": email})

    if doc:
        doc.email = email
        doc.user_id = email
        doc.save(ignore_permissions=True)
        print(f"Updated Doctor document: {doc.name}")


def seed_demo_users():
    """Seed demo accounts for Patient, Receptionist, Pharmacist, Billing User, and Doctor roles."""
    # Ensure all required roles exist
    for r in [
        "Patient",
        "Receptionist",
        "Pharmacist",
        "Pharmacy Staff",
        "Billing User",
        "Billing Staff",
        "Billing",
        "Doctor",
        "Desk User"
    ]:
        ensure_role(r)

    # 1. Patient: Tharun K.
    ensure_user(
        email="tharun@gmail.com",
        first_name="Tharun",
        last_name="K.",
        password="Password@123",
        roles=["Patient"]
    )
    ensure_patient_doc("tharun@gmail.com", "Tharun K.")

    # 2. Reception Desk: Receptionist
    ensure_user(
        email="reception@careplus.com",
        first_name="Reception",
        last_name="Desk",
        password="Password@123",
        roles=["Receptionist", "Desk User"]
    )

    # 3. Pharmacy Desk: Pharmacist
    ensure_user(
        email="pharmacy@careplus.com",
        first_name="Pharmacy",
        last_name="Desk",
        password="Password@123",
        roles=["Pharmacist", "Pharmacy Staff", "Desk User"]
    )

    # 4. Billing Cashier: Billing User
    ensure_user(
        email="billing@careplus.com",
        first_name="Billing",
        last_name="Cashier",
        password="Password@123",
        roles=["Billing User", "Billing Staff", "Billing", "Accounts User", "Desk User"]
    )

    # 5. Dr. Amali: Doctor
    ensure_user(
        email="amali@gmail.com",
        first_name="Dr.",
        last_name="Amali",
        password="Password@123",
        roles=["Doctor", "Desk User"]
    )
    ensure_doctor_doc("amali@gmail.com", "Dr. Amali")

    # 6. Leo Raj: Patient
    ensure_user(
        email="leoraj@gmail.com",
        first_name="Leo",
        last_name="Raj",
        password="leoleo",
        roles=["Patient"]
    )
    ensure_patient_doc("leoraj@gmail.com", "leo raj")

    frappe.db.commit()
    print("Demo users successfully seeded!")
    return {
        "status": "success",
        "message": "Demo users successfully seeded!"
    }


if __name__ == "__main__":
    seed_demo_users()
