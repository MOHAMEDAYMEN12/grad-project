import os
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from graphene.test import Client
from config.schema import schema

# Test Food category filtering
print("Testing Food category filtering...")
client = Client(schema)
result = client.execute('''
    query {
        searchProducts(category: "Food") {
            name
            market
            category
        }
    }
''')

if result.get('data'):
    products = result['data']['searchProducts']
    print(f"Found {len(products)} food products")
    if products:
        print(f"First 3 products:")
        for p in products[:3]:
            print(f"  - {p['name'][:50]} ({p['market']}) - Category: {p['category']}")
else:
    print("Error:", result.get('errors'))

print("\n" + "="*50 + "\n")

# Test Electronics category filtering
print("Testing Electronics category filtering...")
result = client.execute('''
    query {
        searchProducts(category: "Electronics") {
            name
            market
            category
        }
    }
''')

if result.get('data'):
    products = result['data']['searchProducts']
    print(f"Found {len(products)} electronics products")
    if products:
        print(f"First 3 products:")
        for p in products[:3]:
            print(f"  - {p['name'][:50]} ({p['market']}) - Category: {p['category']}")
else:
    print("Error:", result.get('errors'))
