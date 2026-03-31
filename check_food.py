import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print('Food products sample:')
food = Product.objects.filter(category='Food')[:10]
for p in food:
    print(f'  - {p.name[:70]} ({p.market})')

print(f'\nTotal Food: {Product.objects.filter(category="Food").count()}')
print(f'A101 Food: {Product.objects.filter(category="Food", market="A101").count()}')
print(f'Sok Food: {Product.objects.filter(category="Food", market="Sok").count()}')

print('\n' + '='*70)
print('\nA101 Electronics sample:')
a101_electronics = Product.objects.filter(category='Electronics', market='A101')[:10]
for p in a101_electronics:
    print(f'  - {p.name[:70]}')
print(f'\nTotal A101 Electronics: {Product.objects.filter(category="Electronics", market="A101").count()}')
