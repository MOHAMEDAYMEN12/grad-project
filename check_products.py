import os
import django
import sys

# Add project root to sys.path
sys.path.append('c:/Users/MOAyman/Desktop/grad_project')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product
from django.db.models import Count

print(f"Total Products: {Product.objects.count()}")
print("Products by Market:")
for p in Product.objects.values('market').annotate(count=Count('market')):
    print(f"{p['market']}: {p['count']}")
