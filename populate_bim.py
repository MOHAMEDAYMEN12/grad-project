import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print('Adding sample BİM products...')

bim_products = [
    {
        "name": "Balkovan Süzme Çiçek Balı 460 g",
        "price": 69.50,
        "image_url": "https://www.bim.com.tr/Uploads/bim-logo.png", # Placeholder or find real one
        "link": "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx",
        "category": "Food"
    },
    {
        "name": "İlkgün Vişne - Çilek Reçeli 380 g",
        "price": 27.50,
        "image_url": "https://www.bim.com.tr/Uploads/bim-logo.png",
        "link": "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx",
        "category": "Food"
    },
    {
        "name": "Sek Yarım Yağlı Süt 1 L",
        "price": 21.50,
        "image_url": "https://www.bim.com.tr/Uploads/bim-logo.png",
        "link": "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx",
        "category": "Food"
    },
    {
         "name": "Dost Yoğurt 3 Kg",
         "price": 89.00,
         "image_url": "https://www.bim.com.tr/Uploads/bim-logo.png",
         "link": "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx",
         "category": "Food"
    }
]

count = 0
for p in bim_products:
    if not Product.objects.filter(name=p['name'], market='Bim').exists():
        Product.objects.create(
            name=p['name'],
            price=p['price'],
            market='Bim',
            category=p['category'],
            image_url=p['image_url'],
            link=p['link']
        )
        count += 1

print(f"Added {count} sample products from BİM")
print(f"Total Bim products: {Product.objects.filter(market='Bim').count()}")
