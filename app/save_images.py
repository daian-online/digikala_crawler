import os
import json
import base64
import logging

from config_loader import ConfigLoader
from services import get_data as fetch_data

config = ConfigLoader("../config/config.yml").load()
logger = logging.getLogger(config["log"]["log_file"])


class SaveImages:
    """
    A tiny JSON-backed key/value store mapping product title -> base64-encoded
    image bytes, so a product's image only needs to be downloaded once.
    """

    def __init__(self, data_file: str = ""):
        self.data_file = data_file or config["data"]["images_data"]
        if not os.path.exists(self.data_file):
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump({}, f)

    def _read(self):
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    @staticmethod
    def _unpack(info):
        """
        Products come as [product_id, price] or [product_id, price, image_url].
        Returns (product_id, price, image_url), defaulting missing values to None.
        """
        if isinstance(info, list):
            if len(info) == 3:
                return info[0], info[1], info[2]
            if len(info) == 2:
                return info[0], info[1], None
        return None, None, None

    def fetch(self, title: str):
        """Return cached base64 string for `title`, or None if not cached."""
        return self._read().get(title)

    def save_images(self, query: str = "", additional_params: dict | None = None):
        """
        Fetch products for `query`, and for any product not already in the
        cache, download its image and store the base64-encoded bytes.
        """
        products = fetch_data(query=query, additional_params=additional_params).get("products", {})
        data = self._read()
        new_count = 0

        for title, info in products.items():
            if title in data:
                continue

            product_id, product_price, image_url = self._unpack(info)
            if not image_url:
                continue

            try:
                import requests
                response = requests.get(image_url, timeout=10)
                response.raise_for_status()
                data[title] = base64.b64encode(response.content).decode("utf-8")
                new_count += 1
            except Exception as e:
                logger.warning("Failed to load product image %s: %s", image_url, e)

        self._write(data)
        logger.info("save_images — added %d new images (total: %d).", new_count, len(data))