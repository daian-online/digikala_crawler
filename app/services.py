import logging
import os

from site_client import SiteClient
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
def get_data() -> dict:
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

    site_client = SiteClient()
    logger.debug("get_data called — aggregating products, filters, and options.")
    products = site_client.find_products()
    filters_info = site_client.find_filters_title_id_type()
    filters_option = site_client.find_filters_option()

    data = {
        "filters": filters_info,
        "options": filters_option,
        "products": products
    }

    logger.info(
        "get_data complete — products: %d, filters: %d, options groups: %d",
        len(products), len(filters_info), len(filters_option)
    )
    return data
