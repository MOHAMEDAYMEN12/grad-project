import os
import django
import sys

# Setup Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print("Checking latest Vatan products...")
products = Product.objects.filter(market="Vatan Bilgisayar").order_by('-id')[:5]

with open("db_check_log.txt", "w", encoding="utf-8") as f:
    if not products:
        f.write("No Vatan products found.\n")
    else:
        for p in products:
            f.write(f"ID: {p.id} | Name: {p.name} | Price: {p.price} | Link: {p.link}\n")
    print("Logged to db_check_log.txt")
