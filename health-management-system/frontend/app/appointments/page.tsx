export default function AppointmentsPage() {
  return (
    <main className="page-shell">
      <div className="section-header">
        <div>
          <p className="eyebrow">Appointments</p>
          <h1>Upcoming schedule</h1>
          <p>Manage all upcoming appointments and review patient details from one place.</p>
        </div>
        <button className="button button-primary">New appointment</button>
      </div>

      <section className="appointments-grid">
        <article className="appointment-card">
          <div className="appointment-meta">
            <span className="badge badge-secondary">Consultation</span>
            <span>08:30 AM · Dr. Priya Shah</span>
          </div>
          <h2>Emily Carter</h2>
          <p>Routine follow-up for treatment review and medication adjustment.</p>
          <div className="appointment-footer">
            <span className="status status-confirmed">Confirmed</span>
            <span>Patient ID 78A2</span>
          </div>
        </article>

        <article className="appointment-card">
          <div className="appointment-meta">
            <span className="badge badge-primary">Telemedicine</span>
            <span>10:00 AM · Dr. James Liu</span>
          </div>
          <h2>Marcus Reed</h2>
          <p>Virtual check-in for chronic care and follow-up notes.</p>
          <div className="appointment-footer">
            <span className="status status-scheduled">Scheduled</span>
            <span>Patient ID 92B4</span>
          </div>
        </article>

        <article className="appointment-card">
          <div className="appointment-meta">
            <span className="badge badge-accent">Emergency</span>
            <span>11:30 AM · Dr. Aisha Patel</span>
          </div>
          <h2>Mrs. Angela Kim</h2>
          <p>Urgent review of acute symptoms and care coordination.</p>
          <div className="appointment-footer">
            <span className="status status-in-progress">In progress</span>
            <span>Patient ID 45C8</span>
          </div>
        </article>
      </section>
    </main>
  );
}
