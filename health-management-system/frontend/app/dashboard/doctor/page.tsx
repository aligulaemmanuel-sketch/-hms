"use client";

import { useEffect, useState } from "react";
import AuthPanel from "../../components/AuthPanel";

const defaultAlertPayload = {
  patient_name: "",
  doctor_name: "",
  doctor_email: "",
  doctor_phone: "",
  issue_type: "medication_skip",
  issue_details: "",
  missed_medication: "",
  missed_dose_time: "",
  current_medications: "",
  channels: "email,sms",
};

export default function DoctorDashboardPage() {
  const [session, setSession] = useState<null | { user: any }>(null);
  const [message, setMessage] = useState("");
  const [alertPayload, setAlertPayload] = useState(defaultAlertPayload);
  const [alertResponse, setAlertResponse] = useState<any>(null);
  const [alertError, setAlertError] = useState("");
  const [alertStatus, setAlertStatus] = useState("");

  useEffect(() => {
    if (session?.user?.full_name) {
      setAlertPayload((prev) => ({ ...prev, doctor_name: session.user.full_name }));
    }
  }, [session]);

  const handleInputChange = (event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = event.target;
    setAlertPayload((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setAlertError("");
    setAlertResponse(null);
    setAlertStatus("Sending alert...");

    try {
      const body = {
        ...alertPayload,
        current_medications: alertPayload.current_medications
          .split(",")
          .map((med) => med.trim())
          .filter(Boolean),
        channels: alertPayload.channels.split(",").map((channel) => channel.trim()),
      };

      const response = await fetch("http://localhost:8000/ai/alerts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Unable to send alert.");
      }

      setAlertResponse(data);
      setAlertStatus("Alert sent successfully.");
      setAlertPayload((prev) => ({ ...prev, issue_details: "", missed_medication: "", missed_dose_time: "", current_medications: "" }));
    } catch (error: any) {
      setAlertError(error.message || "Failed to send alert.");
      setAlertStatus("");
    }
  };

  return (
    <main className="page-shell patient-dashboard">
      {!session ? (
        <>
          <AuthPanel
            allowSignup
            allowedRoles={["doctor"]}
            title="Doctor portal"
            description="Doctors can sign up or log in to manage patient cases and appointments."
            onSuccess={(data) => {
              if (data.role !== "doctor") {
                setMessage("Please sign in with a doctor account.");
                return false;
              }
              setSession({ user: data.user });
              return true;
            }}
          />
          {message ? <p className="form-message">{message}</p> : null}
        </>
      ) : (
        <>
          <section className="dashboard-hero">
            <div>
              <p className="eyebrow">Doctor dashboard</p>
              <h1>Welcome, Dr. {session.user?.full_name || "Doctor"}.</h1>
              <p>Review your schedule, patient notes, and urgent care tasks.</p>
            </div>
            <button className="button button-primary">New patient note</button>
          </section>

          <section className="metric-grid">
            <article className="metric-card">
              <span className="metric-label">Today’s visits</span>
              <strong>7</strong>
              <p>Confirmed appointments and telehealth sessions.</p>
            </article>
            <article className="metric-card">
              <span className="metric-label">Open cases</span>
              <strong>12</strong>
              <p>Patients waiting on review.</p>
            </article>
            <article className="metric-card">
              <span className="metric-label">Urgent notifications</span>
              <strong>2</strong>
              <p>High-priority follow-ups.</p>
            </article>
          </section>

          <section className="card">
            <div className="section-header">
              <div>
                <p className="eyebrow">Medication alert</p>
                <h1>Send a doctor alert</h1>
                <p>Report when a patient skips medication or needs urgent review.</p>
              </div>
            </div>

            <form className="auth-form" onSubmit={handleSubmit}>
              <label>
                Patient name
                <input
                  name="patient_name"
                  value={alertPayload.patient_name}
                  onChange={handleInputChange}
                  placeholder="Jane Doe"
                  required
                />
              </label>

              <label>
                Doctor name
                <input
                  name="doctor_name"
                  value={alertPayload.doctor_name}
                  onChange={handleInputChange}
                  placeholder="Dr. Smith"
                  required
                />
              </label>

              <label>
                Doctor email
                <input
                  type="email"
                  name="doctor_email"
                  value={alertPayload.doctor_email}
                  onChange={handleInputChange}
                  placeholder="dr.smith@example.com"
                />
              </label>

              <label>
                Doctor phone
                <input
                  name="doctor_phone"
                  value={alertPayload.doctor_phone}
                  onChange={handleInputChange}
                  placeholder="+1 555 012 3456"
                />
              </label>

              <label>
                Issue details
                <textarea
                  name="issue_details"
                  value={alertPayload.issue_details}
                  onChange={handleInputChange}
                  placeholder="Patient skipped the evening dose of metformin and reported nausea."
                  rows={4}
                  required
                />
              </label>

              <label>
                Missed medication
                <input
                  name="missed_medication"
                  value={alertPayload.missed_medication}
                  onChange={handleInputChange}
                  placeholder="Metformin"
                  required
                />
              </label>

              <label>
                Missed dose time
                <input
                  name="missed_dose_time"
                  value={alertPayload.missed_dose_time}
                  onChange={handleInputChange}
                  placeholder="2026-04-17 20:00"
                />
              </label>

              <label>
                Current medications
                <input
                  name="current_medications"
                  value={alertPayload.current_medications}
                  onChange={handleInputChange}
                  placeholder="Metformin, Lisinopril"
                />
              </label>

              <label>
                Channels
                <input
                  name="channels"
                  value={alertPayload.channels}
                  onChange={handleInputChange}
                  placeholder="email,sms"
                />
              </label>

              <button type="submit" className="button button-primary">
                Send alert
              </button>

              {alertStatus ? <p className="form-message">{alertStatus}</p> : null}
              {alertError ? <p className="form-message">{alertError}</p> : null}
            </form>

            {alertResponse ? (
              <div className="card" style={{ marginTop: "1.5rem" }}>
                <h2>Alert summary</h2>
                <p>{alertResponse.alert_summary}</p>
                <p>
                  Sent by: <strong>{alertResponse.doctor_name}</strong>
                </p>
                <p>
                  Channels: <strong>{alertResponse.sent_channels.join(", ")}</strong>
                </p>
              </div>
            ) : null}
          </section>
        </>
      )}
    </main>
  );
}
