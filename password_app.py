from flask import Flask, render_template, request
import re, os, json

app = Flask(__name__)

DATA_FILE = "data/passwords.json"
os.makedirs("data", exist_ok=True)

def load_passwords():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_passwords(passwords):
    with open(DATA_FILE, "w") as f:
        json.dump(passwords, f, indent=4)

def check_strength(password):
    if (len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[!@#$%^&*]", password)):
        return "Strong"
    else:
        return "Weak"

@app.route("/", methods=["GET", "POST"])
def check_password():
    result = None
    if request.method == "POST":
        password = request.form["password"]
        strength = check_strength(password)

        # Save to DB (JSON file)
        passwords = load_passwords()
        passwords.append({"password": password, "strength": strength})
        save_passwords(passwords)

        result = strength
    return render_template("password_index.html", result=result)

@app.route("/history")
def history():
    passwords = load_passwords()
    return render_template("password_history.html", passwords=passwords)

if __name__ == "__main__":
    app.run(debug=True)
