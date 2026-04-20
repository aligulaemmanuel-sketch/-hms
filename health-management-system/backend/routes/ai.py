from fastapi import APIRouter, HTTPException

from app.schemas_pkg.ai import (
    AIFollowupRequest,
    AIFollowupResponse,
    ReminderRequest,
    ReminderResponse,
    AlertRequest,
    AlertResponse,
)
from app.services.ai_service import generate_followup_plan, summarize_prescription_followup
from app.services.notification_service import (
    build_doctor_session_reminder,
    build_patient_reminder,
    build_doctor_alert,
    dispatch_reminder,
)

router = APIRouter()

@router.post('/consult', response_model=AIFollowupResponse)
def ai_consult(request: AIFollowupRequest):
    if not request.patient_name or not request.appointment_summary:
        raise HTTPException(status_code=400, detail="patient_name and appointment_summary are required")

    followup = generate_followup_plan(
        request.patient_name,
        request.appointment_summary,
        request.medications,
        doctor_name=request.doctor_name,
        last_visit_date=request.last_visit_date,
    )
    summary = summarize_prescription_followup(request.medications)

    return {
        "followup_plan": followup["advice"],
        "prescription_followup": followup["prescription_followup"],
        "recommendation": summary["recommendation"],
        "ai_notes": followup["ai_notes"],
        "subscription_recommendation": followup.get(
            "subscription_recommendation",
            "Ask your care manager about premium follow-up and reminder plans for enhanced medication adherence."
        ),
    }

@router.post('/reminders', response_model=ReminderResponse)
def ai_reminders(request: ReminderRequest):
    if not request.contact_email and not request.contact_phone:
        raise HTTPException(status_code=400, detail="At least one contact channel must be provided")

    if request.reminder_for == "doctor_session":
        if not request.provider_name:
            raise HTTPException(status_code=400, detail="provider_name is required for doctor_session reminders")
        body = build_doctor_session_reminder(request.provider_name, request.session_time)
        subject = "Doctor session reminder"
        recipient_name = request.provider_name
    else:
        if not request.patient_name:
            raise HTTPException(status_code=400, detail="patient_name is required for patient reminders")
        body = build_patient_reminder(request.patient_name, request.reminder_for, request.due_date)
        subject = "Health checkup reminder"
        recipient_name = request.patient_name

    messages = dispatch_reminder(request.contact_email, request.contact_phone, subject, body, request.channels)
    if not messages:
        raise HTTPException(
            status_code=400,
            detail="No reminders were sent. Verify that email or phone contact details are provided for the selected channels.",
        )
    sent_channels = [msg["channel"] for msg in messages]

    return {
        "patient_name": recipient_name,
        "reminder_for": request.reminder_for,
        "sent_channels": sent_channels,
        "messages": messages,
        "monetization_offer": (
            "Upgrade to HMS premium reminders for automatic refill tracking, care-team follow-up, and multi-channel escalation."
        ),
    }

@router.post('/alerts', response_model=AlertResponse)
def ai_alert(request: AlertRequest):
    if not request.doctor_email and not request.doctor_phone:
        raise HTTPException(status_code=400, detail="At least one doctor contact channel must be provided")
    if request.issue_type == "medication_skip" and not request.missed_medication:
        raise HTTPException(status_code=400, detail="missed_medication is required for medication skip alerts")

    alert_body = build_doctor_alert(
        request.patient_name,
        request.issue_type,
        request.issue_details,
        request.missed_medication,
        request.missed_dose_time,
        request.current_medications,
    )
    subject = f"Alert: {request.patient_name} {request.issue_type.replace('_', ' ')}"
    messages = dispatch_reminder(
        request.doctor_email,
        request.doctor_phone,
        subject,
        alert_body,
        request.channels,
    )
    if not messages:
        raise HTTPException(
            status_code=400,
            detail="No alert was sent. Verify the doctor's email or phone contact details.",
        )

    return {
        "doctor_name": request.doctor_name,
        "patient_name": request.patient_name,
        "issue_type": request.issue_type,
        "alert_summary": alert_body,
        "sent_channels": [msg["channel"] for msg in messages],
        "messages": messages,
        "escalation_recommendation": (
            "Consider scheduling an urgent follow-up or enabling premium non-adherence monitoring for faster care-team responses."
        ),
    }
