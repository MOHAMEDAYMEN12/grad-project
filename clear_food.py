import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print('Clearing current Food products (Sok non-food items)...')
deleted = Product.objects.filter(category='Food').delete()
print(f'Deleted {deleted[0]} Food products')

print('\nCurrent database:')
print(f'Total products: {Product.objects.count()}')
print(f'Electronics: {Product.objects.filter(category="Electronics").count()}')
print(f'Food: {Product.objects.filter(category="Food").count()}')
