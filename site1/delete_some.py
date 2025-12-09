import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def delete_some():
    # Get all products that look like generated duplicates (contain '(' and ')')
    # My generator used format: f"{source.name} ({suffix} {i+1})"
    
    generated_products = Product.objects.filter(name__contains='(').filter(name__contains=')')
    
    count = generated_products.count()
    print(f"Found {count} generated products.")
    
    if count == 0:
        print("No generated products found to delete.")
        return

    # Delete about 30% of them, or just a fixed number to "xóa bớt"
    # Let's delete random ones
    
    to_delete = random.sample(list(generated_products), k=int(count * 0.4)) # Delete 40%
    
    print(f"Deleting {len(to_delete)} products...")
    
    for p in to_delete:
        print(f"Deleting {p.name}")
        p.delete()
        
    print("Done.")

if __name__ == '__main__':
    delete_some()
