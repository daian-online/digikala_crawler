import requests
from fake_useragent import UserAgent

from config_loader import ConfigLoader

class SiteClient:
    def __init__(
            self,
            query: str = "",
            page: int = 1,
            additional_params: dict = None
    ):
        self.page = page
        self.columns_per_page = 1
        self.query = query
        self.ua = UserAgent()
        self.user_agent = self.ua.random
        self.additional_params = additional_params
        self.config = ConfigLoader("../config/config.yml").load()
        self.json_data = self.call_api()

    def call_api(self):
        params = {
            "columns_per_page": self.columns_per_page,
            "page": self.page,
            "q": self.query
        }

        if self.additional_params:
            params.update(self.additional_params)
            params["q"] = self.query

        headers = {
            "User-Agent": self.user_agent,
            "Accept": "application/json",
            "Accept-Language": "fa-IR,fa;q=0.9"
        }

        api_url = self.config["digikala_api"]["api_url"]
        response = requests.get(
            api_url,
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
                if product.get("type") == "product" or "id" in product.get("data", {}):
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

            for key, value in data.items():
                name = key
                title = value.get("title")
                type = value.get("type")
                if title:
                    entry = {
                        "name": name,
                        "title": title,
                        "type": type
                    }
                    if type == "slider":
                        entry["min"] = value.get("min", 0)
                        entry["max"] = value.get("max", 0)
                    if type == "nested_list":
                        entry["items"] = value.get("items", [])
                    filters.update({str(filters_count): entry})
                    filters_count += 1
            return filters
        except (KeyError, TypeError) as e:
            print(f"Error parsing filter: {e}")
            return {}

    def find_filters_option(self) -> dict:
        if not self.json_data:
            return {}

        try:
            data = self.json_data["data"]["widgets"][0]["data"]["filters"]
            filters_option = dict()
            filters_count = 0

            for key, value in data.items():
                option = value.get("options")

                if option and isinstance(option, list):
                    cleaned_options = []
                    for opt in option:
                        if isinstance(opt, dict) and opt.get("title_fa") is not None:
                            cleaned_options.append(opt)

                    if cleaned_options:
                        filters_option.update({str(filters_count): cleaned_options})

                filters_count += 1

            return filters_option

        except (KeyError, TypeError) as e:
            print(f"Error parsing filter options: {e}")
            return {}

    def get_data(self):
        products = self.find_products()
        filters_info = self.find_filters_title_id_type()
        filters_options = self.find_filters_option()

        data = {
            "filters": filters_info,
            "options": filters_options,
            "products": products
        }

        return data

    @classmethod
    def unknown(cls, filter_title, option_id):
        additional_params = {
            f"{filter_title}[0]": option_id
        }
        return additional_params


if __name__ == "__main__":
    query = "پی اس فایو"
    site_client = SiteClient(query=query, page=1)
    data = site_client.get_data()

    try:
        filter_title = data["filters"]["0"]["name"]
        option_id = data["options"]["0"][3]["id"]

        additional_param = site_client.unknown(filter_title, option_id)
        site_client = SiteClient(query=query, page=1, additional_params=additional_param)
        data = site_client.get_data()

        import json

        print(json.dumps(data, ensure_ascii=False, indent=2))
    except KeyError:
        import json

        print(json.dumps(data, ensure_ascii=False, indent=2))