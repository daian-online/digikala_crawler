from itertools import product

import requests
from fake_useragent import UserAgent

class SiteClient:
    def __init__(self, base_url: str="https://api.digikala.com/v1/search/?", page: int=1, query: str=""):
        self.base_url = base_url
        self.page = page
        self.url = base_url + f"page={page}" + "&" + query
        self.ua = UserAgent()
        self.user_agent = self.ua.random

    def call_api(self) -> dict | None:
        try:
            headers = {"User-Agent" : self.user_agent}
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"API call failed: {e}")
            return None
        api_content = response.json()

        return api_content

    def find_products(self):
        json = self.call_api()
        data = json["data"]["products"]
        products = dict()

        for index, value in enumerate(data):
            products[index] = value

        return products