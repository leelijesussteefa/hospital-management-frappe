"""
CarePlus Hospital Management - Pharmacy API Module
Provides pharmacy dispensing, stock validation, and billing endpoints.
"""
import frappe
from hospital_management.api import (
    dispense_prescription as _dispense_prescription,
    dispense_prescription_and_bill as _dispense_prescription_and_bill,
    add_medicine as _add_medicine,
    get_pharmacy_queue as _get_pharmacy_queue,
    get_pending_prescriptions as _get_pending_prescriptions,
    cancel_empty_prescription as _cancel_empty_prescription,
    cancel_prescription as _cancel_prescription,
    cleanup_empty_prescriptions as _cleanup_empty_prescriptions
)
from hospital_management.services.inventory_service import (
    get_medicine_stock_info,
    get_warehouse_with_stock,
    get_company_and_account_defaults,
    get_or_create_customer_for_patient
)

@frappe.whitelist(allow_guest=True)
def get_pending_prescriptions(search=None, limit=100, **kwargs):
    """Returns pending prescriptions where medication items count is greater than 0."""
    return _get_pending_prescriptions(search=search, limit=limit, **kwargs)

@frappe.whitelist(allow_guest=True)
def get_pharmacy_queue(status=None, search=None, limit=100):
    """Returns pharmacy prescription queue excluding zero-item pending orders."""
    return _get_pharmacy_queue(status=status, search=search, limit=limit)

@frappe.whitelist(allow_guest=True)
def cancel_empty_prescription(prescription_id=None, name=None, **kwargs):
    """Dismisses and cancels an empty prescription order."""
    return _cancel_empty_prescription(prescription_id=prescription_id, name=name, **kwargs)

@frappe.whitelist(allow_guest=True)
def cancel_prescription(prescription_id=None, name=None, **kwargs):
    """Alias for cancel_empty_prescription."""
    return _cancel_prescription(prescription_id=prescription_id, name=name, **kwargs)

@frappe.whitelist(allow_guest=True)
def cleanup_empty_prescriptions(action="cancel"):
    """Cleanup empty prescription records with 0 items."""
    return _cleanup_empty_prescriptions(action=action)

@frappe.whitelist(allow_guest=True)
def dispense_prescription_and_bill(prescription_id, payment_method="Cash", notes=None):
    """Dispense prescription and generate billing invoice with ignore_permissions=True."""
    return _dispense_prescription_and_bill(prescription_id, payment_method=payment_method, notes=notes)

@frappe.whitelist(allow_guest=True)
def dispense_prescription(prescription_id, payment_method="Cash", notes=None):
    """Alias for dispense_prescription_and_bill."""
    return _dispense_prescription(prescription_id, payment_method=payment_method, notes=notes)

@frappe.whitelist(allow_guest=True)
def add_medicine(medicine_name=None, batch_number=None, price=0.0, quantity=0, threshold=None, expiry_date=None, **kwargs):
    """Create or update medicine in inventory with ignore_permissions=True."""
    return _add_medicine(
        medicine_name=medicine_name,
        batch_number=batch_number,
        price=price,
        quantity=quantity,
        threshold=threshold,
        expiry_date=expiry_date,
        **kwargs
    )

__all__ = [
    "dispense_prescription",
    "dispense_prescription_and_bill",
    "add_medicine",
    "get_pending_prescriptions",
    "get_pharmacy_queue",
    "cancel_empty_prescription",
    "cancel_prescription",
    "cleanup_empty_prescriptions",
    "get_medicine_stock_info",
    "get_warehouse_with_stock",
    "get_company_and_account_defaults",
    "get_or_create_customer_for_patient"
]
