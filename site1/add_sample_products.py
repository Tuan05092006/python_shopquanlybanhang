import os
import django
import random

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

from home.models import Product

def create_products():
    products_data = [
        {
            "name": "Áo thun họa tiết mùa hè",
            "price": 250000,
            "category": "Áo",
            "image": "products/f1.jpg",
            "description": "Áo thun cotton thoáng mát, thấm hút mồ hôi tốt, họa tiết trẻ trung năng động."
        },
        {
            "name": "Áo sơ mi lụa công sở",
            "price": 450000,
            "category": "Áo",
            "image": "products/f2.jpg",
            "description": "Áo sơ mi chất liệu lụa mềm mại, sang trọng, phù hợp môi trường công sở."
        },
        {
            "name": "Váy hoa nhí Vintage",
            "price": 380000,
            "category": "Váy",
            "image": "products/f3.jpg",
            "description": "Váy hoa nhí phong cách vintage nhẹ nhàng, nữ tính."
        },
        {
            "name": "Quần Jean ống rộng High-waist",
            "price": 550000,
            "category": "Quần",
            "image": "products/f4.jpg",
            "description": "Quần Jean ống rộng hack dáng, chất liệu denim cao cấp."
        },
        {
            "name": "Áo khoác Bomber Unisex",
            "price": 650000,
            "category": "Áo khoác",
            "image": "products/n1.jpg",
            "description": "Áo khoác Bomber phong cách đường phố, phù hợp cả nam và nữ."
        },
        {
            "name": "Set bộ thể thao năng động",
            "price": 750000,
            "category": "Set bộ",
            "image": "products/n2.jpg",
            "description": "Set đồ thể thao co giãn 4 chiều, thoải mái vận động."
        },
        {
            "name": "Áo Blazer Hàn Quốc",
            "price": 890000,
            "category": "Áo khoác",
            "image": "products/Áo_Blazer_Hàn_Quốc.jpg",
            "description": "Áo Blazer form rộng chuẩn Hàn Quốc, dễ phối đồ."
        },
        {
            "name": "Đầm Maxi đi biển",
            "price": 420000,
            "category": "Váy",
            "image": "products/Đầm_Maxi_đi_biển.jpg",
            "description": "Đầm Maxi dài thướt tha, hở lưng quyến rũ, item không thể thiếu khi đi biển."
        },
        {
            "name": "Túi xách da cao cấp",
            "price": 1200000,
            "category": "Phụ kiện",
            "image": "products/f5.jpg",
            "description": "Túi xách da thật, thiết kế sang trọng, đẳng cấp."
        },
        {
            "name": "Giày Sneaker trắng",
            "price": 590000,
            "category": "Giày dép",
            "image": "products/f6.jpg",
            "description": "Giày Sneaker trắng basic, dễ phối với mọi loại trang phục."
        }
    ]

    print("Bắt đầu thêm sản phẩm...")
    
    for data in products_data:
        # Check if image exists in media/products (optional but good for verification)
        # Note: data['image'] is relative to MEDIA_ROOT
        
        product, created = Product.objects.get_or_create(
            name=data['name'],
            defaults={
                'price': data['price'],
                'category': data['category'],
                'image': data['image'],
                'description': data['description'],
                'rating': random.randint(3, 5)
            }
        )
        
        if created:
            print(f"Đã tạo: {product.name}")
        else:
            # Update existing product to ensure image is set correctly
            product.price = data['price']
            product.category = data['category']
            product.image = data['image']
            product.description = data['description']
            product.save()
            print(f"Đã cập nhật: {product.name}")

    print("Hoàn tất!")

if __name__ == '__main__':
    create_products()
