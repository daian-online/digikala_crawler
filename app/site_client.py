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
        self.json_data = self.call_api()

    def call_api(self) -> dict | None:
        try:
            headers = {"User-Agent": self.user_agent}
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API call failed: {e}")
            return None

    def find_products(self) -> dict:
        if not self.json_data:
            return {}

        try:
            data = self.json_data["data"]["products"]
            products = {}
            for product in data:
                product_id = product.get("id")
                title_fa = product.get("title_fa")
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
            data = self.json_data["data"]["filters"]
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
                    filter_options.update({filters_count: options})
                    filters_count += 1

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
if __name__ == "__main__":
    site_client = SiteClient()

    filters_name_and_id = site_client.find_filters_title_and_id()
    filter_options = site_client.find_filters_option()
    filters = dict()

    for name, options in zip(filters_name_and_id.values(), filter_options.values()):
        filters.update({name: options})

    print(filters)