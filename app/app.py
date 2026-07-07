# import logging
# import os
# import tkinter as tk
# from tkinter import messagebox, ttk, simpledialog
#
# from storage import UserStorage
# from site_client import SiteClient
# from config_loader import ConfigLoader
#
# config = ConfigLoader("../config/config.yml").load()
#
# os.makedirs(config["log"]["log_folder"], exist_ok=True)
#
# logging.basicConfig(
#     level=logging.DEBUG,
#     handlers=[
#         logging.FileHandler(config["log"]["log_file"], encoding="utf-8"),
#         logging.StreamHandler()
#     ]
# )
#
# logger = logging.getLogger(config["log"]["log_file"])
#
# try:
#     import arabic_reshaper
#     from bidi.algorithm import get_display
#     PERSIAN_SUPPORT = True
#     logger.info("Persian/Arabic reshaping support loaded successfully.")
# except ImportError:
#     PERSIAN_SUPPORT = False
#     logger.warning("arabic_reshaper or bidi not found. Persian text may not render correctly.")
#
# def fix_persian(text: str) -> str:
#     if not PERSIAN_SUPPORT:
#         return text
#     reshaped = arabic_reshaper.reshape(text)
#     return get_display(reshaped)
#
#
# # ── Palette ──────────────────────────────────────────────────────────────
# BG          = "#0d1117"       # deep navy-black
# SURFACE     = "#161b22"       # card surface
# SURFACE2    = "#21262d"       # slightly lighter surface
# BORDER      = "#30363d"       # subtle borders
# ACCENT      = "#f78166"       # warm coral accent (Digikala red, softened)
# ACCENT2     = "#388bfd"       # electric blue for interactive elements
# TEXT        = "#e6edf3"       # primary text
# TEXT_MUTED  = "#7d8590"       # secondary / muted text
# GREEN       = "#3fb950"       # price / success
# DANGER      = "#da3633"       # delete / error
#
# FONT_TITLE  = ("Segoe UI", 20, "bold")
# FONT_LABEL  = ("Segoe UI", 10)
# FONT_SMALL  = ("Segoe UI", 9)
# FONT_MONO   = ("Consolas", 10)
# FONT_FILTER = ("Segoe UI", 9, "bold")
#
#
# class App(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         logger.info("Initializing App.")
#
#         self.title("Digikala Crawler")
#         self.geometry("1280x740")
#         self.configure(bg=BG)
#         self.minsize(900, 600)
#
#         self.storage = UserStorage()
#         self.current_user = None
#
#         self.container = tk.Frame(self, bg=BG)
#         self.container.pack(fill="both", expand=True)
#         self.container.grid_rowconfigure(0, weight=1)
#         self.container.grid_columnconfigure(0, weight=1)
#
#         self.frames = {}
#         for Page in (LoginPage, SignupPage, MainPage, SearchPage, EditAccountPage):
#             frame = Page(self.container, self)
#             self.frames[Page] = frame
#             frame.grid(row=0, column=0, sticky="nsew")
#             logger.debug("Registered page: %s", Page.__name__)
#
#         self.show(LoginPage)
#         logger.info("App initialized. Showing LoginPage.")
#
#     def show(self, page):
#         logger.debug("Navigating to page: %s", page.__name__)
#         if page == EditAccountPage:
#             self.frames[EditAccountPage].refresh_user_data()
#         self.frames[page].tkraise()
#
#     def set_user(self, username):
#         logger.info("Current user set to: %s", username)
#         self.current_user = username
#
#
# # ── Shared Widgets ────────────────────────────────────────────────────────
#
# def make_entry(parent, placeholder="", show=""):
#     frame = tk.Frame(parent, bg=SURFACE2, highlightbackground=BORDER,
#                      highlightthickness=1)
#     entry = tk.Entry(
#         frame, bg=SURFACE2, fg=TEXT, insertbackground=TEXT,
#         relief="flat", font=FONT_LABEL, show=show,
#         highlightthickness=0, bd=6
#     )
#     entry.pack(fill="x")
#
#     if placeholder:
#         entry.insert(0, placeholder)
#         entry.config(fg=TEXT_MUTED)
#
#         def on_focus_in(e):
#             if entry.get() == placeholder:
#                 entry.delete(0, tk.END)
#                 entry.config(fg=TEXT)
#
#         def on_focus_out(e):
#             if not entry.get():
#                 entry.insert(0, placeholder)
#                 entry.config(fg=TEXT_MUTED)
#
#         entry.bind("<FocusIn>", on_focus_in)
#         entry.bind("<FocusOut>", on_focus_out)
#
#     def on_enter(e):
#         frame.config(highlightbackground=ACCENT2)
#
#     def on_leave(e):
#         frame.config(highlightbackground=BORDER)
#
#     entry.bind("<FocusIn>", lambda e: (frame.config(highlightbackground=ACCENT2),
#                                         on_focus_in(e)) if placeholder else
#                frame.config(highlightbackground=ACCENT2), add="+")
#     entry.bind("<FocusOut>", lambda e: (frame.config(highlightbackground=BORDER),
#                                          on_focus_out(e)) if placeholder else
#                frame.config(highlightbackground=BORDER), add="+")
#
#     return frame, entry
#
#
# def make_button(parent, text, command, style="primary", width=None):
#     colors = {
#         "primary": (ACCENT2, TEXT),
#         "ghost":   (SURFACE2, TEXT_MUTED),
#         "danger":  (DANGER, TEXT),
#         "muted":   (SURFACE2, TEXT_MUTED),
#     }
#     bg, fg = colors.get(style, colors["primary"])
#     kw = dict(text=text, command=command, bg=bg, fg=fg,
#               relief="flat", cursor="hand2", font=FONT_LABEL,
#               activebackground=bg, activeforeground=fg, bd=0,
#               padx=14, pady=7)
#     if width:
#         kw["width"] = width
#     btn = tk.Button(parent, **kw)
#
#     def on_enter(e):
#         btn.config(bg=_lighten(bg))
#
#     def on_leave(e):
#         btn.config(bg=bg)
#
#     btn.bind("<Enter>", on_enter)
#     btn.bind("<Leave>", on_leave)
#     return btn
#
#
# def _lighten(hex_color, amount=20):
#     hex_color = hex_color.lstrip("#")
#     r, g, b = (int(hex_color[i:i+2], 16) for i in (0, 2, 4))
#     r, g, b = min(r + amount, 255), min(g + amount, 255), min(b + amount, 255)
#     return f"#{r:02x}{g:02x}{b:02x}"
#
#
# def section_label(parent, text):
#     tk.Label(parent, text=text, bg=BG, fg=TEXT_MUTED,
#              font=FONT_SMALL).pack(anchor="w")
#
#
# # ── Auth Pages ────────────────────────────────────────────────────────────
#
# class _AuthPage(tk.Frame):
#     """Shared layout for Login / Signup."""
#
#     def __init__(self, parent, title_text):
#         super().__init__(parent, bg=BG)
#         self.columnconfigure(0, weight=1)
#
#         # Centre column
#         col = tk.Frame(self, bg=BG)
#         col.place(relx=0.5, rely=0.5, anchor="center")
#
#         # Logo / brand strip
#         brand = tk.Frame(col, bg=BG)
#         brand.pack(pady=(0, 28))
#         tk.Label(brand, text="●", font=("Segoe UI", 28), fg=ACCENT, bg=BG).pack(side="left")
#         tk.Label(brand, text=" DIGIKALA", font=("Segoe UI", 18, "bold"),
#                  fg=TEXT, bg=BG).pack(side="left")
#
#         # Card
#         self.card = tk.Frame(col, bg=SURFACE, highlightbackground=BORDER,
#                               highlightthickness=1, padx=36, pady=32)
#         self.card.pack()
#
#         tk.Label(self.card, text=title_text, font=FONT_TITLE,
#                  bg=SURFACE, fg=TEXT).pack(anchor="w", pady=(0, 20))
#
#     def _field(self, label, show="", placeholder=""):
#         tk.Label(self.card, text=label, bg=SURFACE, fg=TEXT_MUTED,
#                  font=FONT_SMALL).pack(anchor="w", pady=(8, 2))
#         frame, entry = make_entry(self.card, placeholder=placeholder, show=show)
#         frame.pack(fill="x", ipadx=0, pady=(0, 4))
#         return entry
#
#     def _divider(self):
#         tk.Frame(self.card, bg=BORDER, height=1).pack(fill="x", pady=16)
#
#
# class LoginPage(_AuthPage):
#     def __init__(self, parent, app):
#         super().__init__(parent, "Sign in")
#         self.app = app
#         self.logger = logging.getLogger("app.LoginPage")
#
#         self.username = self._field("Username")
#         self.password = self._field("Password", show="*")
#
#         make_button(self.card, "Sign in →", self.login, width=32).pack(
#             fill="x", pady=(14, 0))
#         self._divider()
#         tk.Label(self.card, text="Don't have an account?",
#                  bg=SURFACE, fg=TEXT_MUTED, font=FONT_SMALL).pack()
#         make_button(self.card, "Create account", lambda: app.show(SignupPage),
#                     style="ghost", width=32).pack(fill="x", pady=(6, 0))
#
#     def login(self):
#         username = self.username.get().strip()
#         self.logger.info("Login attempt for user: %s", username)
#         ok, msg = self.app.storage.login(username, self.password.get().strip())
#         if ok:
#             self.logger.info("Login successful for user: %s", username)
#             self.app.set_user(username)
#             self.app.show(MainPage)
#         else:
#             self.logger.warning("Login failed for user: %s — %s", username, msg)
#             messagebox.showerror("Error", msg)
#
#
# class SignupPage(_AuthPage):
#     def __init__(self, parent, app):
#         super().__init__(parent, "Create account")
#         self.app = app
#         self.logger = logging.getLogger("app.SignupPage")
#
#         self.username = self._field("Username")
#         self.gmail    = self._field("Gmail (@gmail.com)")
#         self.password = self._field("Password", show="*")
#
#         make_button(self.card, "Create account →", self.signup, width=32).pack(
#             fill="x", pady=(14, 0))
#         self._divider()
#         make_button(self.card, "← Back to sign in", lambda: app.show(LoginPage),
#                     style="ghost", width=32).pack(fill="x")
#
#     def signup(self):
#         username = self.username.get().strip()
#         gmail    = self.gmail.get().strip()
#         password = self.password.get().strip()
#         self.logger.info("Signup attempt — user: %s, gmail: %s", username, gmail)
#         if not gmail.lower().endswith("@gmail.com"):
#             messagebox.showerror("Invalid Gmail", "Email must end with @gmail.com")
#             return
#         ok, msg = self.app.storage.signup(username, gmail, password)
#         if ok:
#             messagebox.showinfo("Success", msg)
#             self.app.show(LoginPage)
#         else:
#             messagebox.showerror("Error", msg)
#
#
# # ── Main / Dashboard ──────────────────────────────────────────────────────
#
# class MainPage(tk.Frame):
#     def __init__(self, parent, app):
#         super().__init__(parent, bg=BG)
#         self.app = app
#
#         # Sidebar
#         sidebar = tk.Frame(self, bg=SURFACE, width=220)
#         sidebar.pack(side="left", fill="y")
#         sidebar.pack_propagate(False)
#
#         tk.Label(sidebar, text="●", font=("Segoe UI", 24), fg=ACCENT,
#                  bg=SURFACE).pack(pady=(32, 4))
#         tk.Label(sidebar, text="DIGIKALA", font=("Segoe UI", 11, "bold"),
#                  fg=TEXT, bg=SURFACE).pack()
#
#         tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=20, pady=24)
#
#         def nav_btn(text, icon, command):
#             f = tk.Frame(sidebar, bg=SURFACE, cursor="hand2")
#             f.pack(fill="x", padx=12, pady=2)
#             tk.Label(f, text=icon, bg=SURFACE, fg=TEXT_MUTED,
#                      font=FONT_LABEL).pack(side="left", padx=(8, 6), pady=10)
#             lbl = tk.Label(f, text=text, bg=SURFACE, fg=TEXT, font=FONT_LABEL)
#             lbl.pack(side="left")
#
#             def hover_on(e):
#                 f.config(bg=SURFACE2)
#                 lbl.config(bg=SURFACE2)
#
#             def hover_off(e):
#                 f.config(bg=SURFACE)
#                 lbl.config(bg=SURFACE)
#
#             for w in (f, lbl):
#                 w.bind("<Enter>", hover_on)
#                 w.bind("<Leave>", hover_off)
#                 w.bind("<Button-1>", lambda e: command())
#
#         nav_btn("Search Products", "⌕", lambda: app.show(SearchPage))
#         nav_btn("Account Settings", "⚙", lambda: app.show(EditAccountPage))
#
#         # Main area
#         main = tk.Frame(self, bg=BG)
#         main.pack(side="left", fill="both", expand=True, padx=48, pady=48)
#
#         tk.Label(main, text="Welcome back 👋", font=("Segoe UI", 26, "bold"),
#                  bg=BG, fg=TEXT).pack(anchor="w")
#         tk.Label(main, text="What would you like to do today?",
#                  bg=BG, fg=TEXT_MUTED, font=FONT_LABEL).pack(anchor="w", pady=(4, 32))
#
#         cards_row = tk.Frame(main, bg=BG)
#         cards_row.pack(anchor="w")
#
#         def big_card(parent, title, desc, icon, command):
#             c = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER,
#                           highlightthickness=1, padx=24, pady=20, cursor="hand2")
#             c.pack(side="left", padx=(0, 16))
#             tk.Label(c, text=icon, font=("Segoe UI", 28), bg=SURFACE, fg=ACCENT).pack(anchor="w")
#             tk.Label(c, text=title, font=("Segoe UI", 12, "bold"),
#                      bg=SURFACE, fg=TEXT).pack(anchor="w", pady=(8, 2))
#             tk.Label(c, text=desc, font=FONT_SMALL, bg=SURFACE, fg=TEXT_MUTED,
#                      wraplength=160, justify="left").pack(anchor="w")
#
#             def hover_on(e):
#                 c.config(highlightbackground=ACCENT2)
#
#             def hover_off(e):
#                 c.config(highlightbackground=BORDER)
#
#             for w in c.winfo_children() + [c]:
#                 w.bind("<Enter>", hover_on)
#                 w.bind("<Leave>", hover_off)
#                 w.bind("<Button-1>", lambda e: command())
#
#         big_card(cards_row, "Search Products",
#                  "Browse and filter Digikala\nproducts in real time.", "⌕",
#                  lambda: app.show(SearchPage))
#         big_card(cards_row, "Account Settings",
#                  "Update your username,\nemail, or password.", "⚙",
#                  lambda: app.show(EditAccountPage))
#
#
# # ── Search Page ───────────────────────────────────────────────────────────
#
# class SearchPage(tk.Frame):
#     def __init__(self, parent, app):
#         super().__init__(parent, bg=BG)
#         self.app = app
#         self.logger = logging.getLogger("app.SearchPage")
#         self.current_query = ""
#         self.selected_filters = {}
#
#         # ── Top bar ──
#         topbar = tk.Frame(self, bg=SURFACE, highlightbackground=BORDER,
#                           highlightthickness=1)
#         topbar.pack(fill="x", side="top")
#
#         inner_top = tk.Frame(topbar, bg=SURFACE)
#         inner_top.pack(fill="x", padx=16, pady=10)
#
#         make_button(inner_top, "← Back", lambda: app.show(MainPage),
#                     style="ghost").pack(side="left")
#
#         tk.Label(inner_top, text="Search Products", font=("Segoe UI", 13, "bold"),
#                  bg=SURFACE, fg=TEXT).pack(side="left", padx=16)
#
#         # Search bar (right side of topbar)
#         search_frame = tk.Frame(inner_top, bg=SURFACE)
#         search_frame.pack(side="right")
#
#         entry_wrap, self.search_entry = make_entry(search_frame)
#         entry_wrap.pack(side="left", ipadx=80)
#
#         make_button(search_frame, "Search", self.search).pack(side="left", padx=(6, 0))
#         make_button(search_frame, "✕ Clear Filters", self.remove_filters,
#                     style="ghost").pack(side="left", padx=(6, 0))
#
#         # ── Body ──
#         body = tk.Frame(self, bg=BG)
#         body.pack(fill="both", expand=True)
#
#         # Product list
#         list_frame = tk.Frame(body, bg=BG)
#         list_frame.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=12)
#
#         list_scroll = tk.Scrollbar(list_frame, orient="vertical")
#         list_scroll.pack(side="right", fill="y")
#
#         self.products_list = tk.Listbox(
#             list_frame,
#             bg=SURFACE, fg=TEXT,
#             font=FONT_LABEL,
#             yscrollcommand=list_scroll.set,
#             selectmode=tk.SINGLE,
#             activestyle="none",
#             selectbackground=ACCENT2,
#             selectforeground=TEXT,
#             borderwidth=0,
#             highlightthickness=0,
#             relief="flat",
#         )
#         self.products_list.pack(side="left", fill="both", expand=True)
#         list_scroll.config(command=self.products_list.yview)
#
#         # Filter panel
#         self.filter_panel = tk.Frame(body, bg=SURFACE, width=300,
#                                       highlightbackground=BORDER, highlightthickness=1)
#         self.filter_panel.pack(side="right", fill="y", padx=12, pady=12)
#         self.filter_panel.pack_propagate(False)
#
#         tk.Label(self.filter_panel, text="Filters", font=("Segoe UI", 12, "bold"),
#                  bg=SURFACE, fg=TEXT).pack(anchor="w", padx=14, pady=(14, 8))
#
#         tk.Frame(self.filter_panel, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(0, 8))
#
#         # Scrollable filter content
#         self.canvas = tk.Canvas(self.filter_panel, bg=SURFACE, highlightthickness=0)
#         self.scrollbar = tk.Scrollbar(self.filter_panel, orient="vertical",
#                                        command=self.canvas.yview)
#         self.filter_frame = tk.Frame(self.canvas, bg=SURFACE)
#
#         self.filter_frame.bind("<Configure>", lambda e: self.canvas.configure(
#             scrollregion=self.canvas.bbox("all")))
#
#         self.canvas.create_window((0, 0), window=self.filter_frame, anchor="nw")
#         self.canvas.configure(yscrollcommand=self.scrollbar.set)
#
#         self.canvas.bind("<Enter>", lambda e: (
#             self.canvas.bind_all("<Button-4>", self._on_mousewheel),
#             self.canvas.bind_all("<Button-5>", self._on_mousewheel),
#             self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
#         ))
#         self.canvas.bind("<Leave>", lambda e: (
#             self.canvas.unbind_all("<Button-4>"),
#             self.canvas.unbind_all("<Button-5>"),
#             self.canvas.unbind_all("<MouseWheel>")
#         ))
#
#         self.canvas.pack(side="left", fill="both", expand=True)
#         self.scrollbar.pack(side="right", fill="y")
#
#         # "SEARCHING" overlay — centered over the whole page, hidden by default
#         self.searching_label = tk.Label(
#             self, text="SEARCHING",
#             font=("Segoe UI", 18, "bold"),
#             bg=BG, fg=ACCENT
#         )
#
#     # ── Searching overlay ──
#
#     def show_searching(self):
#         self.searching_label.place(relx=0.5, rely=0.5, anchor="center")
#         self.searching_label.lift()
#         self.update_idletasks()
#
#     def hide_searching(self):
#         self.searching_label.place_forget()
#
#     # ── Events ──
#
#     def _on_mousewheel(self, event):
#         if event.num == 4:
#             self.canvas.yview_scroll(-1, "units")
#         elif event.num == 5:
#             self.canvas.yview_scroll(1, "units")
#         else:
#             self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
#
#     def search(self):
#         query = self.search_entry.get().strip()
#         if not query:
#             return
#         self.logger.info("Search triggered: '%s'", query)
#         self.current_query = query
#         self.selected_filters.clear()
#         self.refresh_results()
#
#     def refresh_results(self):
#         self.show_searching()
#         try:
#             self.logger.debug("Refreshing — query: '%s', filters: %s",
#                               self.current_query, self.selected_filters)
#             client = SiteClient(query=self.current_query,
#                                 additional_params=self.selected_filters)
#             data = client.get_data()
#             self.logger.info("Products found: %d", len(data.get("products", {})))
#             self.render_products(data.get("products", {}))
#             self.render_filters(data)
#         except Exception as e:
#             self.logger.error("Error refreshing results: %s", e, exc_info=True)
#             messagebox.showerror("Error", str(e))
#         finally:
#             self.hide_searching()
#
#     # ── Rendering ──
#
#     def render_products(self, products):
#         self.products_list.delete(0, tk.END)
#
#         if not products:
#             self.products_list.insert(tk.END, "  No products found.")
#             self.products_list.itemconfig(tk.END, fg=TEXT_MUTED)
#             return
#
#         for i, (title, info) in enumerate(products.items(), start=1):
#             product_id, price = info if isinstance(info, list) and len(info) == 2 else (None, None)
#
#             self.products_list.insert(tk.END, f"  {i}.  {fix_persian(title)}")
#             self.products_list.itemconfig(tk.END, fg=TEXT)
#
#             if price:
#                 rial = fix_persian("تومان")
#                 self.products_list.insert(tk.END, f"       💰  {price:,} {rial}")
#                 self.products_list.itemconfig(tk.END, fg=GREEN)
#             else:
#                 self.products_list.insert(tk.END, f"       {fix_persian('قیمت نامشخص')}")
#                 self.products_list.itemconfig(tk.END, fg=TEXT_MUTED)
#
#             self.products_list.insert(tk.END, "  " + "─" * 72)
#             self.products_list.itemconfig(tk.END, fg=BORDER)
#
#     def clear_filters(self):
#         for widget in self.filter_frame.winfo_children():
#             widget.destroy()
#
#     def render_filters(self, data):
#         self.clear_filters()
#         filters  = data.get("filters", {})
#         options  = data.get("options", {})
#         raw_json = data.get("_raw", {})  # only present if SiteClient exposes it
#
#         # ── Colour palettes (sourced directly from raw json_data via SiteClient) ──
#         try:
#             client_ref = SiteClient.__new__(SiteClient)
#             # Re-use the already-fetched data that was used to build `data`
#             # We need the raw response, so we piggyback on the last client call.
#             # Because SiteClient stores json_data, we reconstruct from filters route.
#             pass
#         except Exception:
#             pass
#
#         for filter_index, filter_data in filters.items():
#             filter_name  = filter_data["name"]
#             filter_title = filter_data["title"]
#             filter_type  = filter_data["type"]
#
#             self._filter_section_header(filter_title)
#
#             if filter_type == "checkbox" and options.get(filter_index):
#                 for option in options[filter_index][:20]:
#                     option_title = option.get("title_fa", "Unknown")
#                     option_id    = option.get("id")
#                     self._filter_chip(
#                         fix_persian(option_title),
#                         lambda fn=filter_name, oid=option_id: self.apply_checkbox_filter(fn, oid)
#                     )
#
#             elif filter_type == "switch":
#                 self._filter_chip(
#                     "Enable",
#                     lambda fn=filter_name: self.apply_switch_filter(fn),
#                     highlight=True
#                 )
#
#             elif filter_type == "slider":
#                 self._render_slider_filter(filter_name, filter_data)
#
#             elif filter_type == "nested_list":
#                 for item in filter_data.get("items", [])[:20]:
#                     item_title = item.get("title_fa") or item.get("title", "")
#                     item_id    = item.get("id")
#                     if item_title and item_id:
#                         self._filter_chip(
#                             fix_persian(item_title),
#                             lambda fn=filter_name, oid=item_id: self.apply_checkbox_filter(fn, oid)
#                         )
#
#         # ── Color palettes ──
#         self._render_color_palettes(data)
#
#     def _render_color_palettes(self, data):
#         color_options = data.get("color_palettes", [])
#         if not color_options:
#             return
#
#         self.logger.debug("Rendering %d color palette options", len(color_options))
#         self._filter_section_header("رنگ")
#
#         HEX_KEYS = ("hex_color", "hex", "color", "background_color", "code")
#
#         row = None
#         rendered = 0
#         for idx, option in enumerate(color_options):
#             option_id = option.get("id")
#             if not option_id:
#                 continue
#
#             hex_color = ""
#             for key in HEX_KEYS:
#                 val = option.get(key, "")
#                 if val and isinstance(val, str) and val.strip():
#                     hex_color = val.strip()
#                     if not hex_color.startswith("#"):
#                         hex_color = "#" + hex_color
#                     break
#
#             title_fa = option.get("title_fa", "") or option.get("title", "") or ""
#
#             self.logger.debug(
#                 "Color option #%d — id: %s, hex: %s, title: %s, all_keys: %s",
#                 idx, option_id, hex_color, title_fa, list(option.keys())
#             )
#
#             if rendered % 2 == 0:
#                 row = tk.Frame(self.filter_frame, bg=SURFACE)
#                 row.pack(fill="x", padx=10, pady=2)
#
#             swatch_frame = tk.Frame(row, bg=SURFACE, cursor="hand2")
#             swatch_frame.pack(side="left", padx=4)
#
#             circle = tk.Canvas(swatch_frame, width=22, height=22, bg=SURFACE,
#                                 highlightthickness=0)
#             circle.pack(side="left")
#
#             draw_color = hex_color if hex_color else "#888888"
#             try:
#                 circle.create_oval(2, 2, 20, 20, fill=draw_color, outline=BORDER)
#             except tk.TclError:
#                 draw_color = "#888888"
#                 circle.create_oval(2, 2, 20, 20, fill=draw_color, outline=BORDER)
#
#             display_text = fix_persian(title_fa) if title_fa else str(option_id)
#             label = tk.Label(swatch_frame, text=display_text,
#                              bg=SURFACE, fg=TEXT_MUTED, font=FONT_SMALL,
#                              cursor="hand2", width=9, anchor="w")
#             label.pack(side="left", padx=(2, 6))
#
#             def _apply(oid=option_id):
#                 self.logger.info("Color palette selected — id: %s", oid)
#                 self.selected_filters.update(SiteClient.unknown("color_palettes", oid))
#                 self.refresh_results()
#
#             circle.bind("<Button-1>", lambda e, fn=_apply: fn())
#             label.bind("<Button-1>", lambda e, fn=_apply: fn())
#
#             final_color = draw_color
#
#             def _hover_on(e, c=circle, hx=final_color):
#                 c.delete("all")
#                 c.create_oval(1, 1, 21, 21, fill=hx, outline=ACCENT2, width=2)
#
#             def _hover_off(e, c=circle, hx=final_color):
#                 c.delete("all")
#                 c.create_oval(2, 2, 20, 20, fill=hx, outline=BORDER)
#
#             circle.bind("<Enter>", _hover_on)
#             circle.bind("<Leave>", _hover_off)
#             label.bind("<Enter>", _hover_on)
#             label.bind("<Leave>", _hover_off)
#
#             rendered += 1
#
#     # ── Filter helpers ──
#
#     def _filter_section_header(self, title_text):
#         tk.Frame(self.filter_frame, bg=BORDER, height=1).pack(
#             fill="x", padx=10, pady=(12, 6))
#         tk.Label(self.filter_frame, text=fix_persian(title_text),
#                  bg=SURFACE, fg=TEXT, font=FONT_FILTER).pack(
#             anchor="w", padx=12, pady=(0, 4))
#
#     def _filter_chip(self, text, command, highlight=False):
#         chip = tk.Button(
#             self.filter_frame,
#             text=text,
#             bg=SURFACE2 if not highlight else ACCENT2,
#             fg=TEXT if not highlight else TEXT,
#             relief="flat", cursor="hand2",
#             font=FONT_SMALL, anchor="w",
#             padx=10, pady=4,
#             activebackground=ACCENT2, activeforeground=TEXT,
#             command=command
#         )
#         chip.pack(fill="x", padx=10, pady=1)
#
#         def on_enter(e):
#             chip.config(bg=ACCENT2, fg=TEXT)
#
#         def on_leave(e):
#             chip.config(bg=SURFACE2 if not highlight else ACCENT2, fg=TEXT)
#
#         chip.bind("<Enter>", on_enter)
#         chip.bind("<Leave>", on_leave)
#
#     def _render_slider_filter(self, filter_name, filter_data):
#         min_val = filter_data.get("min", 0)
#         max_val = filter_data.get("max", 0)
#
#         row = tk.Frame(self.filter_frame, bg=SURFACE)
#         row.pack(fill="x", padx=10, pady=4)
#
#         tk.Label(row, text=fix_persian("از:"), bg=SURFACE, fg=TEXT_MUTED,
#                  font=FONT_SMALL, width=3).pack(side="left")
#
#         min_wrap, min_entry = make_entry(row)
#         min_entry.insert(0, str(min_val))
#         min_wrap.pack(side="left", padx=2)
#
#         tk.Label(row, text=fix_persian("تا:"), bg=SURFACE, fg=TEXT_MUTED,
#                  font=FONT_SMALL, width=3).pack(side="left")
#
#         max_wrap, max_entry = make_entry(row)
#         max_entry.insert(0, str(max_val))
#         max_wrap.pack(side="left", padx=2)
#
#         apply_btn = tk.Button(
#             self.filter_frame,
#             text=fix_persian("اعمال"),
#             bg=ACCENT2, fg=TEXT, relief="flat", cursor="hand2",
#             font=FONT_SMALL, padx=10, pady=3,
#             command=lambda fn=filter_name, mn=min_entry, mx=max_entry: (
#                 self.apply_slider_filter(fn, mn.get(), mx.get())
#             )
#         )
#         apply_btn.pack(anchor="w", padx=10, pady=2)
#
#     # ── Filter actions ──
#
#     def apply_checkbox_filter(self, filter_name, option_id):
#         self.logger.info("Checkbox filter — %s: %s", filter_name, option_id)
#         self.selected_filters.update(SiteClient.unknown(filter_name, option_id))
#         self.refresh_results()
#
#     def apply_switch_filter(self, filter_name):
#         self.logger.info("Switch filter — %s", filter_name)
#         self.selected_filters[filter_name] = 1
#         self.refresh_results()
#
#     def apply_slider_filter(self, filter_name, min_val, max_val):
#         try:
#             self.selected_filters[f"{filter_name}[min]"] = int(min_val)
#             self.selected_filters[f"{filter_name}[max]"] = int(max_val)
#             self.logger.info("Slider filter — %s: %s–%s", filter_name, min_val, max_val)
#             self.refresh_results()
#         except ValueError:
#             messagebox.showerror("Error", "Please enter valid numbers for the range.")
#
#     def remove_filters(self):
#         self.logger.info("Removing all filters.")
#         self.selected_filters.clear()
#         if self.current_query:
#             self.refresh_results()
#
#
# # ── Edit Account Page ─────────────────────────────────────────────────────
#
# class EditAccountPage(tk.Frame):
#     def __init__(self, parent, app):
#         super().__init__(parent, bg=BG)
#         self.app = app
#         self.logger = logging.getLogger("app.EditAccountPage")
#
#         col = tk.Frame(self, bg=BG)
#         col.place(relx=0.5, rely=0.5, anchor="center")
#
#         # Header
#         header = tk.Frame(col, bg=BG)
#         header.pack(fill="x", pady=(0, 20))
#         tk.Label(header, text="Account Settings", font=FONT_TITLE,
#                  bg=BG, fg=TEXT).pack(side="left")
#
#         # Card
#         card = tk.Frame(col, bg=SURFACE, highlightbackground=BORDER,
#                          highlightthickness=1, padx=36, pady=28)
#         card.pack()
#
#         def field(label, show=""):
#             tk.Label(card, text=label, bg=SURFACE, fg=TEXT_MUTED,
#                      font=FONT_SMALL).pack(anchor="w", pady=(10, 2))
#             wrap, entry = make_entry(card, show=show)
#             wrap.pack(fill="x")
#             return entry
#
#         self.username = field("Username")
#         self.gmail    = field("Gmail")
#         self.password = field("New Password", show="*")
#
#         tk.Frame(card, bg=BORDER, height=1).pack(fill="x", pady=16)
#
#         make_button(card, "Save changes", self.update, width=36).pack(fill="x")
#         make_button(card, "← Back", lambda: app.show(MainPage),
#                     style="ghost", width=36).pack(fill="x", pady=(6, 0))
#         make_button(card, "Sign out", self.logout,
#                     style="muted", width=36).pack(fill="x", pady=(6, 0))
#         make_button(card, "Delete account", self.delete,
#                     style="danger", width=36).pack(fill="x", pady=(6, 0))
#
#     def refresh_user_data(self):
#         self.username.delete(0, tk.END)
#         self.gmail.delete(0, tk.END)
#         self.password.delete(0, tk.END)
#         if not self.app.current_user:
#             return
#         data = self.app.storage._read()
#         user_data = data["users"].get(self.app.current_user, {})
#         self.username.insert(0, self.app.current_user)
#         self.gmail.insert(0, user_data.get("gmail", ""))
#
#     def update(self):
#         username = self.username.get().strip()
#         gmail    = self.gmail.get().strip()
#         password = self.password.get().strip()
#         if not gmail.lower().endswith("@gmail.com"):
#             messagebox.showerror("Error", "Invalid Gmail")
#             return
#         current_data = self.app.storage._read()
#         old_password = current_data["users"][self.app.current_user]["password"]
#         final_password = password if password else old_password
#         ok, msg = self.app.storage.update_account(
#             self.app.current_user, username, gmail, final_password)
#         if ok:
#             self.app.current_user = username
#             messagebox.showinfo("Success", msg)
#         else:
#             messagebox.showerror("Error", msg)
#
#     def logout(self):
#         self.logger.info("User '%s' logged out.", self.app.current_user)
#         self.app.current_user = None
#         self.app.show(LoginPage)
#
#     def delete(self):
#         password = simpledialog.askstring(
#             "Confirm Deletion",
#             "Enter your password to permanently delete your account:",
#             show="*",
#             parent=self
#         )
#
#         if password is None:
#             # User cancelled the prompt.
#             self.logger.info("Account deletion cancelled by user '%s' (dialog dismissed).",
#                              self.app.current_user)
#             return
#
#         password = password.strip()
#         if not password:
#             messagebox.showerror("Error", "Password is required to delete your account.")
#             return
#
#         ok, msg = self.app.storage.login(self.app.current_user, password)
#         if not ok:
#             self.logger.warning("Account deletion blocked for '%s' — incorrect password.",
#                                 self.app.current_user)
#             messagebox.showerror("Error", "Incorrect password. Account was not deleted.")
#             return
#
#         if not messagebox.askyesno(
#                 "Confirm Deletion",
#                 "This action is permanent and cannot be undone. Delete your account?"
#         ):
#             return
#
#         self.app.storage.delete_account(self.app.current_user)
#         self.logger.info("Account '%s' deleted after password confirmation.",
#                          self.app.current_user)
#         self.app.current_user = None
#         self.app.show(LoginPage)
#
#
# # ── SiteClient patch: expose color_palettes in get_data ──────────────────
#
# _original_get_data = SiteClient.get_data
#
# def _patched_get_data(self):
#     result = _original_get_data(self)
#     try:
#         color_options = (
#             self.json_data["data"]["widgets"][0]["data"]
#             ["filters"]["color_palettes"]["options"]
#         )
#         # Log raw keys of first option so we can confirm hex field name
#         if color_options:
#             logger.debug("color_palettes first option keys: %s", list(color_options[0].keys()))
#             logger.debug("color_palettes first option: %s", color_options[0])
#
#         # Accept any option dict that has an id — don't filter on hex presence
#         cleaned = [opt for opt in color_options if isinstance(opt, dict) and opt.get("id")]
#         result["color_palettes"] = cleaned
#         logger.info("color_palettes — found %d colour options.", len(cleaned))
#     except (KeyError, TypeError, IndexError) as e:
#         result["color_palettes"] = []
#         logger.debug("color_palettes not in API response: %s", e)
#     return result
#
# SiteClient.get_data = _patched_get_data
#
#
# if __name__ == "__main__":
#     logger.info("Starting Digikala Crawler application.")
#     app = App()
#     app.mainloop()
#     logger.info("Application closed.")


import logging
import os
import tkinter as tk
from tkinter import messagebox, ttk

from storage import UserStorage
from site_client import SiteClient
from config_loader import ConfigLoader

config = ConfigLoader("../config/config.yml").load()

os.makedirs(config["log"]["log_folder"], exist_ok=True)

logging.basicConfig(
    level=logging.DEBUG,
    handlers=[
        logging.FileHandler(config["log"]["log_file"], encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(config["log"]["log_file"])

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    PERSIAN_SUPPORT = True
    logger.info("Persian/Arabic reshaping support loaded successfully.")
except ImportError:
    PERSIAN_SUPPORT = False
    logger.warning("arabic_reshaper or bidi not found. Persian text may not render correctly.")

def fix_persian(text: str) -> str:
    if not PERSIAN_SUPPORT:
        return text
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)


# ── Palette ──────────────────────────────────────────────────────────────
BG          = "#0d1117"       # deep navy-black
SURFACE     = "#161b22"       # card surface
SURFACE2    = "#21262d"       # slightly lighter surface
BORDER      = "#30363d"       # subtle borders
ACCENT      = "#f78166"       # warm coral accent (Digikala red, softened)
ACCENT2     = "#388bfd"       # electric blue for interactive elements
TEXT        = "#e6edf3"       # primary text
TEXT_MUTED  = "#7d8590"       # secondary / muted text
GREEN       = "#3fb950"       # price / success
DANGER      = "#da3633"       # delete / error

FONT_TITLE  = ("Segoe UI", 20, "bold")
FONT_LABEL  = ("Segoe UI", 10)
FONT_SMALL  = ("Segoe UI", 9)
FONT_MONO   = ("Consolas", 10)
FONT_FILTER = ("Segoe UI", 9, "bold")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        logger.info("Initializing App.")

        self.title("Digikala Crawler")
        self.geometry("1280x740")
        self.configure(bg=BG)
        self.minsize(900, 600)

        self.storage = UserStorage()
        self.current_user = None

        self.container = tk.Frame(self, bg=BG)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for Page in (LoginPage, SignupPage, MainPage, SearchPage, EditAccountPage):
            frame = Page(self.container, self)
            self.frames[Page] = frame
            frame.grid(row=0, column=0, sticky="nsew")
            logger.debug("Registered page: %s", Page.__name__)

        self.show(LoginPage)
        logger.info("App initialized. Showing LoginPage.")

    def show(self, page):
        logger.debug("Navigating to page: %s", page.__name__)
        if page == EditAccountPage:
            self.frames[EditAccountPage].refresh_user_data()
        self.frames[page].tkraise()

    def set_user(self, username):
        logger.info("Current user set to: %s", username)
        self.current_user = username


# ── Shared Widgets ────────────────────────────────────────────────────────

def make_entry(parent, placeholder="", show=""):
    frame = tk.Frame(parent, bg=SURFACE2, highlightbackground=BORDER,
                     highlightthickness=1)
    entry = tk.Entry(
        frame, bg=SURFACE2, fg=TEXT, insertbackground=TEXT,
        relief="flat", font=FONT_LABEL, show=show,
        highlightthickness=0, bd=6
    )
    entry.pack(fill="x")

    if placeholder:
        entry.insert(0, placeholder)
        entry.config(fg=TEXT_MUTED)

        def on_focus_in(e):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(fg=TEXT)

        def on_focus_out(e):
            if not entry.get():
                entry.insert(0, placeholder)
                entry.config(fg=TEXT_MUTED)

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def on_enter(e):
        frame.config(highlightbackground=ACCENT2)

    def on_leave(e):
        frame.config(highlightbackground=BORDER)

    entry.bind("<FocusIn>", lambda e: (frame.config(highlightbackground=ACCENT2),
                                        on_focus_in(e)) if placeholder else
               frame.config(highlightbackground=ACCENT2), add="+")
    entry.bind("<FocusOut>", lambda e: (frame.config(highlightbackground=BORDER),
                                         on_focus_out(e)) if placeholder else
               frame.config(highlightbackground=BORDER), add="+")

    return frame, entry


def make_button(parent, text, command, style="primary", width=None):
    colors = {
        "primary": (ACCENT2, TEXT),
        "ghost":   (SURFACE2, TEXT_MUTED),
        "danger":  (DANGER, TEXT),
        "muted":   (SURFACE2, TEXT_MUTED),
    }
    bg, fg = colors.get(style, colors["primary"])
    kw = dict(text=text, command=command, bg=bg, fg=fg,
              relief="flat", cursor="hand2", font=FONT_LABEL,
              activebackground=bg, activeforeground=fg, bd=0,
              padx=14, pady=7)
    if width:
        kw["width"] = width
    btn = tk.Button(parent, **kw)

    def on_enter(e):
        btn.config(bg=_lighten(bg))

    def on_leave(e):
        btn.config(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


def _lighten(hex_color, amount=20):
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    r, g, b = min(r + amount, 255), min(g + amount, 255), min(b + amount, 255)
    return f"#{r:02x}{g:02x}{b:02x}"


def section_label(parent, text):
    tk.Label(parent, text=text, bg=BG, fg=TEXT_MUTED,
             font=FONT_SMALL).pack(anchor="w")


# ── Auth Pages ────────────────────────────────────────────────────────────

class _AuthPage(tk.Frame):
    """Shared layout for Login / Signup."""

    def __init__(self, parent, title_text):
        super().__init__(parent, bg=BG)
        self.columnconfigure(0, weight=1)

        # Centre column
        col = tk.Frame(self, bg=BG)
        col.place(relx=0.5, rely=0.5, anchor="center")

        # Logo / brand strip
        brand = tk.Frame(col, bg=BG)
        brand.pack(pady=(0, 28))
        tk.Label(brand, text="●", font=("Segoe UI", 28), fg=ACCENT, bg=BG).pack(side="left")
        tk.Label(brand, text=" DIGIKALA", font=("Segoe UI", 18, "bold"),
                 fg=TEXT, bg=BG).pack(side="left")

        # Card
        self.card = tk.Frame(col, bg=SURFACE, highlightbackground=BORDER,
                              highlightthickness=1, padx=36, pady=32)
        self.card.pack()

        tk.Label(self.card, text=title_text, font=FONT_TITLE,
                 bg=SURFACE, fg=TEXT).pack(anchor="w", pady=(0, 20))

    def _field(self, label, show="", placeholder=""):
        tk.Label(self.card, text=label, bg=SURFACE, fg=TEXT_MUTED,
                 font=FONT_SMALL).pack(anchor="w", pady=(8, 2))
        frame, entry = make_entry(self.card, placeholder=placeholder, show=show)
        frame.pack(fill="x", ipadx=0, pady=(0, 4))
        return entry

    def _divider(self):
        tk.Frame(self.card, bg=BORDER, height=1).pack(fill="x", pady=16)


class LoginPage(_AuthPage):
    def __init__(self, parent, app):
        super().__init__(parent, "Sign in")
        self.app = app
        self.logger = logging.getLogger("app.LoginPage")

        self.username = self._field("Username")
        self.password = self._field("Password", show="*")

        make_button(self.card, "Sign in →", self.login, width=32).pack(
            fill="x", pady=(14, 0))
        self._divider()
        tk.Label(self.card, text="Don't have an account?",
                 bg=SURFACE, fg=TEXT_MUTED, font=FONT_SMALL).pack()
        make_button(self.card, "Create account", lambda: app.show(SignupPage),
                    style="ghost", width=32).pack(fill="x", pady=(6, 0))

    def login(self):
        username = self.username.get().strip()
        self.logger.info("Login attempt for user: %s", username)
        ok, msg = self.app.storage.login(username, self.password.get().strip())
        if ok:
            self.logger.info("Login successful for user: %s", username)
            self.app.set_user(username)
            self.app.show(MainPage)
        else:
            self.logger.warning("Login failed for user: %s — %s", username, msg)
            messagebox.showerror("Error", msg)


class SignupPage(_AuthPage):
    def __init__(self, parent, app):
        super().__init__(parent, "Create account")
        self.app = app
        self.logger = logging.getLogger("app.SignupPage")

        self.username = self._field("Username")
        self.gmail    = self._field("Gmail (@gmail.com)")
        self.password = self._field("Password", show="*")

        make_button(self.card, "Create account →", self.signup, width=32).pack(
            fill="x", pady=(14, 0))
        self._divider()
        make_button(self.card, "← Back to sign in", lambda: app.show(LoginPage),
                    style="ghost", width=32).pack(fill="x")

    def signup(self):
        username = self.username.get().strip()
        gmail    = self.gmail.get().strip()
        password = self.password.get().strip()
        self.logger.info("Signup attempt — user: %s, gmail: %s", username, gmail)
        if not gmail.lower().endswith("@gmail.com"):
            messagebox.showerror("Invalid Gmail", "Email must end with @gmail.com")
            return
        ok, msg = self.app.storage.signup(username, gmail, password)
        if ok:
            messagebox.showinfo("Success", msg)
            self.app.show(LoginPage)
        else:
            messagebox.showerror("Error", msg)


# ── Main / Dashboard ──────────────────────────────────────────────────────

class MainPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app

        # Sidebar
        sidebar = tk.Frame(self, bg=SURFACE, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="●", font=("Segoe UI", 24), fg=ACCENT,
                 bg=SURFACE).pack(pady=(32, 4))
        tk.Label(sidebar, text="DIGIKALA", font=("Segoe UI", 11, "bold"),
                 fg=TEXT, bg=SURFACE).pack()

        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=20, pady=24)

        def nav_btn(text, icon, command):
            f = tk.Frame(sidebar, bg=SURFACE, cursor="hand2")
            f.pack(fill="x", padx=12, pady=2)
            tk.Label(f, text=icon, bg=SURFACE, fg=TEXT_MUTED,
                     font=FONT_LABEL).pack(side="left", padx=(8, 6), pady=10)
            lbl = tk.Label(f, text=text, bg=SURFACE, fg=TEXT, font=FONT_LABEL)
            lbl.pack(side="left")

            def hover_on(e):
                f.config(bg=SURFACE2)
                lbl.config(bg=SURFACE2)

            def hover_off(e):
                f.config(bg=SURFACE)
                lbl.config(bg=SURFACE)

            for w in (f, lbl):
                w.bind("<Enter>", hover_on)
                w.bind("<Leave>", hover_off)
                w.bind("<Button-1>", lambda e: command())

        nav_btn("Search Products", "⌕", lambda: app.show(SearchPage))
        nav_btn("Account Settings", "⚙", lambda: app.show(EditAccountPage))

        # Main area
        main = tk.Frame(self, bg=BG)
        main.pack(side="left", fill="both", expand=True, padx=48, pady=48)

        tk.Label(main, text="Welcome back 👋", font=("Segoe UI", 26, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w")
        tk.Label(main, text="What would you like to do today?",
                 bg=BG, fg=TEXT_MUTED, font=FONT_LABEL).pack(anchor="w", pady=(4, 32))

        cards_row = tk.Frame(main, bg=BG)
        cards_row.pack(anchor="w")

        def big_card(parent, title, desc, icon, command):
            c = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER,
                          highlightthickness=1, padx=24, pady=20, cursor="hand2")
            c.pack(side="left", padx=(0, 16))
            tk.Label(c, text=icon, font=("Segoe UI", 28), bg=SURFACE, fg=ACCENT).pack(anchor="w")
            tk.Label(c, text=title, font=("Segoe UI", 12, "bold"),
                     bg=SURFACE, fg=TEXT).pack(anchor="w", pady=(8, 2))
            tk.Label(c, text=desc, font=FONT_SMALL, bg=SURFACE, fg=TEXT_MUTED,
                     wraplength=160, justify="left").pack(anchor="w")

            def hover_on(e):
                c.config(highlightbackground=ACCENT2)

            def hover_off(e):
                c.config(highlightbackground=BORDER)

            for w in c.winfo_children() + [c]:
                w.bind("<Enter>", hover_on)
                w.bind("<Leave>", hover_off)
                w.bind("<Button-1>", lambda e: command())

        big_card(cards_row, "Search Products",
                 "Browse and filter Digikala\nproducts in real time.", "⌕",
                 lambda: app.show(SearchPage))
        big_card(cards_row, "Account Settings",
                 "Update your username,\nemail, or password.", "⚙",
                 lambda: app.show(EditAccountPage))


# ── Search Page ───────────────────────────────────────────────────────────

class SearchPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app
        self.logger = logging.getLogger("app.SearchPage")
        self.current_query = ""
        self.selected_filters = {}

        # ── Top bar ──
        topbar = tk.Frame(self, bg=SURFACE, highlightbackground=BORDER,
                          highlightthickness=1)
        topbar.pack(fill="x", side="top")

        inner_top = tk.Frame(topbar, bg=SURFACE)
        inner_top.pack(fill="x", padx=16, pady=10)

        make_button(inner_top, "← Back", lambda: app.show(MainPage),
                    style="ghost").pack(side="left")

        tk.Label(inner_top, text="Search Products", font=("Segoe UI", 13, "bold"),
                 bg=SURFACE, fg=TEXT).pack(side="left", padx=16)

        # Search bar (right side of topbar)
        search_frame = tk.Frame(inner_top, bg=SURFACE)
        search_frame.pack(side="right")

        entry_wrap, self.search_entry = make_entry(search_frame)
        entry_wrap.pack(side="left", ipadx=80)

        make_button(search_frame, "Search", self.search).pack(side="left", padx=(6, 0))
        make_button(search_frame, "✕ Clear Filters", self.remove_filters,
                    style="ghost").pack(side="left", padx=(6, 0))

        # ── Body ──
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True)

        # Product list
        list_frame = tk.Frame(body, bg=BG)
        list_frame.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=12)

        list_scroll = tk.Scrollbar(list_frame, orient="vertical")
        list_scroll.pack(side="right", fill="y")

        self.products_list = tk.Listbox(
            list_frame,
            bg=SURFACE, fg=TEXT,
            font=FONT_LABEL,
            yscrollcommand=list_scroll.set,
            selectmode=tk.SINGLE,
            activestyle="none",
            selectbackground=ACCENT2,
            selectforeground=TEXT,
            borderwidth=0,
            highlightthickness=0,
            relief="flat",
        )
        self.products_list.pack(side="left", fill="both", expand=True)
        list_scroll.config(command=self.products_list.yview)

        # Filter panel
        self.filter_panel = tk.Frame(body, bg=SURFACE, width=300,
                                      highlightbackground=BORDER, highlightthickness=1)
        self.filter_panel.pack(side="right", fill="y", padx=12, pady=12)
        self.filter_panel.pack_propagate(False)

        tk.Label(self.filter_panel, text="Filters", font=("Segoe UI", 12, "bold"),
                 bg=SURFACE, fg=TEXT).pack(anchor="w", padx=14, pady=(14, 8))

        tk.Frame(self.filter_panel, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(0, 8))

        # Scrollable filter content
        self.canvas = tk.Canvas(self.filter_panel, bg=SURFACE, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.filter_panel, orient="vertical",
                                       command=self.canvas.yview)
        self.filter_frame = tk.Frame(self.canvas, bg=SURFACE)

        self.filter_frame.bind("<Configure>", lambda e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))

        self.canvas.create_window((0, 0), window=self.filter_frame, anchor="nw")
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

        # "SEARCHING" overlay — centered over the whole page, hidden by default
        self.searching_label = tk.Label(
            self, text="SEARCHING",
            font=("Segoe UI", 18, "bold"),
            bg=BG, fg=ACCENT
        )

    # ── Searching overlay ──

    def show_searching(self):
        self.searching_label.place(relx=0.5, rely=0.5, anchor="center")
        self.searching_label.lift()
        self.update_idletasks()

    def hide_searching(self):
        self.searching_label.place_forget()

    # ── Events ──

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
        self.logger.info("Search triggered: '%s'", query)
        self.current_query = query
        self.selected_filters.clear()
        self.refresh_results()

    def refresh_results(self):
        self.show_searching()
        try:
            self.logger.debug("Refreshing — query: '%s', filters: %s",
                              self.current_query, self.selected_filters)
            client = SiteClient(query=self.current_query,
                                additional_params=self.selected_filters)
            data = client.get_data()
            self.logger.info("Products found: %d", len(data.get("products", {})))
            self.render_products(data.get("products", {}))
            self.render_filters(data)
        except Exception as e:
            self.logger.error("Error refreshing results: %s", e, exc_info=True)
            messagebox.showerror("Error", str(e))
        finally:
            self.hide_searching()

    # ── Rendering ──

    def render_products(self, products):
        self.products_list.delete(0, tk.END)

        if not products:
            self.products_list.insert(tk.END, "  No products found.")
            self.products_list.itemconfig(tk.END, fg=TEXT_MUTED)
            return

        for i, (title, info) in enumerate(products.items(), start=1):
            product_id, price = info if isinstance(info, list) and len(info) == 2 else (None, None)

            self.products_list.insert(tk.END, f"  {i}.  {fix_persian(title)}")
            self.products_list.itemconfig(tk.END, fg=TEXT)

            if price:
                rial = fix_persian("تومان")
                self.products_list.insert(tk.END, f"       💰  {price:,} {rial}")
                self.products_list.itemconfig(tk.END, fg=GREEN)
            else:
                self.products_list.insert(tk.END, f"       {fix_persian('قیمت نامشخص')}")
                self.products_list.itemconfig(tk.END, fg=TEXT_MUTED)

            self.products_list.insert(tk.END, "  " + "─" * 72)
            self.products_list.itemconfig(tk.END, fg=BORDER)

    def clear_filters(self):
        for widget in self.filter_frame.winfo_children():
            widget.destroy()

    def render_filters(self, data):
        self.clear_filters()
        filters  = data.get("filters", {})
        options  = data.get("options", {})
        raw_json = data.get("_raw", {})  # only present if SiteClient exposes it

        # ── Colour palettes (sourced directly from raw json_data via SiteClient) ──
        try:
            client_ref = SiteClient.__new__(SiteClient)
            # Re-use the already-fetched data that was used to build `data`
            # We need the raw response, so we piggyback on the last client call.
            # Because SiteClient stores json_data, we reconstruct from filters route.
            pass
        except Exception:
            pass

        for filter_index, filter_data in filters.items():
            filter_name  = filter_data["name"]
            filter_title = filter_data["title"]
            filter_type  = filter_data["type"]

            self._filter_section_header(filter_title)

            if filter_type == "checkbox" and options.get(filter_index):
                for option in options[filter_index][:20]:
                    option_title = option.get("title_fa", "Unknown")
                    option_id    = option.get("id")
                    self._filter_chip(
                        fix_persian(option_title),
                        lambda fn=filter_name, oid=option_id: self.apply_checkbox_filter(fn, oid)
                    )

            elif filter_type == "switch":
                self._filter_chip(
                    "Enable",
                    lambda fn=filter_name: self.apply_switch_filter(fn),
                    highlight=True
                )

            elif filter_type == "slider":
                self._render_slider_filter(filter_name, filter_data)

            elif filter_type == "nested_list":
                for item in filter_data.get("items", [])[:20]:
                    item_title = item.get("title_fa") or item.get("title", "")
                    item_id    = item.get("id")
                    if item_title and item_id:
                        self._filter_chip(
                            fix_persian(item_title),
                            lambda fn=filter_name, oid=item_id: self.apply_checkbox_filter(fn, oid)
                        )

        # ── Color palettes ──
        self._render_color_palettes(data)

    def _render_color_palettes(self, data):
        color_options = data.get("color_palettes", [])
        if not color_options:
            return

        self.logger.debug("Rendering %d color palette options", len(color_options))
        self._filter_section_header("رنگ")

        HEX_KEYS = ("hex_color", "hex", "color", "background_color", "code")

        row = None
        rendered = 0
        for idx, option in enumerate(color_options):
            option_id = option.get("id")
            if not option_id:
                continue

            hex_color = ""
            for key in HEX_KEYS:
                val = option.get(key, "")
                if val and isinstance(val, str) and val.strip():
                    hex_color = val.strip()
                    if not hex_color.startswith("#"):
                        hex_color = "#" + hex_color
                    break

            title_fa = option.get("title_fa", "") or option.get("title", "") or ""

            self.logger.debug(
                "Color option #%d — id: %s, hex: %s, title: %s, all_keys: %s",
                idx, option_id, hex_color, title_fa, list(option.keys())
            )

            if rendered % 2 == 0:
                row = tk.Frame(self.filter_frame, bg=SURFACE)
                row.pack(fill="x", padx=10, pady=2)

            swatch_frame = tk.Frame(row, bg=SURFACE, cursor="hand2")
            swatch_frame.pack(side="left", padx=4)

            circle = tk.Canvas(swatch_frame, width=22, height=22, bg=SURFACE,
                                highlightthickness=0)
            circle.pack(side="left")

            draw_color = hex_color if hex_color else "#888888"
            try:
                circle.create_oval(2, 2, 20, 20, fill=draw_color, outline=BORDER)
            except tk.TclError:
                draw_color = "#888888"
                circle.create_oval(2, 2, 20, 20, fill=draw_color, outline=BORDER)

            display_text = fix_persian(title_fa) if title_fa else str(option_id)
            label = tk.Label(swatch_frame, text=display_text,
                             bg=SURFACE, fg=TEXT_MUTED, font=FONT_SMALL,
                             cursor="hand2", width=9, anchor="w")
            label.pack(side="left", padx=(2, 6))

            def _apply(oid=option_id):
                self.logger.info("Color palette selected — id: %s", oid)
                self.selected_filters.update(SiteClient.unknown("color_palettes", oid))
                self.refresh_results()

            circle.bind("<Button-1>", lambda e, fn=_apply: fn())
            label.bind("<Button-1>", lambda e, fn=_apply: fn())

            final_color = draw_color

            def _hover_on(e, c=circle, hx=final_color):
                c.delete("all")
                c.create_oval(1, 1, 21, 21, fill=hx, outline=ACCENT2, width=2)

            def _hover_off(e, c=circle, hx=final_color):
                c.delete("all")
                c.create_oval(2, 2, 20, 20, fill=hx, outline=BORDER)

            circle.bind("<Enter>", _hover_on)
            circle.bind("<Leave>", _hover_off)
            label.bind("<Enter>", _hover_on)
            label.bind("<Leave>", _hover_off)

            rendered += 1

    # ── Filter helpers ──

    def _filter_section_header(self, title_text):
        tk.Frame(self.filter_frame, bg=BORDER, height=1).pack(
            fill="x", padx=10, pady=(12, 6))
        tk.Label(self.filter_frame, text=fix_persian(title_text),
                 bg=SURFACE, fg=TEXT, font=FONT_FILTER).pack(
            anchor="w", padx=12, pady=(0, 4))

    def _filter_chip(self, text, command, highlight=False):
        chip = tk.Button(
            self.filter_frame,
            text=text,
            bg=SURFACE2 if not highlight else ACCENT2,
            fg=TEXT if not highlight else TEXT,
            relief="flat", cursor="hand2",
            font=FONT_SMALL, anchor="w",
            padx=10, pady=4,
            activebackground=ACCENT2, activeforeground=TEXT,
            command=command
        )
        chip.pack(fill="x", padx=10, pady=1)

        def on_enter(e):
            chip.config(bg=ACCENT2, fg=TEXT)

        def on_leave(e):
            chip.config(bg=SURFACE2 if not highlight else ACCENT2, fg=TEXT)

        chip.bind("<Enter>", on_enter)
        chip.bind("<Leave>", on_leave)

    def _render_slider_filter(self, filter_name, filter_data):
        min_val = filter_data.get("min", 0)
        max_val = filter_data.get("max", 0)

        row = tk.Frame(self.filter_frame, bg=SURFACE)
        row.pack(fill="x", padx=10, pady=4)

        tk.Label(row, text=fix_persian("از:"), bg=SURFACE, fg=TEXT_MUTED,
                 font=FONT_SMALL, width=3).pack(side="left")

        min_wrap, min_entry = make_entry(row)
        min_entry.insert(0, str(min_val))
        min_wrap.pack(side="left", padx=2)

        tk.Label(row, text=fix_persian("تا:"), bg=SURFACE, fg=TEXT_MUTED,
                 font=FONT_SMALL, width=3).pack(side="left")

        max_wrap, max_entry = make_entry(row)
        max_entry.insert(0, str(max_val))
        max_wrap.pack(side="left", padx=2)

        apply_btn = tk.Button(
            self.filter_frame,
            text=fix_persian("اعمال"),
            bg=ACCENT2, fg=TEXT, relief="flat", cursor="hand2",
            font=FONT_SMALL, padx=10, pady=3,
            command=lambda fn=filter_name, mn=min_entry, mx=max_entry: (
                self.apply_slider_filter(fn, mn.get(), mx.get())
            )
        )
        apply_btn.pack(anchor="w", padx=10, pady=2)

    # ── Filter actions ──

    def apply_checkbox_filter(self, filter_name, option_id):
        self.logger.info("Checkbox filter — %s: %s", filter_name, option_id)
        self.selected_filters.update(SiteClient.unknown(filter_name, option_id))
        self.refresh_results()

    def apply_switch_filter(self, filter_name):
        self.logger.info("Switch filter — %s", filter_name)
        self.selected_filters[filter_name] = 1
        self.refresh_results()

    def apply_slider_filter(self, filter_name, min_val, max_val):
        try:
            self.selected_filters[f"{filter_name}[min]"] = int(min_val)
            self.selected_filters[f"{filter_name}[max]"] = int(max_val)
            self.logger.info("Slider filter — %s: %s–%s", filter_name, min_val, max_val)
            self.refresh_results()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for the range.")

    def remove_filters(self):
        self.logger.info("Removing all filters.")
        self.selected_filters.clear()
        if self.current_query:
            self.refresh_results()


# ── Edit Account Page ─────────────────────────────────────────────────────

class EditAccountPage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app
        self.logger = logging.getLogger("app.EditAccountPage")

        col = tk.Frame(self, bg=BG)
        col.place(relx=0.5, rely=0.5, anchor="center")

        # Header
        header = tk.Frame(col, bg=BG)
        header.pack(fill="x", pady=(0, 20))
        tk.Label(header, text="Account Settings", font=FONT_TITLE,
                 bg=BG, fg=TEXT).pack(side="left")

        # Card
        card = tk.Frame(col, bg=SURFACE, highlightbackground=BORDER,
                         highlightthickness=1, padx=36, pady=28)
        card.pack()

        def field(label, show=""):
            tk.Label(card, text=label, bg=SURFACE, fg=TEXT_MUTED,
                     font=FONT_SMALL).pack(anchor="w", pady=(10, 2))
            wrap, entry = make_entry(card, show=show)
            wrap.pack(fill="x")
            return entry

        self.username = field("Username")
        self.gmail    = field("Gmail")
        self.password = field("New Password", show="*")

        tk.Frame(card, bg=BORDER, height=1).pack(fill="x", pady=16)

        make_button(card, "Save changes", self.update, width=36).pack(fill="x")
        make_button(card, "← Back", lambda: app.show(MainPage),
                    style="ghost", width=36).pack(fill="x", pady=(6, 0))
        make_button(card, "Sign out", self.logout,
                    style="muted", width=36).pack(fill="x", pady=(6, 0))
        make_button(card, "Delete account", self.delete,
                    style="danger", width=36).pack(fill="x", pady=(6, 0))

    def refresh_user_data(self):
        self.username.delete(0, tk.END)
        self.gmail.delete(0, tk.END)
        self.password.delete(0, tk.END)
        if not self.app.current_user:
            return
        data = self.app.storage._read()
        user_data = data["users"].get(self.app.current_user, {})
        self.username.insert(0, self.app.current_user)
        self.gmail.insert(0, user_data.get("gmail", ""))

    def update(self):
        username = self.username.get().strip()
        gmail    = self.gmail.get().strip()
        password = self.password.get().strip()
        if not gmail.lower().endswith("@gmail.com"):
            messagebox.showerror("Error", "Invalid Gmail")
            return
        current_data = self.app.storage._read()
        old_password = current_data["users"][self.app.current_user]["password"]
        final_password = password if password else old_password
        ok, msg = self.app.storage.update_account(
            self.app.current_user, username, gmail, final_password)
        if ok:
            self.app.current_user = username
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", msg)

    def logout(self):
        self.logger.info("User '%s' logged out.", self.app.current_user)
        self.app.current_user = None
        self.app.show(LoginPage)

    def delete(self):
        self.app.storage.delete_account(self.app.current_user)
        self.app.current_user = None
        self.app.show(LoginPage)


# ── SiteClient patch: expose color_palettes in get_data ──────────────────

_original_get_data = SiteClient.get_data

def _patched_get_data(self):
    result = _original_get_data(self)
    try:
        color_options = (
            self.json_data["data"]["widgets"][0]["data"]
            ["filters"]["color_palettes"]["options"]
        )
        # Log raw keys of first option so we can confirm hex field name
        if color_options:
            logger.debug("color_palettes first option keys: %s", list(color_options[0].keys()))
            logger.debug("color_palettes first option: %s", color_options[0])

        # Accept any option dict that has an id — don't filter on hex presence
        cleaned = [opt for opt in color_options if isinstance(opt, dict) and opt.get("id")]
        result["color_palettes"] = cleaned
        logger.info("color_palettes — found %d colour options.", len(cleaned))
    except (KeyError, TypeError, IndexError) as e:
        result["color_palettes"] = []
        logger.debug("color_palettes not in API response: %s", e)
    return result

SiteClient.get_data = _patched_get_data


if __name__ == "__main__":
    logger.info("Starting Digikala Crawler application.")
    app = App()
    app.mainloop()
    logger.info("Application closed.")