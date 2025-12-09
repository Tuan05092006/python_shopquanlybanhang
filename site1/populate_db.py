import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

# Mock Data
products_data = []

# Fashion items (f1-f14)
item_names = [
    "Áo thun Basic", "Áo sơ mi công sở", "Quần Jean Slimfit", "Áo khoác Bomber",
    "Váy đầm dự tiệc", "Chân váy xếp ly", "Áo len cổ lọ", "Quần tây âu",
    "Áo Hoodie Unisex", "Quần Short Kaki", "Áo Blazer Hàn Quốc", "Đầm Maxi đi biển",
    "Set đồ thể thao", "Áo khoác da"
]

for i in range(1, 15):
    name = item_names[i-1] if i <= len(item_names) else f"Sản phẩm thời trang {i}"
    products_data.append({
        'name': name,
        'price': 200000 + i * 50000,
        'image_path': f'static/img/f{i}.jpg', # Source path
        'description': f'Mô tả chi tiết cho {name}. Chất liệu cao cấp, bền đẹp.',
        'rating': 4 if i % 2 == 0 else 5
    })

# New items (n1-n8)
for i in range(1, 9):
    products_data.append({
        'name': f"Sản phẩm mới {i}",
        'price': 500000 + i * 50000,
        'image_path': f'static/img/n{i}.jpg', # Source path
        'description': 'Sản phẩm mới nhất trong bộ sưu tập mùa này.',
        'rating': 5
    })

# Clear existing data
Product.objects.all().delete()

# Insert data
for item in products_data:
    # For image, we need to be careful. 
    # If we want to use ImageField properly, we should copy the file to media root.
    # But for simplicity in this script, we can just save the relative path if we were using CharField.
    # Since we are using ImageField, we should open the file and save it.
    
    try:
        # Construct absolute path to the static file
        # Assuming script is run from site1/
        file_path = os.path.abspath(os.path.join(os.getcwd(), item['image_path']))
        
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                product = Product(
                    name=item['name'],
                    price=item['price'],
                    description=item['description'],
                    rating=item['rating']
                )
                # Save the image. The name will be relative to MEDIA_ROOT
                # We use the filename from the path
                filename = os.path.basename(item['image_path'])
                product.image.save(filename, File(f), save=True)
                print(f"Created: {item['name']}")
        else:
            print(f"Image not found: {file_path}")
            # Create without image
            Product.objects.create(
                name=item['name'],
                price=item['price'],
                description=item['description'],
                rating=item['rating']
            )
    except Exception as e:
        print(f"Error creating {item['name']}: {e}")

print("Done populating database.")
