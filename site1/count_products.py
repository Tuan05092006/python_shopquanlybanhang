import os
import django
from django.db.models import Count

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def check_counts():
    categories = Product.objects.values('category').annotate(count=Count('id'))
    print("Current counts per category:")
    for cat in categories:
        print(f"{cat['category']}: {cat['count']}")

    total = Product.objects.count()
    print(f"Total products: {total}")

if __name__ == '__main__':
    check_counts()
