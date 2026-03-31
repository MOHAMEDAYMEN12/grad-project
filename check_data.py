import os
import django
import sys

sys.path.append('c:/Users/MOAyman/Desktop/grad_project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print("Checking latest 10 products:")
for p in Product.objects.all().order_by('-id')[:10]:
    try:
        print(f"ID: {p.id}, Name: {p.name.encode('utf-8', 'ignore').decode('utf-8')}, Price: {p.price}, Link: {p.link}, Image: {p.image_url}")
    except Exception as e:
        print(f"Error printing product {p.id}: {e}")
