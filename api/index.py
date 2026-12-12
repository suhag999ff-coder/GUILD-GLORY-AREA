import os
from flask import Flask, request, jsonify, send_from_directory
from core.telegram import notify_telegram
from core.accounts import load_accounts, add_account

app = Flask(__name__, static_folder="../static", static_url_path="/static")

ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "change-me")

# ---------- pages ----------
@app.route("/")
def dashboard():
    return send_from_directory(app.static_folder, "dashboard.html")

@app.route("/admin-panel")
def admin_panel():
    return send_from_directory(app.static_folder, "admin.html")

# ---------- auth ----------
@app.route("/api/admin/login", methods=["POST"])
def admin_login():
    data = request.get_json(silent=True) or {}
    if data.get("password") == ADMIN_PASSWORD:
        return jsonify(ok=True)
    return jsonify(ok=False, error="Wrong password"), 401

# ---------- accounts ----------
@app.route("/api/accounts")
def list_accounts():
    accs = load_accounts()
    safe = [{k: a[k] for k in ("uid", "name", "region", "level", "status")} for a in accs]
    return jsonify(ok=True, accounts=safe)

# ---------- telegram test ----------
@app.route("/api/notify/test", methods=["POST"])
def notify_test():
    ok = notify_telegram("✅ JXE GLORY: Telegram notification is working!")
    return jsonify(ok=ok)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
