from playwright.async_api import async_playwright

class SiteClient:
    def __init__(self, base_url: str="https://www.digikala.com/", query: str=""):
        self.base_url = base_url
        self.query = base_url + "search/?q=" + query

