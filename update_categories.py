import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

# Update A101 and Sok products to Food category
print('Updating categories...')

# Update A101 products
a101_updated = Product.objects.filter(market='A101').update(category='Food')
print(f'Updated {a101_updated} A101 products to Food category')

# Update Sok products (note: it's 'Sok' not 'Şok' in database)
sok_updated = Product.objects.filter(market='Sok').update(category='Food')
print(f'Updated {sok_updated} Sok products to Food category')

# Keep Vatan and Amazon as Electronics (they already are)
print('\nFinal counts:')
print(f'Food products: {Product.objects.filter(category="Food").count()}')
print(f'Electronics products: {Product.objects.filter(category="Electronics").count()}')
print(f'Total products: {Product.objects.count()}')
