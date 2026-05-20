import json
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from load_json import load_json
class LoginSignupApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login & Signup App")
        self.root.geometry("400x500")
        self.root.resizable(True, True)

        # Data file
        self.users_file = "../data/users.json"
        self.load_users()

        # Create main container
        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill="both", expand=True)

        # Show login screen initially
        self.show_login()

    def load_users(self):
        """Load users from JSON file"""
        if os.path.exists(self.users_file):
            self.users = load_json(self.users_file)
        else:
            self.users = dict()

    def save_users(self):
        """Save users to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=4)

    def clear_container(self):
        """Clear all widgets from main container"""
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def show_login(self):
        """Display login form"""
        self.clear_container()

        # Title
        title = tk.Label(self.main_container, text="Login", font=("Arial", 24, "bold"))
        title.pack(pady=30)

        # Username
        tk.Label(self.main_container, text="Username:", font=("Arial", 12)).pack(pady=5)
        self.login_username = tk.Entry(self.main_container, font=("Arial", 12), width=30)
        self.login_username.pack(pady=5)

        # Password
        tk.Label(self.main_container, text="Password:", font=("Arial", 12)).pack(pady=5)
        self.login_password = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
        self.login_password.pack(pady=5)

        # Login button
        login_btn = tk.Button(self.main_container, text="Login", font=("Arial", 12),
                              bg="#4CAF50", fg="white", width=20, command=self.login)
        login_btn.pack(pady=20)

        # Signup link
        tk.Label(self.main_container, text="Don't have an account?", font=("Arial", 10)).pack()
        signup_link = tk.Button(self.main_container, text="Create New Account",
                                font=("Arial", 10, "underline"), fg="blue",
                                bg="white", border=0, command=self.show_signup)
        signup_link.pack()

    def show_signup(self):
        """Display signup form"""
        self.clear_container()

        # Title
        title = tk.Label(self.main_container, text="Create Account", font=("Arial", 24, "bold"))
        title.pack(pady=20)

        # Full Name
        tk.Label(self.main_container, text="Full Name:", font=("Arial", 12)).pack(pady=5)
        self.signup_name = tk.Entry(self.main_container, font=("Arial", 12), width=30)
        self.signup_name.pack(pady=5)

        # Username
        tk.Label(self.main_container, text="Username:", font=("Arial", 12)).pack(pady=5)
        self.signup_username = tk.Entry(self.main_container, font=("Arial", 12), width=30)
        self.signup_username.pack(pady=5)

        # Email
        tk.Label(self.main_container, text="Email:", font=("Arial", 12)).pack(pady=5)
        self.signup_email = tk.Entry(self.main_container, font=("Arial", 12), width=30)
        self.signup_email.pack(pady=5)

        # Password
        tk.Label(self.main_container, text="Password:", font=("Arial", 12)).pack(pady=5)
        self.signup_password = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
        self.signup_password.pack(pady=5)

        # Confirm Password
        tk.Label(self.main_container, text="Confirm Password:", font=("Arial", 12)).pack(pady=5)
        self.signup_confirm = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
        self.signup_confirm.pack(pady=5)

        # Signup button
        signup_btn = tk.Button(self.main_container, text="Sign Up", font=("Arial", 12),
                               bg="#2196F3", fg="white", width=20, command=self.signup)
        signup_btn.pack(pady=20)

        # Login link
        tk.Label(self.main_container, text="Already have an account?", font=("Arial", 10)).pack()
        login_link = tk.Button(self.main_container, text="Back to Login",
                               font=("Arial", 10, "underline"), fg="blue",
                               bg="white", border=0, command=self.show_login)
        login_link.pack()

    def show_dashboard(self, username):
        """Display user dashboard after successful login"""
        self.clear_container()

        user_info = self.users.get(username, {})

        # Welcome message
        welcome = tk.Label(self.main_container,
                           text=f"Welcome, {user_info.get('name', username)}!",
                           font=("Arial", 20, "bold"))
        welcome.pack(pady=30)

        # User info frame
        info_frame = tk.Frame(self.main_container)
        info_frame.pack(pady=20)

        tk.Label(info_frame, text="Account Information:", font=("Arial", 14, "bold")).pack(pady=10)

        details = [
            f"Username: {username}",
            f"Full Name: {user_info.get('name', 'N/A')}",
            f"Email: {user_info.get('email', 'N/A')}",
            f"Member Since: {user_info.get('joined', 'N/A')}"
        ]

        for detail in details:
            tk.Label(info_frame, text=detail, font=("Arial", 11)).pack(pady=3)

        # Logout button
        logout_btn = tk.Button(self.main_container, text="Logout", font=("Arial", 12),
                               bg="#f44336", fg="white", width=20, command=self.show_login)
        logout_btn.pack(pady=30)

    def login(self):
        """Handle login logic"""
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        if username in self.users and self.users[username]['password'] == password:
            messagebox.showinfo("Success", f"Welcome back, {username}!")
            self.show_dashboard(username)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def signup(self):
        """Handle signup logic"""
        name = self.signup_name.get().strip()
        username = self.signup_username.get().strip()
        email = self.signup_email.get().strip()
        password = self.signup_password.get()
        confirm = self.signup_confirm.get()

        # Validation
        if not all([name, username, email, password, confirm]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        if username in self.users:
            messagebox.showerror("Error", "Username already exists")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match")
            return

        if len(password) < 4:
            messagebox.showerror("Error", "Password must be at least 4 characters")
            return

        if "@" not in email or "." not in email:
            messagebox.showerror("Error", "Please enter a valid email address")
            return

        # Save user
        self.users[username] = {
            'name': name,
            'email': email,
            'password': password,
            'joined': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.save_users()

        messagebox.showinfo("Success", "Account created successfully! Please login.")
        self.show_login()


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSignupApp(root)
    root.mainloop()

    ave_users