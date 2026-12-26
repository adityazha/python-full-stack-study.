import json
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__, template_folder="template")

#-----------------------------USER DATABASE-----------------------
DEFAULT_USERS = {
    "user001": {
        "name": "Aditya kumar jha",
        "mobile": "9266810613",
        "email": "adityajhaji279@gmail.com",
        "password": "Aaditya123",
    },
    "user002": {
        "name": "rajat",
        "mobile": "9096069720",
        "email": "rajatjha279@gmail.com",
        "password": "rajat123",
    },
    "user003": {
        "name": "satyam kumar chaudhary",
        "mobile": "8624981784",
        "email": "satyamchaudhary23@gmail.com",
        "password": "satyamch123",
    },
}

DATA_FILE = Path(__file__).with_name("users.json")


def load_users():
    """Load saved users, use starter users on the first run."""
    if not DATA_FILE.exists():
        return DEFAULT_USERS.copy()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            saved_users = json.load(file)
    except (json.JSONDecodeError, OSError):
        return DEFAULT_USERS.copy()

    return saved_users if isinstance(saved_users, dict) else DEFAULT_USERS.copy()


def save_users():
    """Save all registered users to the local JSON data file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


#--------------------------------------USER INPUT----------------------------
users = load_users()


def find_user(login_input):
    login_input = login_input.strip().lower()

    for userid, data in users.items():
        if login_input == userid.lower():
            return userid
        if login_input == data.get("mobile"):
            return userid
        if login_input == data.get("email", "").lower():
            return userid

    return None


def get_next_userid():
    """Create the next ID in the sequence: user005, user006, etc."""
    user_numbers = [
        int(userid[4:])
        for userid in users
        if userid.startswith("user") and userid[4:].isdigit()
    ]
    return f"user{max(user_numbers, default=0) + 1:03d}"


def valid_email(email):
    """Perform a small server-side email format check."""
    local_part, separator, domain = email.partition("@")
    return bool(local_part and separator and "." in domain)


def valid_mobile(mobile):
    """Accept a 10-digit mobile number."""
    return mobile.isdigit() and len(mobile) == 10

#---------------------------------LOGIN-----------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    success = False
    user = None

    if request.method == "POST":
        login_input = request.form.get("login_input", "")
        password = request.form.get("password", "")
        userid = find_user(login_input)

        if userid is None:
            message = "User not available!"
        elif len(password) < 8:
            message = "Password must be at least 8 characters!"
        elif password != users[userid]["password"]:
            message = "Wrong password. Try again!"
        else:
            message = f"Login successful, WELCOME, @{userid}"
            success = True
            user = {
                "userid": userid,
                "name": users[userid]["name"],
                "mobile": users[userid]["mobile"],
                "email": users[userid]["email"]
            }

    return render_template(
        "login.html",
        message=message,
        success=success,
        user=user,
    )


#-------------------------------REGISTRATION--------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    success = False
    new_userid = None

    if request.method == "POST":
        name = request.form.get("name", "").strip().upper()
        email = request.form.get("email", "").strip().lower()
        mobile = request.form.get("mobile", "").strip()
        password = request.form.get("password", "")

        if not all((name, email, mobile, password)):
            message = "All fields are required."
        elif not valid_email(email):
            message = "Enter a valid email address."
        elif not valid_mobile(mobile):
            message = "Mobile number must contain exactly 10 digits."
        elif len(password) < 8:
            message = "Password must be at least 8 characters."
        elif find_user(email) is not None:
            message = "That email is already registered."
        elif find_user(mobile) is not None:
            message = "That mobile number is already registered."
        else:
            new_userid = get_next_userid()
            users[new_userid] = {
                "name": name,
                "email": email,
                "mobile": mobile,
                "password": password,
            }
            save_users()
            message = "Brothee Acc khula abb jao login pe!😊."
            success = True

    return render_template(
        "login.html",
        page="register",
        message=message,
        success=success,
        new_userid=new_userid,
    )


if __name__ == "__main__":
    app.run(debug=True)
