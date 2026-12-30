# Shagar Rana — Personal Portfolio

A responsive, single-page portfolio built with Python, Flask, HTML, CSS, and JavaScript.

## Run in VS Code

1. Install Python 3 and the Python extension for VS Code.
2. Open the `shagar-portfolio` folder in VS Code (`File → Open Folder…`).
3. Open the integrated terminal (`Terminal → New Terminal`).
4. Create a virtual environment and activate it:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install the dependency and start Flask. On Windows, use `py`; on macOS/Linux, use `python3`:
   ```bash
   python3 -m pip install -r requirements.txt
   python3 app.py
   ```
   In Windows PowerShell, run `py -m pip install -r requirements.txt` and then `py app.py`.

6. Open `http://127.0.0.1:5000` in a browser. Stop the local server with `Ctrl+C`.

The XML sitemap is available at `/sitemap.xml` and lists the public portfolio page.

## Deploy securely

- Set `APP_ENV=production` and set `SECRET_KEY` to a private random value of at least 32 bytes. For example, generate one with `python -c "import secrets; print(secrets.token_hex(32))"` and store it in your hosting provider's secret settings. Production startup fails if `SECRET_KEY` is missing.
- Serve the app behind a production WSGI server and HTTPS reverse proxy. The built-in Flask server is for local development only.
- Production cookies use `Secure`, `HttpOnly`, and `SameSite=Lax`. The app also sets a Content Security Policy and other browser security headers.

## Make it yours

- Replace the initials in the hero card with your own image when you have one. Put the image in `static/images/` and update the profile markup in `templates/index.html`.
- Replace the email, phone, location, GitHub, and LinkedIn placeholders with details you want to publish.
- The contact form sends messages to `xyzranasagar4@gmail.com` through Gmail SMTP. Set `SMTP_USERNAME` to a Gmail account and `SMTP_APP_PASSWORD` to that account's Google app password in your hosting provider's secret settings. Never commit the app password.
- Gmail SMTP defaults to `smtp.gmail.com:465` with SSL. Set `SMTP_HOST` or `SMTP_PORT` only if your mail provider requires different values.
- Contact submissions use a CSRF token and request bodies are capped at 16 KB.

## Files

- `app.py` — Flask routes and contact form validation
- `templates/index.html` — portfolio content and layout
- `static/css/style.css` — visual design and responsive breakpoints
- `static/js/script.js` — mobile menu and scroll reveal effects
- `static/images/` — place a personal profile image here
