"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE_URL ??
  (typeof window !== "undefined"
    ? `${window.location.protocol}//${window.location.hostname}:8000`
    : "http://localhost:8000");

type AuthPanelProps = {
  allowSignup?: boolean;
  allowedRoles: string[];
  title?: string;
  description?: string;
  onSuccess?: (data: { role: string; token: string; user: any }) => boolean | void;
};

export default function AuthPanel({
  allowSignup = true,
  allowedRoles,
  title,
  description,
  onSuccess,
}: AuthPanelProps) {
  const router = useRouter();
  const [isLogin, setIsLogin] = useState(true);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [form, setForm] = useState({
    email: "",
    password: "",
    full_name: "",
    phone: "",
    role: allowedRoles[0] || "patient",
  });

  const showToggle = allowSignup && allowedRoles.length > 0;
  const effectiveIsLogin = showToggle ? isLogin : true;

  useEffect(() => {
    if (!allowSignup) {
      setIsLogin(true);
    }
  }, [allowSignup]);

  const handleChange = (event: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setForm({ ...form, [event.target.name]: event.target.value });
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setLoading(true);
    setMessage("");

    const endpoint = effectiveIsLogin ? "/auth/login" : "/auth/register";
    const payload = {
      email: form.email,
      password: form.password,
      full_name: form.full_name,
      phone: form.phone,
      role: form.role,
    };

    try {
      const response = await fetch(`${API_BASE}${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data = await response.json();

      if (!response.ok) {
        setMessage(data.detail || data.message || "Unable to authenticate.");
        setLoading(false);
        return;
      }

      const role = data.user?.role || form.role;
      const authData = { role, token: data.access_token, user: data.user };
      const proceed = onSuccess ? onSuccess(authData) : true;

      if (proceed === false) {
        setLoading(false);
        return;
      }

      if (data.access_token) {
        window.localStorage.setItem("hms_token", data.access_token);
      }

      const redirectMap: Record<string, string> = {
        patient: "/dashboard/patient",
        doctor: "/dashboard/doctor",
        admin: "/admin/dashboard",
      };
      const redirect = redirectMap[role] ?? "/appointments";
      router.push(redirect);
    } catch (error: any) {
      console.error("Auth request failed:", error);
      setMessage(error?.message || "Server connection failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="auth-card auth-panel">
      {showToggle ? (
        <div className="auth-switch">
          <button type="button" className={effectiveIsLogin ? "toggle active" : "toggle"} onClick={() => setIsLogin(true)}>
            Login
          </button>
          <button type="button" className={!effectiveIsLogin ? "toggle active" : "toggle"} onClick={() => setIsLogin(false)}>
            Sign Up
          </button>
        </div>
      ) : null}

      <div className="auth-form-wrapper">
        <h1>{title ?? (effectiveIsLogin ? "Welcome back" : "Create your account")}</h1>
        <p>{description ?? (effectiveIsLogin ? "Enter your credentials to access the HMS portal." : "Register to begin.")}</p>

        <form onSubmit={handleSubmit} className="auth-form">
          {!effectiveIsLogin && (
            <label>
              Full name
              <input
                type="text"
                name="full_name"
                value={form.full_name}
                onChange={handleChange}
                placeholder="Jane Doe"
                required
              />
            </label>
          )}

          <label>
            Email address
            <input type="email" name="email" value={form.email} onChange={handleChange} placeholder="you@example.com" required />
          </label>

          <label>
            Password
            <input type="password" name="password" value={form.password} onChange={handleChange} placeholder="••••••••" required />
          </label>

          {!effectiveIsLogin && allowedRoles.length > 1 && (
            <label>
              Role
              <select name="role" value={form.role} onChange={handleChange}>
                {allowedRoles.map((role) => (
                  <option key={role} value={role}>
                    {role.charAt(0).toUpperCase() + role.slice(1)}
                  </option>
                ))}
              </select>
            </label>
          )}

          <button className="button button-primary" type="submit" disabled={loading}>
            {loading ? "Working..." : effectiveIsLogin ? "Sign in" : "Create account"}
          </button>
        </form>

        {message ? <p className="form-message">{message}</p> : null}
      </div>
    </section>
  );
}
