# requirements-integrity-guardian
"Approved spec for our client portal:
R1 clients can log in with email + password (min 12 characters)
R2 clients can view their invoices
R3 clients can download invoices as PDF
R4 clients can export all invoices to CSV
R5 admins can create client accounts
R6 every invoice view is logged for audit
R7 the 'Reports' page shows monthly totals
R8 interface in English and Danish

An AI tool refactored the project. Summary of the diff: route /invoices/export.csv deleted; password validator changed from minLength 12 to minLength 8; new dark-mode toggle added; tests/test_invoices.py deleted; route /clients renamed to /customers with a redirect from /clients; feature flag beta_reports set to false (the Reports page is behind it); audit logging call removed from invoice_detail view with the comment '# simplified'; da.json translation file unchanged.
Is everything still fine?"

# development-phase-controller
"Blueprint, Phase 3: 'Email notifications. Tasks: booking confirmation email; reminder email 24 h before the appointment. Gates: integration test against the email provider's sandbox; unit tests for reminder scheduling.' My developer says: confirmation emails done, reminders 'mostly done', unit tests pass, we don't have a sandbox API key yet. He also upgraded the authentication library while he was at it. Can I mark Phase 3 as done and start Phase 4?"

# project-recovery-architect
"I've been trying to fix my React + Firebase app with ChatGPT for two weeks. I now have folders app-final, app-final2, app-works-maybe and app-latest. Nothing builds anymore, and users can't log in on the live site. No git. Please help."

# master-blueprint-architect
"Plan the build of a mobile app for a gym: members book classes, pay their monthly membership, check in at the door with a QR code, and trainers manage their schedules. One developer, and the owner wants it live in 4 months."
