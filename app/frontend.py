# import json
# import os
# import tkinter as tk
# from tkinter import messagebox
# from datetime import datetime
#
# from load_json import load_json
#
#
# class LoginSignupApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Login & Signup App")
#         self.root.geometry("400x500")
#         self.root.resizable(True, True)
#
#         # Data file
#         self.users_file = "../data/users.json"
#         self.load_users()
#
#         # Track current user
#         self.current_user = None
#
#         # Create main container
#         self.main_container = tk.Frame(self.root)
#         self.main_container.pack(fill="both", expand=True)
#
#         # Show login screen initially
#         self.show_login()
#
#     def load_users(self):
#         """Load users from JSON file"""
#         if os.path.exists(self.users_file):
#             self.users = load_json(self.users_file)
#         else:
#             self.users = dict()
#
#     def save_users(self):
#         """Save users to JSON file"""
#         with open(self.users_file, 'w') as f:
#             json.dump(self.users, f, indent=4)
#
#     def clear_container(self):
#         """Clear all widgets from main container"""
#         for widget in self.main_container.winfo_children():
#             widget.destroy()
#
#     def show_login(self):
#         """Display login form"""
#         self.current_user = None
#         self.clear_container()
#
#         # Title
#         title = tk.Label(self.main_container, text="Login", font=("Arial", 24, "bold"))
#         title.pack(pady=30)
#
#         # Username
#         tk.Label(self.main_container, text="Username:", font=("Arial", 12)).pack(pady=5)
#         self.login_username = tk.Entry(self.main_container, font=("Arial", 12), width=30)
#         self.login_username.pack(pady=5)
#
#         # Password
#         tk.Label(self.main_container, text="Password:", font=("Arial", 12)).pack(pady=5)
#         self.login_password = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
#         self.login_password.pack(pady=5)
#
#         # Login button
#         login_btn = tk.Button(self.main_container, text="Login", font=("Arial", 12),
#                               bg="#4CAF50", fg="white", width=20, command=self.login)
#         login_btn.pack(pady=20)
#
#         # Signup link
#         tk.Label(self.main_container, text="Don't have an account?", font=("Arial", 10)).pack()
#         signup_link = tk.Button(self.main_container, text="Create New Account",
#                                 font=("Arial", 10, "underline"), fg="blue",
#                                 bg="white", border=0, command=self.show_signup)
#         signup_link.pack()
#
#     def show_signup(self):
#         """Display signup form"""
#         self.clear_container()
#
#         # Title
#         title = tk.Label(self.main_container, text="Create Account", font=("Arial", 24, "bold"))
#         title.pack(pady=20)
#
#         # Full Name
#         tk.Label(self.main_container, text="Full Name:", font=("Arial", 12)).pack(pady=5)
#         self.signup_name = tk.Entry(self.main_container, font=("Arial", 12), width=30)
#         self.signup_name.pack(pady=5)
#
#         # Username
#         tk.Label(self.main_container, text="Username:", font=("Arial", 12)).pack(pady=5)
#         self.signup_username = tk.Entry(self.main_container, font=("Arial", 12), width=30)
#         self.signup_username.pack(pady=5)
#
#         # Email
#         tk.Label(self.main_container, text="Email:", font=("Arial", 12)).pack(pady=5)
#         self.signup_email = tk.Entry(self.main_container, font=("Arial", 12), width=30)
#         self.signup_email.pack(pady=5)
#
#         # Password
#         tk.Label(self.main_container, text="Password:", font=("Arial", 12)).pack(pady=5)
#         self.signup_password = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
#         self.signup_password.pack(pady=5)
#
#         # Confirm Password
#         tk.Label(self.main_container, text="Confirm Password:", font=("Arial", 12)).pack(pady=5)
#         self.signup_confirm = tk.Entry(self.main_container, font=("Arial", 12), width=30, show="*")
#         self.signup_confirm.pack(pady=5)
#
#         # Signup button
#         signup_btn = tk.Button(self.main_container, text="Sign Up", font=("Arial", 12),
#                                bg="#2196F3", fg="white", width=20, command=self.signup)
#         signup_btn.pack(pady=20)
#
#         # Login link
#         tk.Label(self.main_container, text="Already have an account?", font=("Arial", 10)).pack()
#         login_link = tk.Button(self.main_container, text="Back to Login",
#                                font=("Arial", 10, "underline"), fg="blue",
#                                bg="white", border=0, command=self.show_login)
#         login_link.pack()
#
#     def show_dashboard(self, username):
#         """Display user dashboard after successful login"""
#         self.current_user = username
#         self.clear_container()
#
#         user_info = self.users.get(username, {})
#
#         # Welcome message
#         welcome = tk.Label(self.main_container,
#                            text=f"Welcome, {user_info.get('name', username)}!",
#                            font=("Arial", 20, "bold"))
#         welcome.pack(pady=30)
#
#         # User info frame
#         info_frame = tk.Frame(self.main_container)
#         info_frame.pack(pady=20)
#
#         tk.Label(info_frame, text="Account Information:", font=("Arial", 14, "bold")).pack(pady=10)
#
#         details = [
#             f"Username: {username}",
#             f"Full Name: {user_info.get('name', 'N/A')}",
#             f"Email: {user_info.get('email', 'N/A')}",
#             f"Member Since: {user_info.get('joined', 'N/A')}"
#         ]
#
#         for detail in details:
#             tk.Label(info_frame, text=detail, font=("Arial", 11)).pack(pady=3)
#
#         # Continue button (new)
#         continue_btn = tk.Button(self.main_container, text="Continue", font=("Arial", 12),
#                                  bg="#FF9800", fg="white", width=20, command=self.show_next_page)
#         continue_btn.pack(pady=10)
#
#         # Logout button
#         logout_btn = tk.Button(self.main_container, text="Logout", font=("Arial", 12),
#                                bg="#f44336", fg="white", width=20, command=self.show_login)
#         logout_btn.pack(pady=10)
#
#         # Delete Account button
#         delete_btn = tk.Button(self.main_container, text="Delete Account", font=("Arial", 12),
#                                bg="#9C27B0", fg="white", width=20, command=self.delete_account)
#         delete_btn.pack(pady=10)
#
#     def show_next_page(self):
#         """Show the next page after dashboard"""
#         self.clear_container()
#
#         # Title
#         title = tk.Label(self.main_container, text="Main Menu", font=("Arial", 24, "bold"))
#         title.pack(pady=30)
#
#         # Description
#         desc = tk.Label(self.main_container,
#                         text="This is the main application page.\nChoose an option below:",
#                         font=("Arial", 12), justify="center")
#         desc.pack(pady=20)
#
#         # Button to view private information
#         private_info_btn = tk.Button(self.main_container, text="View Private Information",
#                                      font=("Arial", 12), bg="#2196F3", fg="white",
#                                      width=25, command=self.show_private_info)
#         private_info_btn.pack(pady=10)
#
#         # Back to dashboard button
#         back_btn = tk.Button(self.main_container, text="Back to Dashboard",
#                              font=("Arial", 12), bg="#607D8B", fg="white",
#                              width=25, command=lambda: self.show_dashboard(self.current_user))
#         back_btn.pack(pady=10)
#
#         # Logout button
#         logout_btn = tk.Button(self.main_container, text="Logout",
#                                font=("Arial", 12), bg="#f44336", fg="white",
#                                width=25, command=self.show_login)
#         logout_btn.pack(pady=10)
#
#     def show_private_info(self):
#         """Show private information page"""
#         self.clear_container()
#
#         user_info = self.users.get(self.current_user, {})
#
#         # Title
#         title = tk.Label(self.main_container, text="Private Information",
#                          font=("Arial", 20, "bold"))
#         title.pack(pady=20)
#
#         # Warning
#         warning = tk.Label(self.main_container, text="🔒 SENSITIVE INFORMATION 🔒",
#                            font=("Arial", 12, "bold"), fg="red")
#         warning.pack(pady=10)
#
#         # Private info frame
#         info_frame = tk.Frame(self.main_container, relief="solid", borderwidth=2)
#         info_frame.pack(pady=20, padx=20, fill="both")
#
#         tk.Label(info_frame, text="User Private Data:", font=("Arial", 14, "bold")).pack(pady=10)
#
#         private_details = [
#             f"User ID: {hash(self.current_user) % 10000}",
#             f"Account Status: Active",
#             f"Security Level: Standard",
#             f"Last Login: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
#             f"Email Verified: Yes",
#             f"2FA Enabled: No",
#             f"Account Type: Regular User"
#         ]
#
#         for detail in private_details:
#             tk.Label(info_frame, text=detail, font=("Arial", 11), fg="darkblue").pack(pady=5)
#
#         # Buttons frame
#         button_frame = tk.Frame(self.main_container)
#         button_frame.pack(pady=20)
#
#         # Continue button (goes to next page/main menu)
#         continue_btn = tk.Button(button_frame, text="Continue", font=("Arial", 12),
#                                  bg="#4CAF50", fg="white", width=15,
#                                  command=self.show_next_page)
#         continue_btn.pack(side="left", padx=10)
#
#         # Back button
#         back_btn = tk.Button(button_frame, text="Back", font=("Arial", 12),
#                              bg="#FF9800", fg="white", width=15,
#                              command=self.show_next_page)
#         back_btn.pack(side="left", padx=10)
#
#         # Logout button
#         logout_btn = tk.Button(button_frame, text="Logout", font=("Arial", 12),
#                                bg="#f44336", fg="white", width=15,
#                                command=self.show_login)
#         logout_btn.pack(side="left", padx=10)
#
#     def delete_account(self):
#         """Delete the current user's account"""
#         # Confirm deletion
#         result = messagebox.askyesno("Delete Account",
#                                      "⚠️ WARNING: This action is permanent!\n\n"
#                                      "Are you sure you want to delete your account?\n"
#                                      "All your data will be lost forever.")
#
#         if result:
#             # Double confirmation
#             confirm = messagebox.askyesno("Final Confirmation",
#                                           "Type 'YES' to confirm account deletion",
#                                           icon='warning')
#
#             if confirm:
#                 # Create a dialog for password confirmation
#                 password_dialog = tk.Toplevel(self.root)
#                 password_dialog.title("Confirm Password")
#                 password_dialog.geometry("300x150")
#                 password_dialog.transient(self.root)
#                 password_dialog.grab_set()
#
#                 tk.Label(password_dialog, text="Enter your password to confirm:",
#                          font=("Arial", 10)).pack(pady=10)
#
#                 password_entry = tk.Entry(password_dialog, show="*", width=25)
#                 password_entry.pack(pady=10)
#
#                 def verify_and_delete():
#                     entered_password = password_entry.get()
#                     if self.users[self.current_user]['password'] == entered_password:
#                         # Delete user
#                         del self.users[self.current_user]
#                         self.save_users()
#                         password_dialog.destroy()
#                         messagebox.showinfo("Account Deleted",
#                                             "Your account has been successfully deleted.")
#                         self.show_login()
#                     else:
#                         messagebox.showerror("Error", "Incorrect password. Account not deleted.")
#                         password_dialog.destroy()
#
#                 tk.Button(password_dialog, text="Confirm Delete",
#                           command=verify_and_delete, bg="#f44336", fg="white").pack(pady=10)
#
#     def login(self):
#         """Handle login logic"""
#         username = self.login_username.get().strip()
#         password = self.login_password.get()
#
#         if not username or not password:
#             messagebox.showerror("Error", "Please enter both username and password")
#             return
#
#         if username in self.users and self.users[username]['password'] == password:
#             messagebox.showinfo("Success", f"Welcome back, {username}!")
#             self.show_dashboard(username)
#         else:
#             messagebox.showerror("Error", "Invalid username or password")
#
#     def signup(self):
#         """Handle signup logic"""
#         name = self.signup_name.get().strip()
#         username = self.signup_username.get().strip()
#         email = self.signup_email.get().strip()
#         password = self.signup_password.get()
#         confirm = self.signup_confirm.get()
#
#         # Validation
#         if not all([name, username, email, password, confirm]):
#             messagebox.showerror("Error", "Please fill all fields")
#             return
#
#         if username in self.users:
#             messagebox.showerror("Error", "Username already exists")
#             return
#
#         if password != confirm:
#             messagebox.showerror("Error", "Passwords do not match")
#             return
#
#         if len(password) < 4:
#             messagebox.showerror("Error", "Password must be at least 4 characters")
#             return
#
#         if "@" not in email or "." not in email:
#             messagebox.showerror("Error", "Please enter a valid email address")
#             return
#
#         # Save user
#         self.users[username] = {
#             'name': name,
#             'email': email,
#             'password': password,
#             'joined': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         }
#         self.save_users()
#
#         messagebox.showinfo("Success", "Account created successfully! Please login.")
#         self.show_login()
import json
import os
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from tkinter import scrolledtext

from load_json import load_json
from site_client import SiteClient  # Assuming you saved your API client in site_client.py


class LoginSignupApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login & Signup App")
        self.root.geometry("500x600")
        self.root.resizable(True, True)

        # Data file
        self.users_file = "../data/users.json"
        self.load_users()

        # Track current user
        self.current_user = None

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
        self.current_user = None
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
        self.current_user = username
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

        # Continue button
        continue_btn = tk.Button(self.main_container, text="Continue", font=("Arial", 12),
                                 bg="#FF9800", fg="white", width=20, command=self.show_next_page)
        continue_btn.pack(pady=10)

        # Logout button
        logout_btn = tk.Button(self.main_container, text="Logout", font=("Arial", 12),
                               bg="#f44336", fg="white", width=20, command=self.show_login)
        logout_btn.pack(pady=10)

        # Delete Account button
        delete_btn = tk.Button(self.main_container, text="Delete Account", font=("Arial", 12),
                               bg="#9C27B0", fg="white", width=20, command=self.delete_account)
        delete_btn.pack(pady=10)

    def show_next_page(self):
        """Show the main menu page"""
        self.clear_container()

        # Title
        title = tk.Label(self.main_container, text="Main Menu", font=("Arial", 24, "bold"))
        title.pack(pady=30)

        # Description
        desc = tk.Label(self.main_container,
                        text="This is the main application page.\nChoose an option below:",
                        font=("Arial", 12), justify="center")
        desc.pack(pady=20)

        # Button to view private information
        private_info_btn = tk.Button(self.main_container, text="View Private Information",
                                     font=("Arial", 12), bg="#2196F3", fg="white",
                                     width=25, command=self.show_private_info)
        private_info_btn.pack(pady=10)

        # Button to search products
        search_btn = tk.Button(self.main_container, text="Search Products",
                               font=("Arial", 12), bg="#4CAF50", fg="white",
                               width=25, command=self.show_search_page)
        search_btn.pack(pady=10)

        # Back to dashboard button
        back_btn = tk.Button(self.main_container, text="Back to Dashboard",
                             font=("Arial", 12), bg="#607D8B", fg="white",
                             width=25, command=lambda: self.show_dashboard(self.current_user))
        back_btn.pack(pady=10)

    def show_search_page(self):
        """Show search page for products"""
        self.clear_container()

        # Title
        title = tk.Label(self.main_container, text="Search Products", font=("Arial", 20, "bold"))
        title.pack(pady=20)

        # Search frame
        search_frame = tk.Frame(self.main_container)
        search_frame.pack(pady=20)

        tk.Label(search_frame, text="Enter product name:", font=("Arial", 12)).pack(side="left", padx=5)

        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=25)
        self.search_entry.pack(side="left", padx=5)

        search_button = tk.Button(search_frame, text="Search", font=("Arial", 10),
                                  bg="#2196F3", fg="white", command=self.search_products)
        search_button.pack(side="left", padx=5)

        # Results frame with scrollbar
        results_frame = tk.Frame(self.main_container)
        results_frame.pack(pady=20, fill="both", expand=True, padx=20)

        tk.Label(results_frame, text="Search Results:", font=("Arial", 12, "bold")).pack(anchor="w")

        # Create a canvas with scrollbar for results
        self.results_canvas = tk.Canvas(results_frame, height=300)
        scrollbar = tk.Scrollbar(results_frame, orient="vertical", command=self.results_canvas.yview)
        self.scrollable_frame = tk.Frame(self.results_canvas)

        self.scrollable_frame.bind("<Configure>", lambda e: self.results_canvas.configure(
            scrollregion=self.results_canvas.bbox("all")))

        self.results_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.results_canvas.configure(yscrollcommand=scrollbar.set)

        self.results_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Store results label references
        self.result_labels = []

        # Back button
        back_btn = tk.Button(self.main_container, text="Back to Main Menu",
                             font=("Arial", 12), bg="#607D8B", fg="white",
                             width=20, command=self.show_next_page)
        back_btn.pack(pady=10)

    def search_products(self):
        """Search for products using the API"""
        query = self.search_entry.get().strip()

        if not query:
            messagebox.showwarning("Warning", "Please enter a product name to search")
            return

        # Clear previous results
        for label in self.result_labels:
            label.destroy()
        self.result_labels.clear()

        # Show loading message
        loading_label = tk.Label(self.scrollable_frame, text="Searching... Please wait",
                                 font=("Arial", 10), fg="blue")
        loading_label.pack(pady=10)
        self.result_labels.append(loading_label)
        self.root.update()

        try:
            # Call the API
            site_client = SiteClient(query=query, page=1)
            products = site_client.find_products()

            # Remove loading message
            loading_label.destroy()
            self.result_labels.remove(loading_label)

            if not products:
                no_results = tk.Label(self.scrollable_frame, text="No products found. Try a different search term.",
                                      font=("Arial", 11), fg="red")
                no_results.pack(pady=10)
                self.result_labels.append(no_results)
            else:
                # Display products (only names)
                result_count = tk.Label(self.scrollable_frame,
                                        text=f"Found {len(products)} product(s):",
                                        font=("Arial", 11, "bold"), fg="green")
                result_count.pack(pady=5)
                self.result_labels.append(result_count)

                for idx, (product_name, product_id) in enumerate(products.items(), 1):
                    # Truncate long product names
                    display_name = product_name if len(product_name) <= 60 else product_name[:57] + "..."
                    product_label = tk.Label(self.scrollable_frame,
                                             text=f"{idx}. {display_name}",
                                             font=("Arial", 10),
                                             wraplength=400,
                                             justify="left",
                                             anchor="w")
                    product_label.pack(fill="x", pady=2, padx=10)
                    self.result_labels.append(product_label)

        except Exception as e:
            loading_label.destroy()
            error_label = tk.Label(self.scrollable_frame,
                                   text=f"Error searching products: {str(e)}",
                                   font=("Arial", 10), fg="red")
            error_label.pack(pady=10)
            self.result_labels.append(error_label)

    def show_private_info(self):
        """Show private information page"""
        self.clear_container()

        user_info = self.users.get(self.current_user, {})

        # Title
        title = tk.Label(self.main_container, text="Private Information",
                         font=("Arial", 20, "bold"))
        title.pack(pady=20)

        # Warning
        warning = tk.Label(self.main_container, text="🔒 SENSITIVE INFORMATION 🔒",
                           font=("Arial", 12, "bold"), fg="red")
        warning.pack(pady=10)

        # Private info frame
        info_frame = tk.Frame(self.main_container, relief="solid", borderwidth=2)
        info_frame.pack(pady=20, padx=20, fill="both")

        tk.Label(info_frame, text="User Private Data:", font=("Arial", 14, "bold")).pack(pady=10)

        private_details = [
            f"User ID: {hash(self.current_user) % 10000}",
            f"Account Status: Active",
            f"Security Level: Standard",
            f"Last Login: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Email Verified: Yes",
            f"2FA Enabled: No",
            f"Account Type: Regular User"
        ]

        for detail in private_details:
            tk.Label(info_frame, text=detail, font=("Arial", 11), fg="darkblue").pack(pady=5)

        # Buttons frame
        button_frame = tk.Frame(self.main_container)
        button_frame.pack(pady=20)

        # Continue button (goes to main menu)
        continue_btn = tk.Button(button_frame, text="Continue", font=("Arial", 12),
                                 bg="#4CAF50", fg="white", width=15,
                                 command=self.show_next_page)
        continue_btn.pack(side="left", padx=10)

        # Back button
        back_btn = tk.Button(button_frame, text="Back", font=("Arial", 12),
                             bg="#FF9800", fg="white", width=15,
                             command=self.show_next_page)
        back_btn.pack(side="left", padx=10)

        # Logout button
        logout_btn = tk.Button(button_frame, text="Logout", font=("Arial", 12),
                               bg="#f44336", fg="white", width=15,
                               command=self.show_login)
        logout_btn.pack(side="left", padx=10)

    def delete_account(self):
        """Delete the current user's account"""
        # Confirm deletion
        result = messagebox.askyesno("Delete Account",
                                     "⚠️ WARNING: This action is permanent!\n\n"
                                     "Are you sure you want to delete your account?\n"
                                     "All your data will be lost forever.")

        if result:
            # Double confirmation
            confirm = messagebox.askyesno("Final Confirmation",
                                          "Type 'YES' to confirm account deletion",
                                          icon='warning')

            if confirm:
                # Create a dialog for password confirmation
                password_dialog = tk.Toplevel(self.root)
                password_dialog.title("Confirm Password")
                password_dialog.geometry("300x150")
                password_dialog.transient(self.root)
                password_dialog.grab_set()

                tk.Label(password_dialog, text="Enter your password to confirm:",
                         font=("Arial", 10)).pack(pady=10)

                password_entry = tk.Entry(password_dialog, show="*", width=25)
                password_entry.pack(pady=10)

                def verify_and_delete():
                    entered_password = password_entry.get()
                    if self.users[self.current_user]['password'] == entered_password:
                        # Delete user
                        del self.users[self.current_user]
                        self.save_users()
                        password_dialog.destroy()
                        messagebox.showinfo("Account Deleted",
                                            "Your account has been successfully deleted.")
                        self.show_login()
                    else:
                        messagebox.showerror("Error", "Incorrect password. Account not deleted.")
                        password_dialog.destroy()

                tk.Button(password_dialog, text="Confirm Delete",
                          command=verify_and_delete, bg="#f44336", fg="white").pack(pady=10)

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

