import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def rename_accessories():
    products = list(Product.objects.filter(category='Phụ kiện').order_by('id'))
    
    new_names = [
        "Đồng hồ nam cao cấp",
        "Kính mát thời trang",
        "Vòng tay phong thủy",
        "Thắt lưng da thật",
        "Ví da nam cầm tay",
        "Nón kết năng động",
        "Balo laptop chống nước",
        "Tai nghe Bluetooth"
    ]
    
    print(f"Found {len(products)} products in 'Phụ kiện'")
    
    for i, p in enumerate(products):
        if i < len(new_names):
            old_name = p.name
            p.name = new_names[i]
            p.save()
            print(f"Renamed: '{old_name}' -> '{p.name}'")
        else:
            print(f"Skipping {p.name}, no new name available.")

if __name__ == '__main__':
    rename_accessories()
