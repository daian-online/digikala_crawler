import tkinter as tk
from tkinter import messagebox

from storage import UserStorage
from site_client import SiteClient


# ---------------- THEME ----------------
BG_COLOR = "#111827"
CARD_COLOR = "#1f2937"
BTN_COLOR = "#2563eb"
TEXT_COLOR = "white"


# ---------------- APP CORE ----------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Digikala Crawler")
        self.geometry("1000x650")
        self.configure(bg=BG_COLOR)

        self.storage = UserStorage()
        self.current_user = None

        self.container = tk.Frame(self, bg=BG_COLOR)
        self.container.pack(fill="both", expand=True)

        self.frames = {}

        for Page in (
            LoginPage,
            SignupPage,
            MainPage,
            SearchPage,
            EditAccountPage,
        ):
            frame = Page(self.container, self)
            self.frames[Page] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show(LoginPage)

    def show(self, page):
        self.frames[page].tkraise()

    def set_user(self, username):
        self.current_user = username


# ---------------- BASE UI ----------------
class BasePage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG_COLOR)

    def title(self, text):
        tk.Label(
            self,
            text=text,
            font=("Arial", 22, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=20)

    def btn(self, text, command, color=BTN_COLOR):
        return tk.Button(
            self,
            text=text,
            command=command,
            bg=color,
            fg="white",
            width=20,
            relief="flat",
            cursor="hand2"
        )


# ---------------- LOGIN ----------------
class LoginPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.title("Login")

        tk.Label(self, text="Username", bg=BG_COLOR, fg="white").pack()
        self.username = tk.Entry(self, width=35)
        self.username.pack(pady=5)

        tk.Label(self, text="Password", bg=BG_COLOR, fg="white").pack()
        self.password = tk.Entry(self, width=35, show="*")
        self.password.pack(pady=5)

        self.btn("Login", self.login).pack(pady=10)

        self.btn(
            "Go To Signup",
            lambda: app.show(SignupPage)
        ).pack()

    def login(self):
        ok, msg = self.app.storage.login(
            self.username.get().strip(),
            self.password.get().strip()
        )

        if ok:
            self.app.set_user(self.username.get().strip())
            self.app.show(MainPage)
        else:
            messagebox.showerror("Error", msg)


# ---------------- SIGNUP ----------------
class SignupPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.title("Create Account")

        tk.Label(self, text="Username", bg=BG_COLOR, fg="white").pack()
        self.username = tk.Entry(self, width=35)
        self.username.pack(pady=5)

        tk.Label(self, text="Gmail (@gmail.com)", bg=BG_COLOR, fg="white").pack()
        self.gmail = tk.Entry(self, width=35)
        self.gmail.pack(pady=5)

        tk.Label(self, text="Password", bg=BG_COLOR, fg="white").pack()
        self.password = tk.Entry(self, width=35, show="*")
        self.password.pack(pady=5)

        self.btn("Create Account", self.signup).pack(pady=10)

        self.btn(
            "Back To Login",
            lambda: app.show(LoginPage)
        ).pack()

    def signup(self):
        username = self.username.get().strip()
        gmail = self.gmail.get().strip()
        password = self.password.get().strip()

        if not gmail.lower().endswith("@gmail.com"):
            messagebox.showerror(
                "Invalid Gmail",
                "Email must end with @gmail.com"
            )
            return

        ok, msg = self.app.storage.signup(username, gmail, password)

        if ok:
            messagebox.showinfo("Success", msg)
            self.app.show(LoginPage)
        else:
            messagebox.showerror("Error", msg)


# ---------------- MAIN PAGE ----------------
class MainPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.title("Dashboard")

        self.btn(
            "Search Product",
            lambda: app.show(SearchPage)
        ).pack(pady=10)

        self.btn(
            "Edit Account",
            lambda: app.show(EditAccountPage)
        ).pack(pady=10)


# ---------------- SEARCH PAGE ----------------
class SearchPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.title("Search Products")

        top = tk.Frame(self, bg=BG_COLOR)
        top.pack(fill="x", padx=20)

        self.search_entry = tk.Entry(top, width=50)
        self.search_entry.pack(side="left", padx=10)

        tk.Button(
            top,
            text="Search",
            bg=BTN_COLOR,
            fg="white",
            command=self.search
        ).pack(side="left")

        content = tk.Frame(self, bg=BG_COLOR)
        content.pack(fill="both", expand=True)

        self.results = tk.Text(
            content,
            bg=CARD_COLOR,
            fg="white"
        )
        self.results.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Filters (placeholder for Version B)
        filter_box = tk.Frame(content, bg="#374151", width=220)
        filter_box.pack(side="right", fill="y", padx=10, pady=10)

        tk.Label(
            filter_box,
            text="Filters",
            bg="#374151",
            fg="white",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        tk.Label(filter_box, text="Brand", bg="#374151", fg="white").pack()
        tk.Entry(filter_box).pack(pady=5)

        tk.Label(filter_box, text="Category", bg="#374151", fg="white").pack()
        tk.Entry(filter_box).pack(pady=5)

        tk.Label(filter_box, text="Min Price", bg="#374151", fg="white").pack()
        tk.Entry(filter_box).pack(pady=5)

        tk.Label(filter_box, text="Max Price", bg="#374151", fg="white").pack()
        tk.Entry(filter_box).pack(pady=5)

        self.btn(
            "Back",
            lambda: app.show(MainPage)
        ).pack(pady=10)

    def search(self):
        query = self.search_entry.get().strip()

        self.results.delete("1.0", tk.END)

        client = SiteClient(query=query)
        products = client.find_products()

        for name, pid in products.items():
            self.results.insert(tk.END, f"{name}\nID: {pid}\n\n")


# ---------------- EDIT ACCOUNT ----------------
class EditAccountPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.title("Edit Account")

        user = app.current_user
        data = app.storage._read()["users"].get(user, {})

        # Username (auto-fill)
        tk.Label(self, text="Username", bg=BG_COLOR, fg="white").pack()
        self.username = tk.Entry(self, width=35)
        self.username.insert(0, user if user else "")
        self.username.pack(pady=5)

        # Gmail (auto-fill)
        tk.Label(self, text="Gmail", bg=BG_COLOR, fg="white").pack()
        self.gmail = tk.Entry(self, width=35)
        self.gmail.insert(0, data.get("gmail", ""))
        self.gmail.pack(pady=5)

        # Password (not auto-filled)
        tk.Label(self, text="New Password", bg=BG_COLOR, fg="white").pack()
        self.password = tk.Entry(self, width=35, show="*")
        self.password.pack(pady=5)

        self.btn("Update Account", self.update).pack(pady=10)

        self.btn("Back", lambda: app.show(MainPage)).pack(pady=5)

        self.btn("Logout", self.logout).pack(pady=5)

        tk.Button(
            self,
            text="Delete Account",
            command=self.delete,
            bg="#dc2626",
            fg="white",
            width=20,
            relief="flat"
        ).pack(pady=5)

    def update(self):
        username = self.username.get().strip()
        gmail = self.gmail.get().strip()
        password = self.password.get().strip()

        if not gmail.lower().endswith("@gmail.com"):
            messagebox.showerror("Error", "Invalid Gmail")
            return

        ok, msg = self.app.storage.update_account(
            self.app.current_user,
            username,
            gmail,
            password if password else self.app.storage._read()["users"][self.app.current_user]["password"]
        )

        if ok:
            self.app.current_user = username
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", msg)

    def logout(self):
        self.app.current_user = None
        self.app.show(LoginPage)

    def delete(self):
        self.app.storage.delete_account(self.app.current_user)
        self.app.current_user = None
        self.app.show(LoginPage)