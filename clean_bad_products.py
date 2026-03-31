import os
import django
import sys

# Setup Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print("Cleaning invalid products...")
# Delete products with price 0.0
deleted_count, _ = Product.objects.filter(price=0.0).delete()
print(f"Deleted {deleted_count} products with price 0.0.")

# Optional: Verify remaining
count = Product.objects.filter(market="Vatan Bilgisayar").count()
print(f"Remaining Vatan products: {count}")
