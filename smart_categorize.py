import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

# Electronics keywords (case-insensitive)
electronics_keywords = [
    'iphone', 'samsung', 'phone', 'telefon', 'laptop', 'bilgisayar', 'tablet',
    'ipad', 'macbook', 'airpods', 'watch', 'saat', 'tv', 'monitor', 'ekran',
    'kulaklık', 'headphone', 'speaker', 'hoparlör', 'kamera', 'camera',
    'playstation', 'xbox', 'nintendo', 'console', 'oyun', 'game'
]

print('Recategorizing products based on product names...\n')

# Get all products
all_products = Product.objects.all()
electronics_count = 0
food_count = 0

for product in all_products:
    product_name_lower = product.name.lower()
    
    # Check if product name contains electronics keywords
    is_electronics = any(keyword in product_name_lower for keyword in electronics_keywords)
    
    if is_electronics:
        if product.category != 'Electronics':
            product.category = 'Electronics'
            product.save()
            electronics_count += 1
    else:
        # If from A101 or Sok and not electronics, it's food
        if product.market in ['A101', 'Sok']:
            if product.category != 'Food':
                product.category = 'Food'
                product.save()
                food_count += 1
        # Amazon and Vatan are electronics by default
        elif product.market in ['Amazon', 'Vatan Bilgisayar']:
            if product.category != 'Electronics':
                product.category = 'Electronics'
                product.save()
                electronics_count += 1

print(f'Updated {electronics_count} products to Electronics')
print(f'Updated {food_count} products to Food')

print('\nFinal counts:')
print(f'Food products: {Product.objects.filter(category="Food").count()}')
print(f'Electronics products: {Product.objects.filter(category="Electronics").count()}')
print(f'Total products: {Product.objects.count()}')

print('\nSample Food products:')
food_products = Product.objects.filter(category='Food')[:5]
for p in food_products:
    print(f'  - {p.name[:60]} ({p.market})')

print('\nSample Electronics products:')
electronics_products = Product.objects.filter(category='Electronics')[:5]
for p in electronics_products:
    print(f'  - {p.name[:60]} ({p.market})')
