import os
import django
import shutil

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product
from django.conf import settings

def sanitize_filename(name):
    # Invalid chars for Windows and common file systems
    invalid = '<>:"/\\|?*'
    for char in invalid:
        name = name.replace(char, '')
    return name.strip().replace(' ', '_')

def run():
    products = Product.objects.all()
    media_root = settings.MEDIA_ROOT
    
    print(f"Media Root: {media_root}")

    for p in products:
        if p.image:
            try:
                old_path = p.image.path
                if os.path.exists(old_path):
                    # Get extension
                    ext = os.path.splitext(old_path)[1]
                    
                    # New filename
                    new_filename = sanitize_filename(p.name) + ext
                    
                    # Ensure unique filename if multiple products have same name (unlikely but possible)
                    # Actually, if multiple products have same name, they can share the image.
                    
                    new_relative_path = os.path.join('products', new_filename)
                    new_absolute_path = os.path.join(media_root, 'products', new_filename)
                    
                    # Copy file
                    if old_path != new_absolute_path:
                        shutil.copy2(old_path, new_absolute_path)
                        # print(f"Copied {old_path} -> {new_filename}")
                        
                        # Update product
                        # Django ImageField stores relative path with forward slashes
                        p.image.name = f"products/{new_filename}" 
                        p.save()
                        print(f"Updated: {p.name} -> {new_filename}")
                    else:
                        print(f"Skipping {p.name}, already has correct filename.")
                else:
                    print(f"Warning: File not found for {p.name} at {old_path}")
            except Exception as e:
                print(f"Error processing {p.name}: {e}")

if __name__ == '__main__':
    run()
