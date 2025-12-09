import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

products = Product.objects.all()
for p in products:
    print(f"Name: {p.name} | Image: {p.image}")
