import tkinter as tk

from site_client import SiteClient
from login import LoginSignupApp

if __name__ == "__main__":
    # root = tk.Tk()
    # app = LoginSignupApp(root=root)
    # root.mainloop()

    site = SiteClient(query="اسپیکر")
    products = site.find_products()
    print(products)