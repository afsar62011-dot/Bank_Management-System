import json
import random
import string
from pathlib import Path
import streamlit as st


class Bank:
    database = "data.json"
    data = []

    @classmethod
    def load_database(cls):
        """Loads data from the JSON file into the class variable."""
        if Path(cls.database).exists():
            try:
                with open(cls.database, "r") as fs:
                    content = fs.read()
                    cls.data = json.loads(content) if content.strip() else []
            except Exception as err:
                st.error(f"An exception occurred while reading database: {err}")
        else:
            cls.data = []

    @classmethod
    def __update(cls):
        """Writes current data back to the JSON file."""
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data, indent=4))

    @classmethod
    def __accountgenerate(cls):
        """Generates a unique 7-character account ID."""
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        account_id = alpha + num + spchar
        random.shuffle(account_id)
        return "".join(account_id)

    def createaccount(self, name, age, email, pin):
        if age < 18:
            return False, "Sorry, you must be 18 or older to create an account."
        if len(str(pin)) != 4:
            return False, "PIN must be exactly 4 digits."

        acc_num = Bank.__accountgenerate()
        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "account": acc_num,
            "balance": 0,
        }
        Bank.data.append(info)
        Bank.__update()
        return True, info

    def _find_user(self, accnumber, pin):
        """Helper function to find a user by account number and pin."""
        userdata = [
            i
            for i in Bank.data
            if i["account"] == accnumber and i["pin"] == int(pin)
        ]
        return userdata[0] if userdata else None

    def depositmoney(self, accnumber, pin, amount):
        user = self._find_user(accnumber, pin)
        if not user:
            return False, "Invalid Account Number or PIN."

        if amount > 10000 or amount <= 0:
            return False, "Amount should be between $1 and $10,000."

        user["balance"] += amount
        Bank.__update()
        return True, f"Successfully deposited ${amount}. New Balance: ${user['balance']}"

    def withdrawmoney(self, accnumber, pin, amount):
        user = self._find_user(accnumber, pin)
        if not user:
            return False, "Invalid Account Number or PIN."

        if amount <= 0:
            return False, "Please enter a valid amount to withdraw."

        if user["balance"] < amount:
            return (
                False,
                f"Insufficient funds. Current Balance: ${user['balance']}",
            )

        user["balance"] -= amount
        Bank.__update()
        return True, f"Successfully withdrew ${amount}. New Balance: ${user['balance']}"

    def showdetails(self, accnumber, pin):
        user = self._find_user(accnumber, pin)
        return user

    def updatedetails(self, accnumber, pin, new_name, new_email, new_pin):
        user = self._find_user(accnumber, pin)
        if not user:
            return False, "Invalid Account Number or PIN."

        if new_name:
            user["name"] = new_name
        if new_email:
            user["email"] = new_email
        if new_pin:
            if len(str(new_pin)) == 4:
                user["pin"] = int(new_pin)
            else:
                return False, "New PIN must be exactly 4 digits. Update aborted."

        Bank.__update()
        return True, "Account details updated successfully!"

    def delete(self, accnumber, pin):
        user = self._find_user(accnumber, pin)
        if not user:
            return False, "Invalid Account Number or PIN."

        Bank.data.remove(user)
        Bank.__update()
        return True, "Account deleted successfully."


# ---------------- Streamlit App Configuration ----------------

st.set_page_config(page_title="Apex Digital Bank", page_icon="🏦", layout="centered")
st.title("🏦 Apex Digital Banking Portal")
st.write("---")

# Initialize Bank and load existing data
bank = Bank()
Bank.load_database()

# Sidebar Navigation Menu
menu = [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Account Details",
    "Update Profile",
    "Close Account",
]
choice = st.sidebar.selectbox("Choose an Action", menu)

# --- 1. CREATE ACCOUNT ---
if choice == "Create Account":
    st.subheader("🆕 Open a New Account")
    with st.form("create_form", clear_on_submit=True):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=0, max_value=120, value=18)
        email = st.text_input("Email Address")
        pin = st.text_input("Setup 4-Digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Submit")

        if submitted:
            if not name or not email or not pin:
                st.warning("Please fill out all fields.")
            elif not pin.isdigit() or len(pin) != 4:
                st.error("PIN must be a 4-digit number.")
            else:
                success, result = bank.createaccount(name, age, email, int(pin))
                if success:
                    st.success("🎉 Account created successfully!")
                    st.balloons()
                    st.info(f"**Please note down your Account Number:** `{result['account']}`")
                    st.json(result)
                else:
                    st.error(result)

# --- 2. DEPOSIT MONEY ---
elif choice == "Deposit Money":
    st.subheader("💵 Deposit Funds")
    acc = st.text_input("Account Number")
    pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
    amount = st.number_input("Deposit Amount ($)", min_value=0, max_value=20000, step=100)
    
    if st.button("Deposit"):
        if acc and pin:
            success, msg = bank.depositmoney(acc, pin, amount)
            st.success(msg) if success else st.error(msg)
        else:
            st.warning("Please enter your account number and PIN.")

# --- 3. WITHDRAW MONEY ---
elif choice == "Withdraw Money":
    st.subheader("🏧 Withdraw Funds")
    acc = st.text_input("Account Number")
    pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
    amount = st.number_input("Withdrawal Amount ($)", min_value=0, max_value=20000, step=100)
    
    if st.button("Withdraw"):
        if acc and pin:
            success, msg = bank.withdrawmoney(acc, pin, amount)
            st.success(msg) if success else st.error(msg)
        else:
            st.warning("Please enter your account number and PIN.")

# --- 4. ACCOUNT DETAILS ---
elif choice == "Account Details":
    st.subheader("📋 View Account Details")
    acc = st.text_input("Account Number")
    pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
    
    if st.button("Fetch Information"):
        if acc and pin:
            user = bank.showdetails(acc, pin)
            if user:
                st.success("Account verified.")
                st.write(f"**Name:** {user['name']}")
                st.write(f"**Age:** {user['age']}")
                st.write(f"**Email:** {user['email']}")
                st.write(f"**Account ID:** `{user['account']}`")
                st.metric(label="Current Balance", value=f"${user['balance']}")
            else:
                st.error("No matching account found. Check your credentials.")
        else:
            st.warning("Please fill out both fields.")

# --- 5. UPDATE PROFILE ---
elif choice == "Update Profile":
    st.subheader("🔄 Update Account Profile")
    acc = st.text_input("Account Number")
    pin = st.text_input("Current 4-Digit PIN", type="password", max_chars=4)
    
    st.write("---")
    st.caption("Leave fields blank if you do not want to change them.")
    new_name = st.text_input("New Name")
    new_email = st.text_input("New Email")
    new_pin = st.text_input("New 4-Digit PIN", type="password", max_chars=4)
    
    if st.button("Save Updates"):
        if acc and pin:
            success, msg = bank.updatedetails(acc, pin, new_name, new_email, new_pin)
            st.success(msg) if success else st.error(msg)
        else:
            st.warning("Account number and current PIN are required to authorize modifications.")

# --- 6. CLOSE ACCOUNT ---
elif choice == "Close Account":
    st.subheader("⚠️ Close Bank Account")
    st.error("Warning: This action is permanent and cannot be undone.")
    acc = st.text_input("Account Number")
    pin = st.text_input("Confirm PIN", type="password", max_chars=4)
    
    confirm = st.checkbox("I explicitly confirm that I want to delete this account.")
    
    if st.button("Permanently Delete Account"):
        if not confirm:
            st.warning("Please check the confirmation box first.")
        elif acc and pin:
            success, msg = bank.delete(acc, pin)
            st.success(msg) if success else st.error(msg)
        else:
            st.warning("Please enter your account number and PIN.")