from designpatterns.geometry import Point

from .circle_product import CircleProduct
from .creator import Creator
from .product import Product


class CircleCreator(Creator):
    RADIUS = 20

    def create_product(self, position: Point) -> Product:
        return CircleProduct(position, self.RADIUS)
