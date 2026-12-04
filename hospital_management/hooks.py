app_name = "hospital_management"
app_title = "Hospital Management"
app_publisher = "leeli"
app_description = "Hospital Management System for managing patients"
app_email = "leelip642@gmail.com"
app_license = "mit"
app_logo_url = "/assets/frappe/images/frappe-framework-logo.svg"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": "hospital_management",
		"logo": "/assets/frappe/images/frappe-framework-logo.svg",
		"title": "Hospital Management",
		"route": "/desk",
	}
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/hospital_management/css/hospital_management.css"
# app_include_js = "/assets/hospital_management/js/hospital_management.js"

# include js, css files in header of web template
# web_include_css = "/assets/hospital_management/css/hospital_management.css"
# web_include_js = "/assets/hospital_management/js/hospital_management.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "hospital_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "hospital_management/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"
# website_user_home_page = "desk"

# website user home page (hook method ensures System Users -> desk, Patients -> patient_dashboard)
get_website_user_home_page = "hospital_management.api.get_website_user_home_page"

# Website Route Rules
# --------------------
# Route rules for custom portal pages.
# Standard Frappe paths (/login, /app, /desk) are never overridden
# so native Frappe authentication and desk routes remain functional.
website_route_rules = [
    {"from_route": "/billing", "to_route": "billing"},
    {"from_route": "/pharmacy_desk", "to_route": "pharmacy_dashboard"},
    {"from_route": "/receptionist_dashboard", "to_route": "receptionist_dashboard"},
]

after_migrate = "hospital_management.setup_demo_users.seed_demo_users"

# Website Redirects
# -----------------
# Standard Frappe routes remain intact.
# website_redirects = [
#     {"source": r"/$", "target": "/login"},
# ]


# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "hospital_management.utils.jinja_methods",
# 	"filters": "hospital_management.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "hospital_management.install.before_install"
# after_install = "hospital_management.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "hospital_management.uninstall.before_uninstall"
# after_uninstall = "hospital_management.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "hospital_management.utils.before_app_install"
# after_app_install = "hospital_management.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "hospital_management.utils.before_app_uninstall"
# after_app_uninstall = "hospital_management.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "hospital_management.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "hospital_management.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"hospital_management.tasks.all"
# 	],
# 	"daily": [
# 		"hospital_management.tasks.daily"
# 	],
# 	"hourly": [
# 		"hospital_management.tasks.hourly"
# 	],
# 	"weekly": [
# 		"hospital_management.tasks.weekly"
# 	],
# 	"monthly": [
# 		"hospital_management.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "hospital_management.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "hospital_management.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "hospital_management.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "hospital_management.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["hospital_management.utils.before_request"]
after_request = ["hospital_management.api.set_portal_cache_headers"]

# Job Events
# ----------
# before_job = ["hospital_management.utils.before_job"]
# after_job = ["hospital_management.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"hospital_management.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


# Document Events
# ---------------
doc_events = {
    "Appointments": {
        "after_insert": "hospital_management.api.send_booking_confirmation"
    }
}

# Scheduled Tasks (Appointment Reminders every 15 minutes)
# ---------------
scheduler_events = {
    "cron": {
        "*/15 * * * *": [
            "hospital_management.api.send_appointment_reminders"
        ]
    }
}
