from django.core.cache import cache
from .models import Product, Category

CACHE_TIMEOUT = 60 * 15  # 15 минут


def get_products_by_category(category_id):
    cache_key = f'category_{category_id}_products'
    products = cache.get(cache_key)

    if products is None:
        try:
            category = Category.objects.get(id=category_id)
            products = list(Product.objects.filter(category=category))
            cache.set(cache_key, products, CACHE_TIMEOUT)
        except Category.DoesNotExist:
            return []

    return products
