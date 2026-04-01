import tkinter as tk
from tkinter import messagebox
import string
import random
import re

# --- Validation Logic ---
COMMON_PASSWORDS = {"password", "123456", "admin", "qwerty", "abc123", "test"}
KEYBOARD_PATTERNS = ["1234", "abcd", "qwerty", "asdf", "zxcv", "1q2w3e"]
DICTIONARY_WORDS = {"love", "summer", "dragon", "football", "monkey"}

def validate_password(username, password):
    issues = []

    if len(password) < 8:
        issues.append("❌ Must be at least 8 characters long")
    if not re.search(r'[A-Z]', password):
        issues.append("❌ Must include at least one uppercase letter")
    if not re.search(r'[a-z]', password):
        issues.append("❌ Must include at least one lowercase letter")
    if not re.search(r'\d', password):
        issues.append("❌ Must include at least one digit")
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        issues.append("❌ Must include at least one special character")
    if password.lower() == password or password.upper() == password:
        issues.append("❌ Should not consist only of uppercase/lowercase")
    if password.isdigit():
        issues.append("❌ Should not consist only of numbers")
    if username.lower() in password.lower():
        issues.append("❌ Should not contain the username")

    for pattern in COMMON_PASSWORDS.union(DICTIONARY_WORDS):
        if pattern in password.lower():
            issues.append(f"❌ Contains common word: '{pattern}'")

    for seq in KEYBOARD_PATTERNS:
        if seq in password.lower():
            issues.append(f"❌ Contains keyboard sequence: '{seq}'")

    if re.search(r'(.)\1\1', password):
        issues.append("❌ Contains repeating characters (e.g., aaa, 111)")

    return issues

def suggest_passwords(interest, username):
    base = interest.capitalize()
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    suggestions = []

    while len(suggestions) < 3:
        rand_suffix = ''.join(random.choices(chars, k=6))
        candidate = base + rand_suffix
        if username.lower() not in candidate.lower():
            issues = validate_password(username, candidate)
            if not issues:
                suggestions.append(candidate)

    return suggestions

# --- GUI Logic ---
def check_password():
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    interest = interest_entry.get().strip()

    issues = validate_password(username, password)
    result_text.delete("1.0", tk.END)

    if not username or not password or not interest:
        messagebox.showwarning("Input Error", "Please fill in all fields.")
        return

    if not issues:
        result_text.insert(tk.END, "✅ Password is strong!\n")
    else:
        result_text.insert(tk.END, "❌ Password is weak. Issues found:\n")
        for issue in issues:
            result_text.insert(tk.END, " - " + issue + "\n")

        result_text.insert(tk.END, "\n💡 Suggested Strong Passwords:\n")
        for pwd in suggest_passwords(interest, username):
            result_text.insert(tk.END, " 🔐 " + pwd + "\n")

# --- Build GUI ---
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("500x500")
window.resizable(False, False)

tk.Label(window, text="Username:").pack()
username_entry = tk.Entry(window, width=40)
username_entry.pack()

tk.Label(window, text="Password to Test:").pack()
password_entry = tk.Entry(window, show="*", width=40)
password_entry.pack()

tk.Label(window, text="Interest/Hobby:").pack()
interest_entry = tk.Entry(window, width=40)
interest_entry.pack()

tk.Button(window, text="Check Password", command=check_password).pack(pady=10)

result_text = tk.Text(window, height=15, width=60)
result_text.pack()

window.mainloop()
