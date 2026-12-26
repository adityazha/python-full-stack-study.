import json
from pathlib import Path


# ---------------- USER DATABASE ----------------

DEFAULT_USERS = {
    "user001": {
        "name": "aditya kumar zha",
        "email": "aditya@gmail.com",
        "mobile": "9876543210",
        "password": "aditya123"
    },

    "user002": {
        "name": "rajat jha",
        "email": "rajat@gmail.com",
        "mobile": "9096069720",
        "password": "rajat123"
    },

    "user003": {
        "name": "satyam chaudhary",
        "email": "satamch23@gmail.com",
        "mobile": "8624981784",
        "password": "satyam123"
    }
}


DATA_FILE = Path(__file__).with_name("users.json")


def load_users():
    """Load saved users, or use the starter users on the first run."""
    if not DATA_FILE.exists():
        return DEFAULT_USERS

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read users.json. Starting with the starter users.")
        return DEFAULT_USERS


def save_users():
    """Write the current users dictionary to users.json."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


users = load_users()

# Create users.json with the starter users the first time the program runs.
if not DATA_FILE.exists():
    save_users()


# ---------------- FIND USER ----------------
def find_user(login_input):
    """Return a user ID when the input matches an existing user."""
    login_input = login_input.strip().lower()

    for userid, data in users.items():
        if login_input == userid.lower():
            return userid
        if login_input == data["email"].lower():
            return userid
        if login_input == data["mobile"]:
            return userid

    return None


def get_next_userid():
    """Create the next ID: user004, user005, and so on."""
    user_numbers = [
        int(userid[4:])
        for userid in users
        if userid.startswith("user") and userid[4:].isdigit()
    ]
    return f"user{max(user_numbers, default=0) + 1:03d}"


def register_user():
    """Collect and add a new user. Returns the new ID, or None on failure."""
    print("\n===== CREATE NEW USER =====")

    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip().lower()
    mobile = input("Enter mobile number: ").strip()
    password = input("Create password (at least 8 characters): ")

    if not name or not email or not mobile or not password:
        print("All fields are required. Registration cancelled. ❌")
        return None

    if len(password) < 8:
        print("Password must be at least 8 characters. Registration cancelled. ❌")
        return None

    if find_user(email) is not None:
        print("That email is already registered. ❌")
        return None

    if find_user(mobile) is not None:
        print("That mobile number is already registered. ❌")
        return None

    new_userid = get_next_userid()
    users[new_userid] = {
        "name": name,
        "email": email,
        "mobile": mobile,
        "password": password
    }
    save_users()

    print(f"\nUser created successfully! Your user ID is: {new_userid} 🎉")
    return new_userid


def show_user_details(userid):
    user = users[userid]
    print("===== USER DETAILS =====")
    print("User ID:", userid)
    print("Name:", user["name"])
    print("Mobile:", user["mobile"])
    print("Email:", user["email"])


# ---------------- LOGIN ----------------
def login():
    print("======== TERMINAL LOGIN SYSTEM ========")

    login_input = input("Enter user ID, mobile, or email: ")
    userid = find_user(login_input)

    if userid is None:
        print("User not available.")
        create_user = input("Create a new user? (y/n): ").strip().lower()

        if create_user in ("y", "yes"):
            new_userid = register_user()
            if new_userid is not None:
                print("\nRegistration complete. You are now logged in. 🎉")
                show_user_details(new_userid)
        return

    password = input("Your password: ")

    if len(password) < 8:
        print("Password must be at least 8 characters. ❌")
        return

    if password != users[userid]["password"]:
        print("Wrong password. Try again. ❌")
        return

    print(f"\nLogin successful! Welcome, {userid} 🎉")
    show_user_details(userid)


login()

