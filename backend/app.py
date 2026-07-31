from flask import Flask, render_template, request, redirect, url_for
from firebase_admin import auth
from firebase_config import db

app = Flask(__name__)


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # (Temporary login)
        return f"Login Successful!<br>Email: {email}"

    return render_template("login.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]
        role = request.form["role"]

        try:

            user = auth.create_user(
                email=email,
                password=password
            )

            db.collection("users").document(user.uid).set({
                "name": name,
                "email": email,
                "phone": phone,
                "role": role
            })

            return "Registration Successful!"

        except Exception as e:
            return str(e)

    return render_template("register.html")


# ---------------- REQUEST HELP ----------------
@app.route("/request-help", methods=["GET", "POST"])
def request_help():

    if request.method == "POST":

        name = request.form["name"]
        phone = request.form["phone"]
        location = request.form["location"]
        disaster = request.form["disaster"]
        description = request.form["description"]

        db.collection("help_requests").add({
            "name": name,
            "phone": phone,
            "location": location,
            "disaster": disaster,
            "description": description,
            "status": "Pending"
        })

        return "Help Request Submitted Successfully!"

    return render_template("request_help.html")


# ---------------- VOLUNTEER DASHBOARD ----------------
@app.route("/volunteer")
def volunteer():

    requests = []

    docs = db.collection("help_requests").stream()

    for doc in docs:

        data = doc.to_dict()
        data["id"] = doc.id

        requests.append(data)

    return render_template(
        "volunteer_dashboard.html",
        requests=requests
    )


# ---------------- ACCEPT REQUEST ----------------
@app.route("/accept/<request_id>")
def accept_request(request_id):

    db.collection("help_requests").document(request_id).update({
        "status": "Accepted"
    })

    return redirect(url_for("volunteer"))


# ---------------- VICTIM DASHBOARD ----------------
@app.route("/victim")
def victim():

    requests = []

    docs = db.collection("help_requests").stream()

    for doc in docs:
        data = doc.to_dict()
        requests.append(data)

    return render_template(
        "victim_dashboard.html",
        requests=requests
    )

# ---------------- NGO DASHBOARD ----------------
@app.route("/ngo")
def ngo():

    requests = []

    docs = db.collection("help_requests").stream()

    for doc in docs:
        data = doc.to_dict()
        requests.append(data)

    return render_template(
        "ngo_dashboard.html",
        requests=requests
    )

# ---------------- ADMIN DASHBOARD ----------------
@app.route("/admin")
def admin():

    requests = []

    docs = db.collection("help_requests").stream()

    for doc in docs:
        data = doc.to_dict()
        requests.append(data)

    return render_template(
        "admin_dashboard.html",
        requests=requests,
        total_requests=len(requests)
    )


# ---------------- ABOUT ----------------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- CONTACT ----------------
@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/logout")
def logout():
    return redirect(url_for("home"))
# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
