import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def list_accessories():
    products = Product.objects.filter(category='Phụ kiện')
    print(f"Found {products.count()} products in 'Phụ kiện'")
    for p in products:
        print(f"ID: {p.id} | Name: {p.name} | Image: {p.image}")

if __name__ == '__main__':
    list_accessories()
