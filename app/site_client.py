import requests
from fake_useragent import UserAgent

from config_loader import ConfigLoader


class SiteClient:
    """
    A client for interacting with the Digikala API.

    Handles sending search requests to the API and parsing the response
    to extract products, filters, and filter options.

    Attributes:
        page (int): The page number to request.
        columns_per_page (int): Number of columns per page (fixed at 1).
        query (str): The search query string.
        user_agent (str): A randomly generated User-Agent header value.
        additional_params (dict): Optional extra query parameters to include in the API request.
        config (dict): Configuration loaded from ../config/config.yml.
        json_data (dict): The raw JSON response from the API.

    Example:
        client = SiteClient(query="laptop", page=1)
        data = client.get_data()
    """

    def __init__(
            self,
            query: str = "",
            page: int = 1,
            additional_params: dict = None
    ):
        """
        Initialize the SiteClient and immediately call the API.

        Args:
            query (str): The search keyword to query. Defaults to empty string.
            page (int): The page number of results to fetch. Defaults to 1.
            additional_params (dict): Optional additional query parameters
                to merge into the API request (e.g. filter selections).
        """
        self.page = page
        self.columns_per_page = 1
        self.query = query
        self.user_agent = UserAgent().random
        self.additional_params = additional_params
        self.config = ConfigLoader("../config/config.yml").load()
        self.json_data = self.call_api()

    def call_api(self):
        """
        Send a GET request to the Digikala API and return the JSON response.

        Builds query parameters from the instance attributes and merges any
        additional_params if provided. The API URL is read from the config file.

        Returns:
            dict: Parsed JSON response from the API.

        Raises:
            requests.HTTPError: If the API returns a non-2xx status code.
        """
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
        """
        Extract products from the API response.

        Iterates over the widgets in the response and collects entries that
        have a type of "product" or contain an "id" field. Maps each product's
        Persian title to its ID.

        Returns:
            dict: A dictionary mapping product Persian title (str) to product ID.
                  Returns an empty dict if no data is available or parsing fails.

        Example:
            {"Samsung Galaxy S21": 12345, "Apple iPhone 13": 67890}
        """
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
        """
        Extract filter metadata (name, title, type) from the API response.

        Iterates over the filters in the response and builds a numbered dictionary
        of filter entries. Slider filters also include min/max values, and
        nested_list filters include their items.

        Returns:
            dict: A numbered dictionary where each key is a string index and each
                  value is a dict with keys: "name", "title", "type", and optionally
                  "min"/"max" (for sliders) or "items" (for nested lists).
                  Returns an empty dict if no data is available or parsing fails.

        Example:
            {
                "0": {"name": "brand", "title": "برند", "type": "nested_list", "items": [...]},
                "1": {"name": "price", "title": "قیمت", "type": "slider", "min": 0, "max": 5000000}
            }
        """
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
        """
        Extract selectable filter options from the API response.

        Iterates over the filters and collects option lists for filters that
        have options. Only includes options that are dicts containing a
        "title_fa" field. The result is indexed by the filter's position.

        Returns:
            dict: A numbered dictionary where each key is a string index and each
                  value is a list of option dicts (each containing at least "title_fa").
                  Returns an empty dict if no data is available or parsing fails.

        Example:
            {
                "0": [{"id": "abc", "title_fa": "سامسونگ"}, ...],
                "2": [{"id": "xyz", "title_fa": "اپل"}, ...]
            }
        """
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
        """
        Aggregate all parsed data into a single dictionary.

        Calls find_products(), find_filters_title_id_type(), and
        find_filters_option() and combines their results.

        Returns:
            dict: A dictionary with three keys:
                - "filters": filter metadata from find_filters_title_id_type()
                - "options": filter options from find_filters_option()
                - "products": products from find_products()
        """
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
        """
        Build an additional_params dict for a filter selection.

        Formats the filter title and option ID into the parameter structure
        expected by the Digikala API for applying a filter.

        Args:
            filter_title (str): The filter's name/key (e.g. "brand").
            option_id (str | int): The ID of the selected option.

        Returns:
            dict: A dict with a single entry formatted as {"filter_title[0]": option_id}.

        Example:
            SiteClient.unknown("brand", "samsung") -> {"brand[0]": "samsung"}
        """
        additional_params = {
            f"{filter_title}[0]": option_id
        }
        return additional_params


if __name__ == "__main__":
    query = "پی اس فایو"
    site_client = SiteClient(query=query, page=1)
    data = site_client.get_data()

    filter_title = data["filters"]["0"]["name"]
    option_id = data["options"]["0"][3]["id"]

    additional_param = site_client.unknown(filter_title, option_id)
    site_client = SiteClient(query=query, page=1, additional_params=additional_param)
    data = site_client.get_data()

