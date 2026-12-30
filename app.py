"""A small Flask app for Shagar Rana's personal portfolio."""

import hmac
import os
import secrets
import warnings

from flask import Flask, Response, abort, flash, redirect, render_template, request, session, url_for

app = Flask(__name__)

production = os.environ.get("APP_ENV", "development").lower() == "production"
secret_key = os.environ.get("SECRET_KEY")
if not secret_key:
    if production:
        raise RuntimeError("Set SECRET_KEY to a long random value before starting in production.")
    secret_key = secrets.token_hex(32)
    warnings.warn("SECRET_KEY is unset; using a temporary key for local development.", RuntimeWarning)

app.config.update(
    SECRET_KEY=secret_key,
    MAX_CONTENT_LENGTH=16 * 1024,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=production,
    PERMANENT_SESSION_LIFETIME=60 * 60,
)


@app.context_processor
def inject_csrf_token():
    """Provide a per-session token for state-changing form submissions."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return {"csrf_token": session["csrf_token"]}


@app.after_request
def add_security_headers(response):
    """Set browser protections and a policy for the page's external assets."""
    response.headers.setdefault(
        "Content-Security-Policy",
        "default-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; "
        "object-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com "
        "https://cdn.jsdelivr.net; font-src 'self' https://fonts.gstatic.com https://cdn.jsdelivr.net; "
        "img-src 'self' data:; upgrade-insecure-requests",
    )
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
    if production:
        response.headers.setdefault("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
    return response


@app.get("/")
def home():
    """Render the single-page portfolio."""
    return render_template("index.html")


@app.get("/sitemap.xml")
def sitemap():
    """Publish the portfolio's public pages for search engine crawlers."""
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://www.shagarrana.com.np/</loc>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
"""
    return Response(xml, mimetype="application/xml")


@app.post("/contact")
def contact():
    """Validate the contact form on the server and show a clear result."""
    submitted_token = request.form.get("csrf_token", "")
    session_token = session.get("csrf_token", "")
    if not session_token or not hmac.compare_digest(submitted_token, session_token):
        abort(400, description="Invalid form token. Reload the page and try again.")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not all((name, email, subject, message)):
        flash("Please complete every field before sending.", "error")
        return redirect(url_for("home") + "#contact")
    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("home") + "#contact")
    if len(name) > 100 or len(email) > 254 or len(subject) > 150 or len(message) > 5000:
        flash("One or more fields are too long. Please shorten them and try again.", "error")
        return redirect(url_for("home") + "#contact")

    flash("Thanks! Your message passed validation. Message delivery is not configured yet.", "success")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    # Use a production WSGI server for deployment; the built-in server is local only.
    app.run(debug=False)


