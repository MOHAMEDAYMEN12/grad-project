import os
import django
from django.db.models import Count

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print("--- Product Counts ---")
total = Product.objects.count()
print(f"Total Products: {total}")

print("\n--- By Category ---")
by_category = Product.objects.values('category').annotate(count=Count('id'))
for c in by_category:
    print(f"Category '{c['category']}': {c['count']}")

print("\n--- By Market ---")
by_market = Product.objects.values('market').annotate(count=Count('id'))
for m in by_market:
    print(f"Market '{m['market']}': {m['count']}")
