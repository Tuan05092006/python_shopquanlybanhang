import os
import django
import shutil
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def update():
    products = Product.objects.filter(category='Phụ kiện')
    
    static_img_dir = os.path.join(settings.BASE_DIR, 'static', 'img')
    media_prod_dir = os.path.join(settings.MEDIA_ROOT, 'products')
    
    if not os.path.exists(media_prod_dir):
        os.makedirs(media_prod_dir)

    # List candidate images
    candidates = []
    if os.path.exists(static_img_dir):
        for f in os.listdir(static_img_dir):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                # Filter for the "new" looking ones
                if f.startswith('images') or f.startswith('tải xuống') or f.startswith('ưe') or f.startswith('Ảnh'):
                    candidates.append(f)
    
    # Sort to be deterministic
    candidates.sort()
    
    print(f"Found {len(candidates)} candidate images in {static_img_dir}")
    
    for i, p in enumerate(products):
        if i < len(candidates):
            img_name = candidates[i]
            src_path = os.path.join(static_img_dir, img_name)
            
            # New name in media
            ext = os.path.splitext(img_name)[1]
            new_filename = f"accessory_{p.id}{ext}"
            dst_path = os.path.join(media_prod_dir, new_filename)
            
            shutil.copy2(src_path, dst_path)
            
            p.image.name = f"products/{new_filename}"
            p.save()
            print(f"Updated {p.name} with {img_name}")
        else:
            print(f"Not enough images for {p.name}")

if __name__ == '__main__':
    update()
