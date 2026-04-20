import Link from "next/link";

const upcomingAppointments = [
  {
    time: "08:30 AM",
    doctor: "Dr. Priya Shah",
    purpose: "Follow-up on medication",
    status: "Confirmed",
  },
  {
    time: "11:00 AM",
    doctor: "Dr. James Liu",
    purpose: "Routine health review",
    status: "Scheduled",
  },
  {
    time: "02:00 PM",
    doctor: "Dr. Aisha Patel",
    purpose: "Lab results discussion",
    status: "Pending",
  },
];

const medicalHistory = [
  { year: "2024", event: "Seasonal allergy treatment" },
  { year: "2023", event: "Annual physical exam" },
  { year: "2022", event: "Minor knee surgery" },
];

export default function PatientDashboardPage() {
  return (
    <main className="page-shell patient-dashboard">
      <section className="dashboard-hero">
        <div>
          <p className="eyebrow">Patient portal</p>
          <h1>Welcome back, Emily.</h1>
          <p>
            Here is your care summary. Review upcoming visits, recent history, and quick actions for your health journey.
          </p>
        </div>
        <Link className="button button-primary" href="/appointments">
          Book appointment
        </Link>
      </section>

      <section className="metric-grid">
        <article className="metric-card">
          <span className="metric-label">Next appointment</span>
          <strong>08:30 AM · Jun 22</strong>
          <p>Dr. Priya Shah</p>
        </article>

        <article className="metric-card">
          <span className="metric-label">Care team</span>
          <strong>4 members</strong>
          <p>Including doctor, nurse, and lab coordinator</p>
        </article>

        <article className="metric-card">
          <span className="metric-label">Open tasks</span>
          <strong>3</strong>
          <p>Medication review and lab follow-up</p>
        </article>
      </section>

      <section className="dashboard-grid">
        <article className="dashboard-card">
          <div className="card-heading">
            <div>
              <h2>Upcoming appointments</h2>
              <p>Quick glance at your nearest visits.</p>
            </div>
            <span className="badge badge-secondary">3 total</span>
          </div>
          <div className="appointments-table">
            {upcomingAppointments.map((item) => (
              <div key={item.time} className="appointment-row">
                <div>
                  <strong>{item.time}</strong>
                  <p>{item.doctor}</p>
                </div>
                <div>
                  <p>{item.purpose}</p>
                  <span className="status status-confirmed">{item.status}</span>
                </div>
              </div>
            ))}
          </div>
        </article>

        <article className="dashboard-card">
          <div className="card-heading">
            <div>
              <h2>Medical history</h2>
              <p>Recent checkups and care notes.</p>
            </div>
          </div>
          <ul className="history-list">
            {medicalHistory.map((event) => (
              <li key={event.year}>
                <strong>{event.year}</strong>
                <span>{event.event}</span>
              </li>
            ))}
          </ul>
        </article>
      </section>
    </main>
  );
}
