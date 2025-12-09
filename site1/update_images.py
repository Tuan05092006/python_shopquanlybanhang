import os
import urllib.request
import tempfile
from django.core.files import File
from home.models import Product

products_to_update = [
    {
        'name': 'Áo khoác da',
        'url': 'https://images.unsplash.com/photo-1520975954732-35dd22299614?w=500&q=80'
    }
]

for item in products_to_update:
    try:
        product = Product.objects.get(name=item['name'])
        print(f"Updating {product.name}...")
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(delete=False) as img_temp:
            # Download the image
            urllib.request.urlretrieve(item['url'], img_temp.name)
            
            # Re-open the file to read it
            with open(img_temp.name, 'rb') as f:
                filename = f"{item['name'].replace(' ', '_')}.jpg"
                product.image.save(filename, File(f), save=True)
                print(f"Successfully updated image for {product.name}")
        
        # Clean up
        os.unlink(img_temp.name)
            
    except Product.DoesNotExist:
        print(f"Product {item['name']} not found")
    except Exception as e:
        print(f"Error updating {item['name']}: {e}")
