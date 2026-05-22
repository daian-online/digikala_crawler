import tkinter as tk

from site_client import SiteClient
from frontend import LoginSignupApp

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSignupApp(root=root)
    root.mainloop()


