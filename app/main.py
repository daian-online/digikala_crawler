import tkinter as tk
from login import LoginSignupApp

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSignupApp(root=root)
    root.mainloop()