"use client";

import AuthPanel from "../../components/AuthPanel";

export default function LoginPage() {
  return (
    <main className="auth-shell">
      <AuthPanel
        allowSignup
        allowedRoles={["patient", "doctor", "admin"]}
        title="Welcome back"
        description="Login or sign up to access the HMS portal."
      />
    </main>
  );
}
