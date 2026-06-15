import tkinter as tk
from tkinter import messagebox

from storage import UserStorage
from site_client import SiteClient


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Digikala Crawler App")
        self.geometry("500x400")

        self.storage = UserStorage()
        self.current_user = None

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.frames = {}

        for F in (LoginPage, SignupPage, MainPage, EditAccountPage, SearchPage):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show(LoginPage)

    def show(self, page):
        frame = self.frames[page]
        frame.tkraise()

    def set_user(self, username):
        self.current_user = username


# ---------------- LOGIN ----------------
class LoginPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Login", font=("Arial", 18)).pack(pady=10)

        self.user = tk.Entry(self)
        self.user.pack()

        self.pw = tk.Entry(self, show="*")
        self.pw.pack()

        tk.Button(self, text="Login", command=self.login).pack(pady=5)
        tk.Button(self, text="Signup", command=lambda: app.show(SignupPage)).pack()

    def login(self):
        ok, msg = self.app.storage.login(self.user.get(), self.pw.get())

        if ok:
            self.app.set_user(self.user.get())
            self.app.show(MainPage)
        else:
            messagebox.showerror("Error", msg)


# ---------------- SIGNUP ----------------
class SignupPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Signup", font=("Arial", 18)).pack(pady=10)

        self.user = tk.Entry(self)
        self.user.pack()

        self.pw = tk.Entry(self, show="*")
        self.pw.pack()

        tk.Button(self, text="Create", command=self.signup).pack(pady=5)
        tk.Button(self, text="Back", command=lambda: app.show(LoginPage)).pack()

    def signup(self):
        ok, msg = self.app.storage.signup(self.user.get(), self.pw.get())

        if ok:
            messagebox.showinfo("Success", msg)
            self.app.show(LoginPage)
        else:
            messagebox.showerror("Error", msg)


# ---------------- MAIN PAGE ----------------
class MainPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Main Page", font=("Arial", 18)).pack(pady=10)

        tk.Button(self, text="Search Product", command=lambda: app.show(SearchPage)).pack(pady=5)
        tk.Button(self, text="Edit Account", command=lambda: app.show(EditAccountPage)).pack(pady=5)
        tk.Button(self, text="Logout", command=self.logout).pack(pady=5)

    def logout(self):
        self.app.current_user = None
        self.app.show(LoginPage)


# ---------------- EDIT ACCOUNT ----------------
class EditAccountPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Edit Account", font=("Arial", 18)).pack(pady=10)

        tk.Button(self, text="Delete Account", command=self.delete).pack(pady=5)
        tk.Button(self, text="Back", command=lambda: app.show(MainPage)).pack()

    def delete(self):
        user = self.app.current_user

        if self.app.storage.delete_account(user):
            messagebox.showinfo("Deleted", "Account removed")
            self.app.current_user = None
            self.app.show(LoginPage)


# ---------------- SEARCH PAGE ----------------
class SearchPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tk.Label(self, text="Search Product", font=("Arial", 18)).pack(pady=10)

        self.query = tk.Entry(self)
        self.query.pack()

        tk.Button(self, text="Search", command=self.search).pack(pady=5)
        tk.Button(self, text="Back", command=lambda: app.show(MainPage)).pack()

        self.result_box = tk.Text(self, height=12)
        self.result_box.pack()

    def search(self):
        q = self.query.get()

        client = SiteClient(query=q)
        products = client.find_products()

        self.result_box.delete("1.0", tk.END)

        for name, pid in products.items():
            self.result_box.insert(tk.END, f"{name} -> {pid}\n")