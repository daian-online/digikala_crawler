import tkinter as tk
from tkinter import messagebox

from storage import UserStorage
from site_client import SiteClient

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    PERSIAN_SUPPORT = True
except ImportError:
    PERSIAN_SUPPORT = False

def fix_persian(text: str) -> str:
    """Reshape and reorder Persian/Arabic text for correct Tkinter rendering."""
    if not PERSIAN_SUPPORT:
        return text
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)


BG_COLOR = "#111827"
CARD_COLOR = "#1f2937"
BTN_COLOR = "#2563eb"
TEXT_COLOR = "white"


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Digikala Crawler")
        self.geometry("1200x700")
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
        if page == EditAccountPage:
            self.frames[EditAccountPage].refresh_user_data()

        self.frames[page].tkraise()

    def set_user(self, username):
        self.current_user = username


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


class LoginPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        self.title("Login")

        tk.Label(self, text="Username", bg=BG_COLOR, fg="white").pack()

        self.username = tk.Entry(self, width=35)
        self.username.pack(pady=5)

        tk.Label(self, text="Password", bg=BG_COLOR, fg="white").pack()

        self.password = tk.Entry(
            self,
            width=35,
            show="*"
        )
        self.password.pack(pady=5)

        self.btn(
            "Login",
            self.login
        ).pack(pady=10)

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
            self.app.set_user(
                self.username.get().strip()
            )

            self.app.show(MainPage)

        else:
            messagebox.showerror(
                "Error",
                msg
            )

class SignupPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        self.title("Create Account")

        tk.Label(
            self,
            text="Username",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.username = tk.Entry(
            self,
            width=35
        )
        self.username.pack(pady=5)

        tk.Label(
            self,
            text="Gmail (@gmail.com)",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.gmail = tk.Entry(
            self,
            width=35
        )
        self.gmail.pack(pady=5)

        tk.Label(
            self,
            text="Password",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.password = tk.Entry(
            self,
            width=35,
            show="*"
        )
        self.password.pack(pady=5)

        self.btn(
            "Create Account",
            self.signup
        ).pack(pady=10)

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

        ok, msg = self.app.storage.signup(
            username,
            gmail,
            password
        )

        if ok:
            messagebox.showinfo(
                "Success",
                msg
            )

            self.app.show(LoginPage)

        else:
            messagebox.showerror(
                "Error",
                msg
            )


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


class SearchPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        self.current_query = ""
        self.selected_filters = {}

        self.title("Search Products")

        top = tk.Frame(
            self,
            bg=BG_COLOR
        )
        top.pack(
            fill="x",
            padx=20
        )

        self.search_entry = tk.Entry(
            top,
            width=50
        )

        self.search_entry.pack(
            side="left",
            padx=10
        )

        tk.Button(
            top,
            text="Search",
            bg=BTN_COLOR,
            fg="white",
            command=self.search
        ).pack(side="left")

        tk.Button(
            top,
            text="✕ Remove Filters",
            bg="#6b7280",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.remove_filters
        ).pack(side="left", padx=(8, 0))

        content = tk.Frame(
            self,
            bg=BG_COLOR
        )

        content.pack(
            fill="both",
            expand=True
        )

        self.products_list = tk.Listbox(
            content,
            bg=CARD_COLOR,
            fg="white",
            font=("Arial", 10),
            width=100
        )

        self.products_list.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        filter_container = tk.Frame(
            content,
            bg="#374151",
            width=320
        )
        filter_container.pack(side="right", fill="y")
        filter_container.pack_propagate(False)

        tk.Label(
            filter_container,
            text="Filters",
            bg="#374151",
            fg="white",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        self.canvas = tk.Canvas(
            filter_container,
            bg="#374151",
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            filter_container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.filter_frame = tk.Frame(
            self.canvas,
            bg="#374151"
        )

        self.filter_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window(
            (0, 0),
            window=self.filter_frame,
            anchor="nw"
        )

        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind("<Enter>", lambda e: (
            self.canvas.bind_all("<Button-4>", self._on_mousewheel),
            self.canvas.bind_all("<Button-5>", self._on_mousewheel),
            self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        ))
        self.canvas.bind("<Leave>", lambda e: (
            self.canvas.unbind_all("<Button-4>"),
            self.canvas.unbind_all("<Button-5>"),
            self.canvas.unbind_all("<MouseWheel>")
        ))

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.btn(
            "Back",
            lambda: app.show(MainPage)
        ).pack(pady=10)

    def _on_mousewheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")
        else:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def search(self):
        query = self.search_entry.get().strip()

        if not query:
            return

        self.current_query = query
        self.selected_filters.clear()

        self.refresh_results()

    def refresh_results(self):
        try:
            print("Current filters:")
            print(self.selected_filters)

            client = SiteClient(
                query=self.current_query,
                additional_params=self.selected_filters
            )

            data = client.get_data()

            print("Products found:")
            print(len(data.get("products", {})))

            self.render_products(
                data.get("products", {})
            )

            self.render_filters(data)

        except Exception as e:
            print(e)

            messagebox.showerror(
                "Error",
                str(e)
            )

    def render_products(self, products):
        self.products_list.delete(
            0,
            tk.END
        )

        for i, title in enumerate(products.keys(), start=1):
            self.products_list.insert(tk.END, f"{i} - {fix_persian(title)}")

    def clear_filters(self):
        for widget in self.filter_frame.winfo_children():
            widget.destroy()

    def render_filters(self, data):
        print("RENDER FILTERS CALLED")
        self.clear_filters()

        filters = data.get(
            "filters",
            {}
        )

        options = data.get(
            "options",
            {}
        )

        for filter_index, filter_data in filters.items():

            filter_name = filter_data["name"]
            filter_title = filter_data["title"]
            filter_type = filter_data["type"]

            tk.Label(
                self.filter_frame,
                text=fix_persian(filter_title),
                bg="#374151",
                fg="white",
                font=("Arial", 10, "bold")
            ).pack(
                anchor="w",
                padx=5,
                pady=(10, 0)
            )

            if filter_type == "checkbox" and options.get(filter_index):

                filter_options = options.get(
                    filter_index,
                    []
                )

                for option in filter_options[:20]:

                    option_title = option.get(
                        "title_fa",
                        "Unknown"
                    )

                    option_id = option.get(
                        "id"
                    )

                    tk.Button(
                        self.filter_frame,
                        text=fix_persian(option_title),
                        width=25,
                        anchor="w",
                        command=lambda fn=filter_name, oid=option_id: (
                            print(fn, oid),
                            self.apply_checkbox_filter(fn, oid)
                        )
                    ).pack(
                        anchor="w",
                        padx=15,
                        pady=1
                    )

            elif filter_type == "switch":

                tk.Button(
                    self.filter_frame,
                    text="Enable",
                    command=lambda
                    fn=filter_name:
                    self.apply_switch_filter(
                        fn
                    )
                ).pack(
                    anchor="w",
                    padx=15,
                    pady=2
                )

            elif filter_type == "slider":
                min_val = filter_data.get("min", 0)
                max_val = filter_data.get("max", 0)

                slider_row = tk.Frame(self.filter_frame, bg="#374151")
                slider_row.pack(anchor="w", padx=15, pady=3)

                tk.Label(
                    slider_row, text=fix_persian("از:"), bg="#374151", fg="#9ca3af", width=4
                ).pack(side="left")
                min_entry = tk.Entry(slider_row, width=10)
                min_entry.insert(0, str(min_val))
                min_entry.pack(side="left", padx=2)

                tk.Label(
                    slider_row, text=fix_persian("تا:"), bg="#374151", fg="#9ca3af", width=4
                ).pack(side="left")
                max_entry = tk.Entry(slider_row, width=10)
                max_entry.insert(0, str(max_val))
                max_entry.pack(side="left", padx=2)

                tk.Button(
                    self.filter_frame,
                    text=fix_persian("اعمال"),
                    bg=BTN_COLOR,
                    fg="white",
                    relief="flat",
                    cursor="hand2",
                    command=lambda fn=filter_name, mn=min_entry, mx=max_entry: (
                        self.apply_slider_filter(fn, mn.get(), mx.get())
                    )
                ).pack(anchor="w", padx=15, pady=2)

            elif filter_type == "nested_list":
                items = filter_data.get("items", [])
                for item in items[:20]:
                    item_title = item.get("title_fa") or item.get("title", "")
                    item_id = item.get("id")
                    if item_title and item_id:
                        tk.Button(
                            self.filter_frame,
                            text=fix_persian(item_title),
                            width=25,
                            anchor="w",
                            command=lambda fn=filter_name, oid=item_id: (
                                self.apply_checkbox_filter(fn, oid)
                            )
                        ).pack(anchor="w", padx=15, pady=1)

    def apply_checkbox_filter(
        self,
        filter_name,
        option_id
    ):
        self.selected_filters.update(
            SiteClient.unknown(
                filter_name,
                option_id
            )
        )

        self.refresh_results()
        print(self.selected_filters)

    def apply_switch_filter(
        self,
        filter_name
    ):
        self.selected_filters[
            filter_name
        ] = 1

        self.refresh_results()

    def apply_slider_filter(self, filter_name, min_val, max_val):
        try:
            self.selected_filters[f"{filter_name}[min]"] = int(min_val)
            self.selected_filters[f"{filter_name}[max]"] = int(max_val)
            self.refresh_results()
        except ValueError:
            from tkinter import messagebox
            messagebox.showerror("Error", "Please enter valid numbers for the price range.")

    def remove_filters(self):
        self.selected_filters.clear()
        if self.current_query:
            self.refresh_results()


class EditAccountPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        self.title("Edit Account")

        tk.Label(
            self,
            text="Username",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.username = tk.Entry(
            self,
            width=35
        )

        self.username.pack(
            pady=5
        )

        tk.Label(
            self,
            text="Gmail",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.gmail = tk.Entry(
            self,
            width=35
        )

        self.gmail.pack(
            pady=5
        )

        tk.Label(
            self,
            text="New Password",
            bg=BG_COLOR,
            fg="white"
        ).pack()

        self.password = tk.Entry(
            self,
            width=35,
            show="*"
        )

        self.password.pack(
            pady=5
        )

        self.btn(
            "Update Account",
            self.update
        ).pack(
            pady=10
        )

        self.btn(
            "Back",
            lambda: app.show(MainPage)
        ).pack(
            pady=5
        )

        self.btn(
            "Logout",
            self.logout
        ).pack(
            pady=5
        )

        tk.Button(
            self,
            text="Delete Account",
            command=self.delete,
            bg="#dc2626",
            fg="white",
            width=20,
            relief="flat"
        ).pack(
            pady=5
        )

    def refresh_user_data(self):
        self.username.delete(
            0,
            tk.END
        )

        self.gmail.delete(
            0,
            tk.END
        )

        self.password.delete(
            0,
            tk.END
        )

        if not self.app.current_user:
            return

        data = self.app.storage._read()

        user_data = data["users"].get(
            self.app.current_user,
            {}
        )

        self.username.insert(
            0,
            self.app.current_user
        )

        self.gmail.insert(
            0,
            user_data.get(
                "gmail",
                ""
            )
        )

    def update(self):
        username = self.username.get().strip()

        gmail = self.gmail.get().strip()

        password = self.password.get().strip()

        if not gmail.lower().endswith(
            "@gmail.com"
        ):
            messagebox.showerror(
                "Error",
                "Invalid Gmail"
            )
            return

        current_data = self.app.storage._read()

        old_password = current_data[
            "users"
        ][
            self.app.current_user
        ][
            "password"
        ]

        final_password = (
            password
            if password
            else old_password
        )

        ok, msg = self.app.storage.update_account(
            self.app.current_user,
            username,
            gmail,
            final_password
        )

        if ok:
            self.app.current_user = username

            messagebox.showinfo(
                "Success",
                msg
            )

        else:
            messagebox.showerror(
                "Error",
                msg
            )

    def logout(self):
        self.app.current_user = None

        self.app.show(
            LoginPage
        )

    def delete(self):
        self.app.storage.delete_account(
            self.app.current_user
        )

        self.app.current_user = None

        self.app.show(
            LoginPage
        )