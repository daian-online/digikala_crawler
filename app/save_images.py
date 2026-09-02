import os
import json
import base64
import logging
from pathlib import Path

import requests

from config_loader import ConfigLoader
from services import get_data as fetch_data

config_path = Path(__file__).resolve().parent.parent / "config" / "config.yml"
config = ConfigLoader(str(config_path)).load()
logger = logging.getLogger(config["log"]["log_file"])

_session = requests.Session()
_session.headers.update({"User-Agent": "Mozilla/5.0"})


class SaveImages:
    """
    A tiny JSON-backed key/value store mapping product title -> base64-encoded
    image bytes, so a product's image only needs to be downloaded once.

    The on-disk JSON is loaded ONCE into memory on construction. All reads
    (fetch) hit the in-memory dict instead of re-reading/reparsing the file
    from disk, which previously made every single thumbnail lookup an O(file
    size) disk read.
    """

    def __init__(self, data_file: str = ""):
        self.data_file = data_file or config["data"]["images_data"]

        if not os.path.exists(self.data_file):
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump({}, f)

        with open(self.data_file, "r", encoding="utf-8") as f:
            self._cache = json.load(f)

    def _write(self, data):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
    @staticmethod
    def _unpack(info):
        """
        Normalize a product entry into a consistent 3-tuple, regardless of
        which optional fields were included when it was created.

        Steps:
            1. Check that info is a list (any other type is treated as
            malformed input, not a partial product).
            2. If it has 3 elements, treat them as
            (product_id, price, image_url).
            3. If it has 2 elements, treat them as (product_id, price) and
            default image_url to None.
            4. Any other length (0, 1, 4+) or non-list input is treated as
            invalid and returns an all-None tuple rather than raising.

        Args:
            info (list): Raw product entry, expected to be either
                [product_id, price] or [product_id, price, image_url].
                No type checking is done on the individual elements.

        Returns:
            tuple[Any, Any, Any]: (product_id, price, image_url). If info
                doesn't match either expected shape, returns (None, None, None)
                instead of raising, so callers can rely on always getting a
                3-tuple back.

        Notes:
            Silently swallows malformed input rather than raising — callers
            that need to distinguish "no image" from "invalid entry" should
            validate info before calling this, since both currently produce
            a None in the corresponding slot.
        """
        if isinstance(info, list):
            if len(info) == 3:
                return info[0], info[1], info[2]
            if len(info) == 2:
                return info[0], info[1], None
        return None, None, None

    def fetch(self, title: str):
        """
        Return the cached base64-encoded image string for a given product
        title, if one exists.

        Args:
            title (str): Product title to look up — must match the key used
                when the image was cached in save_images (i.e. the exact
                product dict key, not product_id).

        Returns:
            str | None: The base64-encoded image string if `title` is in
                the cache, otherwise None.

        Notes:
            Served straight from the in-memory cache — no disk I/O, and no
            fallback fetch if the title isn't cached. Callers needing a
            guaranteed image should call save_images first to populate the
            cache, then fetch.
        """
        return self._cache.get(title)

    def save_images(self, query: str = "", additional_params: dict | None = None,
                    products: dict | None = None):
        """
        For any product not already in the cache, download its image and
        store the base64-encoded bytes.

        Steps:
            1. Get the products dict — either use what the caller passed in,
            or fetch it fresh via query/additional_params if not supplied.
            2. Skip any product whose title is already a key in the cache.
            3. Unpack each remaining product's (id, price, image_url); skip
            it if there's no image_url.
            4. Download the image, base64-encode it, and store it in the
            cache keyed by product title.
            5. If any new images were added, persist the updated cache to
            disk.

        Args:
            query (str): Search query used to fetch products. Ignored if
                `products` is supplied.
            additional_params (dict | None): Extra params passed to the
                fetch call. Ignored if `products` is supplied.
            products (dict | None): A products dict already fetched by the
                caller (e.g. the same call SearchPage just made via
                get_data()). Passing this in avoids making a second,
                redundant API request for data the caller already has.
                Expected shape: {title: [product_id, price] or
                [product_id, price, image_url]}.

        Returns:
            None. Mutates self._cache in place and writes it to disk if
            anything new was added.

        Logs:
            WARNING: for each individual image download that fails
                (request error or bad status); that product is skipped,
                not retried, and the loop continues.
            INFO: once at the end, with the count of newly added images
                and the total cache size.

        Notes:
            - Caching is keyed by product *title*, not product_id — if two
            different products share a title, the second will be treated
            as a cache hit and its image will never be fetched.
            - Products are cached permanently once added; there's no
            invalidation if the image at image_url changes later.
            - Uses a shared module-level `_session` for connection reuse
            across calls.
        """
        
        if products is None:
            products = fetch_data(query=query, additional_params=additional_params).get("products", {})

        new_count = 0
        for title, info in products.items():
            if title in self._cache:
                continue

            product_id, product_price, image_url = self._unpack(info)
            if not image_url:
                continue

            try:
                response = _session.get(image_url, timeout=10)
                response.raise_for_status()
                self._cache[title] = base64.b64encode(response.content).decode("utf-8")
                new_count += 1
            except Exception as e:
                logger.warning("Failed to load product image %s: %s", image_url, e)

        if new_count:
            self._write(self._cache)

        logger.info("save_images — added %d new images (total: %d).", new_count, len(self._cache))