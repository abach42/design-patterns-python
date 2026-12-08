from decimal import Decimal

from .data_processor import DataProcessor
from .product_data import ProductData


# uses the default of the transform hook: products are saved as fetched
class ProductProcessor(DataProcessor[ProductData]):
    def fetch_data(self) -> list[ProductData]:
        # simulates reading products from a database
        return [ProductData("Laptop", Decimal("999.00")), ProductData("Phone", Decimal("599.00"))]
