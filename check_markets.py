import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

markets = Product.objects.values_list('market', flat=True).distinct()
print("Available Markets in DB:")
for m in markets:
    print(f"'{m}'")
