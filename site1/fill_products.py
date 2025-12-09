import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def fill_data():
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    target_count = 8
    
    for cat in categories:
        products = list(Product.objects.filter(category=cat))
        count = len(products)
        
        if count < target_count and count > 0:
            needed = target_count - count
            print(f"Category '{cat}' has {count} products. Adding {needed} more.")
            
            for i in range(needed):
                # Pick a random product to clone
                source = random.choice(products)
                # Create a variation name
                variations = ["Cao cấp", "Mới", "Hot", "2025", "Limited", "Style", "Basic", "Pro"]
                suffix = random.choice(variations)
                new_name = f"{source.name} ({suffix} {i+1})"
                
                # Vary price slightly
                price_variation = random.randint(-50000, 50000)
                new_price = max(100000, source.price + price_variation)

                Product.objects.create(
                    name=new_name,
                    price=new_price,
                    category=source.category,
                    image=source.image,
                    description=source.description,
                    rating=random.randint(3, 5)
                )
                print(f"Created: {new_name}")
        else:
             print(f"Category '{cat}' already has {count} products.")

if __name__ == '__main__':
    fill_data()
