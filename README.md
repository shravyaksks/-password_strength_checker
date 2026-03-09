```markdown
# 🔐 Password Strength Checker (Flask)

A simple web-based **Password Strength Checker** built with Flask. This app evaluates password strength based on length, uppercase letters, numbers, and special characters. It also stores checked passwords with their strength in a JSON file.

---

## 📂 Project Structure
```
password_strength_checker/
│
├── password_app.py              # Main Flask application
├── data/
│   └── passwords.json           # Stores checked passwords
├── static/
│   └── style.css                # Styling for the app
├── templates/
│   ├── password_index.html      # Password input & result page
│   └── password_history.html    # History page
```

---

## 🚀 Features
- Check password strength: **Strong** or **Weak**
- Criteria: minimum 8 characters, uppercase, number, special character
- Stores password history in JSON file
- View all previously checked passwords with strength
- Clean UI with styled forms and tables

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/shravyaksks/password_strength_checker.git
   cd password_strength_checker
   ```

2. **Create a virtual environment (optional)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install flask
   ```

4. **Run the application**
   ```bash
   python password_app.py
   ```

5. Open your browser at:
   ```
   http://127.0.0.1:5000
   ```

---

## 📸 Screenshots
- **Checker Page**: Enter a password and see its strength.
- **History Page**: View all previously checked passwords.

---

## 🛠️ Tech Stack
- **Backend**: Python (Flask)
- **Frontend**: HTML, CSS (Jinja2 templates)
- **Data Storage**: JSON file

---

## 🤝 Contributing
Pull requests are welcome! For major changes, open an issue first to discuss.

---

## 📜 License
This project is licensed under the MIT License.
```

---

👉 Save this as `README.md`, then commit and push:

```bash
git add README.md
git commit -m "Add README.md with project details"
git push
```
