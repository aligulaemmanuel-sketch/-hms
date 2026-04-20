"""
Notification service placeholders for email and SMS reminders.
"""
from typing import List, Optional


def send_sms(phone: str, message: str) -> dict:
    # Placeholder for SMS provider integration, e.g. Twilio.
    print(f"[SMS] Sending to {phone}: {message}")
    return {"channel": "sms", "to": phone, "status": "sent", "message": message}


def send_email(email: str, subject: str, body: str) -> dict:
    # Placeholder for email provider integration, e.g. SendGrid.
    print(f"[EMAIL] Sending to {email}: subject={subject}\n{body}")
    return {"channel": "email", "to": email, "status": "sent", "subject": subject, "body": body}


def build_patient_reminder(patient_name: str, reminder_for: str, due_date: Optional[str] = None) -> str:
    if reminder_for == "checkup":
        return (
            f"Hi {patient_name}, this is your Health Management System reminder to schedule your next checkup. "
            "Keeping regular visits helps you stay on top of your care plan."
        )
    if reminder_for == "prescription":
        return (
            f"Hi {patient_name}, here's a reminder to follow your prescription schedule. "
            "Please take your medication as prescribed and reach out if you have any questions."
        )
    return f"Hi {patient_name}, this is your HMS reminder for {reminder_for}."


def build_doctor_session_reminder(provider_name: str, session_time: Optional[str] = None) -> str:
    if session_time:
        return (
            f"Dr. {provider_name}, you have a scheduled consultation session at {session_time}. "
            "Please review the patient notes and prepare any follow-up actions."
        )
    return (
        f"Dr. {provider_name}, you have an upcoming session today. "
        "Remember to review your schedule and patient requests." 
    )


def build_doctor_alert(
    patient_name: str,
    issue_type: str,
    issue_details: str,
    missed_medication: Optional[str] = None,
    missed_dose_time: Optional[str] = None,
    current_medications: Optional[List[str]] = None,
) -> str:
    alert_lines = [
        f"Patient alert for {patient_name}: {issue_type.replace('_', ' ')}.",
        issue_details,
    ]
    if missed_medication:
        alert_lines.append(f"Missed medication: {missed_medication}.")
    if missed_dose_time:
        alert_lines.append(f"Missed dose time: {missed_dose_time}.")
    if current_medications:
        alert_lines.append(f"Current medications: {', '.join(current_medications)}.")
    alert_lines.append(
        "Please review the patient's adherence status and decide whether to schedule a follow-up or adjust treatment."
    )
    return " ".join(alert_lines)


def dispatch_reminder(
    contact_email: Optional[str],
    contact_phone: Optional[str],
    subject: str,
    body: str,
    channels: List[str],
) -> List[dict]:
    results = []
    if "sms" in channels and contact_phone:
        results.append(send_sms(contact_phone, body))
    if "email" in channels and contact_email:
        results.append(send_email(contact_email, subject, body))
    return results
