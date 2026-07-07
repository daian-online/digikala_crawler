import logging
import os

import requests
from fake_useragent import UserAgent

from config_loader import ConfigLoader

config = ConfigLoader("../config/config.yml").load()

os.makedirs(config["log"]["log_folder"], exist_ok=True)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(config["log"]["log_file"], encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(config["log"]["log_file"])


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
            additional_params:
            dict = None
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
        logger.debug(
            "SiteClient initialized — query: '%s', page: %d, additional_params: %s",
            query, page, additional_params
        )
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
            "Accept": "application/json, text/plain, */*",
            "Accept-Encoding": "gzip, deflate, br, zstd",
            "Accept-Language": "en-US,en;q=0.9",
            "Alt-Used": "api.digikala.com",
            "Connection": "keep-alive",
            "Cookie": "_sp_id.13cb=8ecbefb7-fe05-44ee-b5b9-06cf85bb16f4.1781603252.13.1783251644.1783155141.abdfc281-9e03-4042-a791-f78aa5c52438.a7c82b8d-d4d7-4aed-aa82-f64c62bb5958.93d417e7-aa7d-45fd-96f3-db17d592267d.1783250921748.34; ab_test_experiments=%5B%22229ea1a233356b114984cf9fa2ecd3ff%22%2C%224905b18f64695e6dbfd739d20a4ae2c0%22%2C%22f0fd80107233fa604679779d7e121710%22%2C%2237136fdc21e0b782211ccac8c2d7be63%22%5D; tracker_glob_new=fLfrNNt; _ga_QQKVTD5TG8=GS2.1.s1783250927$o15$g1$t1783251641$j60$l0$h0; _ga=GA1.1.2109261605…4736369cf9c545bb9445979edacba05023f8169f2ac72e609f5d81ee500058f8c642b947; TS01b6ea4d=0181654207ed22910e2b2102d376cece69840d29c2db2fa3d9ba085d2728b694c46080719013d0f72ce5f0bbe1bd77b90b99d7e723ec5ef3d8e57b413dbbb48608076016f8b746602bc2cf8f745cd60db39463757fa1b5078989716a34bd9c21ad540817874ffe082466b852f3301a3738506b6c89; TS01c77ebf=01023105914e9ffe01aee637f60b6daf8fefb0a6d72cc943d89235e4896a57d2ffb832725841aae41cd8b1b3041b27888dbdec0a2c143beeafa43e4719ee06163c3a3b760c; tracker_session=4JP8fHo; _sp_ses.13cb=*",
            "Host": "api.digikala.com",
            "Origin": "https://www.digikala.com",
            "Referer": "https://www.digikala.com/",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-site",
            "TE": "trailers",
            "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:152.0) Gecko/20100101 Firefox/152.0",
            "X-Web-Client": "desktop",
            "X-Web-Client-Id": "web",
            "X-Web-Optimize-Response": "1",
        }
        headers["Cookie"] = headers["Cookie"].replace("…", "")
        api_url = self.config["digikala_api"]["api_url"]
        logger.info("Calling API — url: %s, params: %s", api_url, params)

        response = requests.get(
            url=api_url,
            params=params,
            headers=headers,
            timeout=30
        )
        response.raise_for_status()

        if not response.json():
            logger.info("API response received there is no response: %d", response.json())
            return None

        logger.info("API response received — status: %d", response.status_code)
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
            logger.warning("find_products called but json_data is empty.")
            return {}

        try:
            data = self.json_data["data"]["widgets"][0]["data"]["widgets"]
            products = {}

            for product in data:
                if product.get("type") == "product" or "id" in product.get("data", {}):
                    product_id = product["data"].get("id")
                    title_fa = product["data"].get("title_fa")
                    product_price = product["data"]["default_variant"]["price"]["selling_price"] // 10
                    if title_fa and product_id and product_price:
                        products.update({title_fa: [product_id, product_price]})

            logger.info("find_products — found %d products.", len(products))
            return products
        except (KeyError, TypeError) as e:
            logger.error("Error parsing products: %s", e, exc_info=True)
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
            logger.warning("find_filters_title_id_type called but json_data is empty.")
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

            logger.info("find_filters_title_id_type — found %d filters.", filters_count)
            return filters
        except (KeyError, TypeError) as e:
            logger.error("Error parsing filters: %s", e, exc_info=True)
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
            logger.warning("find_filters_option called but json_data is empty.")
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

            logger.info("find_filters_option — found options for %d filters.", len(filters_option))
            return filters_option

        except (KeyError, TypeError) as e:
            logger.error("Error parsing filter options: %s", e, exc_info=True)
            return {}

    def find_products_image(self):
        if not self.json_data:
            logger.warning("find_products_image called but json_data is empty.")
            return {}

        products = self.json_data["data"]["widgets"][0]["data"]["widgets"]
        result = dict()
        
        for index, product in enumerate(products):
            image_url = product["data"]["images"]["main"]["url"][0]
            result.update({
                index: image_url
            })

        if result:
            return result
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
        logger.debug("get_data called — aggregating products, filters, and options.")
        products = self.find_products()
        filters_info = self.find_filters_title_id_type()
        filters_options = self.find_filters_option()

        data = {
            "filters": filters_info,
            "options": filters_options,
            "products": products
        }

        logger.info(
            "get_data complete — products: %d, filters: %d, option groups: %d",
            len(products), len(filters_info), len(filters_options)
        )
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
        logger.debug("Building filter param — filter_title: %s, option_id: %s", filter_title, option_id)
        additional_params = {
            f"{filter_title}[0]": option_id
        }
        return additional_params


if __name__ == "__main__":
    query = "ps5"
    logger.info("Running SiteClient as main — query: '%s'", query)

    site_client = SiteClient(query=query, page=1)
    data = site_client.get_data()

    filter_title = data["filters"]["0"]["name"]
    option_id = data["options"]["0"][3]["id"]
    logger.debug("Selected filter: '%s', option_id: %s", filter_title, option_id)

    additional_param = site_client.unknown(filter_title, option_id)
    site_client = SiteClient(query=query, page=1, additional_params=additional_param)
    data = site_client.get_data()
    logger.info("Final data fetched successfully.")