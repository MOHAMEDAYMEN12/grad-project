import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product
from django.db.models import Count

# Check product counts
print('Total products:', Product.objects.count())
print('Electronics:', Product.objects.filter(category='Electronics').count())
print('Food:', Product.objects.filter(category='Food').count())

print('\nProducts by Market:')
markets = Product.objects.values('market').annotate(count=Count('id'))
for m in markets:
    print(f'{m["market"]}: {m["count"]}')

print('\nSample products from A101 and Şok:')
a101_products = Product.objects.filter(market='A101')[:3]
for p in a101_products:
    print(f'A101 - {p.name[:50]} - Category: {p.category}')

sok_products = Product.objects.filter(market='Şok')[:3]
for p in sok_products:
    print(f'Şok - {p.name[:50]} - Category: {p.category}')
