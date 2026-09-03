import logging
import os
from pathlib import Path

from site_client import SiteClient
from config_loader import ConfigLoader

config_path = Path(__file__).resolve().parent.parent / "config" / "config.yml"
config = ConfigLoader(str(config_path)).load()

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
def get_data(query: str = "", additional_params: dict = None) -> dict:
    """
    Aggregate all parsed data into a single dictionary.

    Creates a SiteClient for the given query/additional_params, then calls
    find_products(), find_filters_title_id_type(), and find_filters_option()
    and combines their results. Also extracts the "color_palettes" filter
    options (if present) into a top-level "color_palettes" key.

    Args:
        query (str): The search keyword to query. Defaults to empty string.
        additional_params (dict): Optional additional query parameters
            (e.g. filter selections) to merge into the API request.

    Returns:
        dict: A dictionary with four keys:
            - "filters": filter metadata from find_filters_title_id_type()
            - "options": filter options from find_filters_option()
            - "products": products from find_products()
            - "color_palettes": cleaned colour filter options (list), or [] if absent
    """

    site_client = SiteClient(query=query, additional_params=additional_params)
    logger.debug("get_data called — aggregating products, filters, and options.")
    products = site_client.find_products()
    filters_info = site_client.find_filters_title_id_type()
    filters_option = site_client.find_filters_option()

    data = {
        "filters": filters_info,
        "options": filters_option,
        "products": products
    }

    try:
        color_options = (
            site_client.json_data["data"]["widgets"][0]["data"]
            ["filters"]["color_palettes"]["options"]
        )
        cleaned = [opt for opt in color_options if isinstance(opt, dict) and opt.get("id")]
        data["color_palettes"] = cleaned
        logger.info("color_palettes — found %d colour options.", len(cleaned))
    except (KeyError, TypeError, IndexError) as e:
        data["color_palettes"] = []
        logger.debug("color_palettes not in API response: %s", e)

    logger.info(
        "get_data complete — products: %d, filters: %d, options groups: %d",
        len(products), len(filters_info), len(filters_option)
    )
    return data