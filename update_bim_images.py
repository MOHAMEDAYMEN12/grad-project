import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Product

print('Updating BİM products with working images...\n')

bim_updates = {
    "Balkovan Süzme Çiçek Balı 460 g": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?auto=format&fit=crop&w=300&q=80",
    "İlkgün Vişne - Çilek Reçeli 380 g": "https://images.unsplash.com/photo-1600918742460-1b209c1221b6?auto=format&fit=crop&w=300&q=80",
    "Sek Yarım Yağlı Süt 1 L": "https://images.unsplash.com/photo-1550583724-b2692b85b150?auto=format&fit=crop&w=300&q=80",
    "Dost Yoğurt 3 Kg": "https://images.unsplash.com/photo-1571212515416-f223d6385a20?auto=format&fit=crop&w=300&q=80"
}

count = 0
for name, img in bim_updates.items():
    updated = Product.objects.filter(name=name, market='Bim').update(image_url=img)
    if updated:
        print(f"Updated image for: {name}")
        count += 1
    else:
        print(f"Product not found: {name}")

print(f"\nUpdated {count} Bim product images.")
