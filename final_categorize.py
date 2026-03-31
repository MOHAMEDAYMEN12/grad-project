import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print('Setting final categories based on current data...\n')

# A101 = Electronics (all iPhones)
a101_updated = Product.objects.filter(market='A101').update(category='Electronics')
print(f'Set {a101_updated} A101 products to Electronics')

# Sok = Food
sok_updated = Product.objects.filter(market='Sok').update(category='Food')
print(f'Set {sok_updated} Sok products to Food')

# Amazon = Electronics
amazon_updated = Product.objects.filter(market='Amazon').update(category='Electronics')
print(f'Set {amazon_updated} Amazon products to Electronics')

# Vatan = Electronics
vatan_updated = Product.objects.filter(market='Vatan Bilgisayar').update(category='Electronics')
print(f'Set {vatan_updated} Vatan products to Electronics')

print('\nFinal counts:')
print(f'Food products: {Product.objects.filter(category="Food").count()} (Sok only)')
print(f'Electronics products: {Product.objects.filter(category="Electronics").count()} (A101, Amazon, Vatan)')
print(f'Total products: {Product.objects.count()}')
