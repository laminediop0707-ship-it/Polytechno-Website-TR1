from flask import Flask, request, render_template, redirect, session
from config import SECRET_KEY
from db import init_db, get_user, add_user
from email_service import send_email

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Initialiser la base de données
init_db()

# ---------- ROUTES ----------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/inscription", methods=["GET", "POST"])
def inscription():
    if request.method == "POST":
        nom = request.form["nom"]
        email = request.form["email"]
        password = request.form["password"]

        try:
            add_user(nom, email, password)
            send_email(email)
            return redirect("/login")
        except:
            return render_template("inscription.html", error="Email déjà utilisé")

    return render_template("inscription.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = get_user(email, password)

        if user:
            session["user"] = user[1]  # user[1] = nom
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Email ou mot de passe incorrect")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html", user=session["user"])

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
