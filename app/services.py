import requests


def fetch_product(barcode):

    url = (
        f"https://world.openfoodfacts.org/api/v2/product/{barcode}"
    )

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    data = response.json()

    if data.get("status") != 1:
        return None

    product = data["product"]

    return {
        "name": product.get("product_name"),
        "barcode": barcode,
        "category": product.get("categories"),
        "description": product.get("generic_name")
    }