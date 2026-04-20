import Link from 'next/link';

export default function HomePage() {
  return (
    <main className="page-shell">
      <section className="hero">
        <div>
          <p className="eyebrow">Health Management</p>
          <h1>Modern care for patients, providers, and admins.</h1>
          <p className="hero-copy">
            A polished platform to track appointments, review records, and keep your care team aligned.
          </p>
          <div className="hero-actions">
            <Link className="button button-primary" href="/appointments">
              View appointments
            </Link>
            <Link className="button button-secondary" href="/login">
              Sign in
            </Link>
          </div>
        </div>
        <div className="hero-card">
          <div className="stat-card">
            <span className="stat-label">Upcoming visits</span>
            <strong>14</strong>
          </div>
          <div className="stat-card">
            <span className="stat-label">Active providers</span>
            <strong>8</strong>
          </div>
          <div className="stat-card">
            <span className="stat-label">Patient tasks</span>
            <strong>32</strong>
          </div>
        </div>
      </section>

      <section className="card-grid">
        <article className="card">
          <h2>Patient dashboard</h2>
          <p>Get a quick overview of patient activity, care plans, and past visits.</p>
          <Link className="card-link" href="/dashboard/patient">
            Open patient portal
          </Link>
        </article>
        <article className="card">
          <h2>Doctor dashboard</h2>
          <p>Manage appointments, review notes, and see your daily schedule.</p>
          <Link className="card-link" href="/dashboard/doctor">
            Open doctor portal
          </Link>
        </article>
        <article className="card">
          <h2>Admin dashboard</h2>
          <p>Oversee users, permissions, and system settings from a central hub.</p>
          <Link className="card-link" href="/admin/dashboard">
            Open admin portal
          </Link>
        </article>
      </section>
    </main>
  );
}
