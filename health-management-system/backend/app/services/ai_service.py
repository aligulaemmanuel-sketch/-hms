def call_ai_service(prompt: str):
    return {"prompt": prompt, "result": "AI placeholder response"}


def generate_followup_plan(
    patient_name: str,
    appointment_summary: str,
    medications: list,
    doctor_name: str = None,
    last_visit_date: str = None,
):
    context = [
        f"Patient: {patient_name}",
        f"Appointment summary: {appointment_summary}",
    ]
    if doctor_name:
        context.append(f"Attending physician: Dr. {doctor_name}")
    if last_visit_date:
        context.append(f"Last visit date: {last_visit_date}")
    if medications:
        context.append(f"Current medications: {', '.join(medications)}")

    prompt = (
        "Generate a follow-up care plan using the following context: "
        + " | ".join(context)
        + ". Include any prescription follow-up advice and patient adherence recommendations."
    )
    return {
        "patient_name": patient_name,
        "appointment_summary": appointment_summary,
        "prescription_followup": [
            {"medication": med, "reminder": f"Continue taking {med} as directed and report any side effects."}
            for med in medications
        ],
        "advice": (
            "Schedule a follow-up visit in 2-4 weeks, monitor symptoms daily, and contact your care team if anything changes."
        ),
        "subscription_recommendation": (
            "Consider a premium HMS plan for automated medication reminders, refill scheduling, and clinician check-ins."
        ),
        "ai_notes": call_ai_service(prompt)["result"],
    }


def summarize_prescription_followup(medications: list):
    return {
        "prescription_summary": medications,
        "recommendation": (
            "Keep adherence high by setting reminders, tracking doses, and checking in if any medication changes are needed."
        ),
    }
