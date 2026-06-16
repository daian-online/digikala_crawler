import requests
from fake_useragent import UserAgent

class SiteClient:
    def __init__(self, query: str = "", page: int = 1, base_url: str = "https://api.digikala.com/v1/search/?"):
        self.base_url = base_url
        self.page = page
        self.query = query
        self.url = base_url + f"page={page}&q={query}"
        self.ua = UserAgent()
        self.user_agent = self.ua.random

    def call_api(self) -> dict | None:
        try:
            headers = {"User-Agent": self.user_agent}
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()
            api_content = response.json()

            # with open("../data/data.json", "w", encoding="utf-8") as f:
            #     json.dump(api_content, f, indent=4)

            return api_content
        except requests.exceptions.RequestException as e:
            print(f"API call failed: {e}")
            return None

    def find_products(self) -> dict:
        """Returns a dictionary of product names and their IDs"""
        json_data = self.call_api()

        if not json_data:
            return {}

        try:
            data = json_data["data"]["products"]
            products = {}

            for product in data:
                product_id = product.get("id")
                title_fa = product.get("title_fa")

                if title_fa and product_id:
                    products[title_fa] = product_id

            return products
        except (KeyError, TypeError) as e:
            print(f"Error parsing products: {e}")
            return {}

    def find_filters_title_and_id(self) -> dict:
        json_data = self.call_api()
        if not json_data:
            return {}

        data = json_data["data"]["filters"]
        filters = dict()
        filters_count = 0

        for filter in data.values():
            if filter["title"]:
                filter.update({filters_count: filter["title"]})

                filters_count += 1
        return filters