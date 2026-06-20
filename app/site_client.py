import requests
from fake_useragent import UserAgent

class SiteClient:
    def __init__(self, query: str = "", page: int = 1, api_url: str = "https://api.digikala.com/v3/search/?"):
        self.api_url = api_url
        self.page = page
        self.columns_per_page = 1
        self.query = query
        self.ua = UserAgent()
        self.user_agent = self.ua.random
        self.json_data = self.call_api()

    def call_api(self, additional_params=None):
        params = {
            "columns_per_page": self.columns_per_page,
            "page": self.page,
            "q": self.query
        }

        if additional_params:
            params.update(additional_params)

        headers = {
            "User-Agent": self.user_agent,
            "Accept": "application/json",
            "Accept-Language": "fa-IR,fa;q=0.9"
        }

        response = requests.get(
            self.api_url,
            params=params,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()
        return response.json()

    def find_products(self) -> dict:
        if not self.json_data:
            return {}

        try:
            data = self.json_data["data"]["widgets"][0]["data"]["widgets"]
            products = {}

            for product in data:
                product_id = product["data"].get("id")
                title_fa = product["data"].get("title_fa")
                if title_fa and product_id:
                    products.update({title_fa: product_id})
            return products
        except (KeyError, TypeError) as e:
            print(f"Error parsing products: {e}")
            return {}

    def find_filters_title_id_type(self) -> dict:
        if not self.json_data:
            return {}

        try:
            data = self.json_data["data"]["widgets"][0]["data"]["filters"]
            filters = dict()
            filters_count = 0

            for filter_item in data.values():
                title = filter_item.get("title")
                type = filter_item.get("type")
                if title:
                    filters.update({
                        filters_count: {
                            "title": title,
                            "type": type
                        }
                    })
                    filters_count += 1
            return filters
        except (KeyError, TypeError) as e:
            print(f"Error parsing filter: {e}")
            return {}

    def find_filters_option(self) -> dict:
        if not self.json_data:
            return {}

        try:
            data = self.json_data["data"]["filters"]
            filters_count = 0
            filter_options = dict()

            for filter_item in data.values():
                options = filter_item.get("options")
                if options:
                    filter_options.update({filters_count: options[0]})
                    filters_count += 1
                    if filters_count >= len(data.values):
                        break

            return filter_options
        except (KeyError, TypeError) as e:
            print(f"Error parsing filter options: {e}")
            return {}

    def get_data(self):
        products = self.find_products()
        filters_info = self.find_filters_title_id_type()
        filters_options = self.find_filters_option()

        data = {
            "products": products,
            "filters": {
                "title": filters_info["title"],
                "type": filters_info["type"],
                "options": filters_options,
            }
        }

        return data

    def unknown(self, filter_title, option_id):
        new_text = f"{filter_title}[0]={option_id}"
        return new_text

if __name__ == "__main__":
    query = "پی اس فایو"
    site_client = SiteClient(query=query, page=1)
    data = site_client.get_data()
    # new_data = site_client.unknown(data["products"][0], data["filters"])
    filter_title = "برند"
    option_id = 0
    new_text = site_client.unknown(filter_title, option_id)