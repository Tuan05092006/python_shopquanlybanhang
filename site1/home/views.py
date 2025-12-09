from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from .models import Product, Order, OrderItem

# Helper function to format price integer to string
def format_price(price_int):
    return "{:,.0f}".format(price_int).replace(',', '.')

# Create your views here.
def home_view(request):
    # Get all distinct categories
    category_names = Product.objects.values_list('category', flat=True).distinct()
    
    # Trending products (random or just first 8 for now)
    trending_products = Product.objects.all().order_by('?')[:8]
    for p in trending_products:
        p.formatted_price = format_price(p.price)

    # Latest products
    latest_products = Product.objects.all().order_by('-id')[:4]
    for p in latest_products:
        p.formatted_price = format_price(p.price)

    categories_with_products = []
    for cat_name in category_names:
        # Get top 8 products for this category
        products = Product.objects.filter(category=cat_name).order_by('-id')[:8]
        for p in products:
            p.formatted_price = format_price(p.price)
            
        if products:
            categories_with_products.append({
                'name': cat_name,
                'products': products,
                'image': products[0].image if products and products[0].image else None
            })
    
    context = {
        'categories_with_products': categories_with_products,
        'trending_products': trending_products,
        'latest_products': latest_products
    }
    return render(request, 'home.html', context)

def category_view(request):
    products = Product.objects.all()
    
    # Filtering
    category = request.GET.get('category')
    if category:
        products = products.filter(category=category)
        
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if min_price:
        products = products.filter(price__gte=int(min_price))
    if max_price:
        products = products.filter(price__lte=int(max_price))
        
    # Sorting
    sort_by = request.GET.get('sort')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-id')
        
    for p in products:
        p.formatted_price = format_price(p.price)
        
    # Pagination
    paginator = Paginator(products, 6) # Show 6 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Get all unique categories for the sidebar
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    context = {
        'products': page_obj,
        'categories': categories,
        'current_category': category,
        'current_sort': sort_by,
        'min_price': min_price,
        'max_price': max_price
    }
    return render(request, 'category.html', context)

def search_view(request):
    query = request.GET.get('q', '')
    products = []
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(category__icontains=query)
        )
        for p in products:
            p.formatted_price = format_price(p.price)
            
    context = {
        'query': query,
        'products': products,
        'count': products.count() if query else 0
    }
    return render(request, 'search.html', context)

def product_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.formatted_price = format_price(product.price)
    
    related_products = Product.objects.exclude(id=product_id)[:4]
    for p in related_products:
        p.formatted_price = format_price(p.price)
        
    context = {'product': product, 'related_products': related_products}
    return render(request, 'product.html', context)

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product = get_object_or_404(Product, id=product_id)
    
    # Get params
    size = request.GET.get('size', 'M')
    try:
        quantity = int(request.GET.get('quantity', 1))
    except ValueError:
        quantity = 1
        
    # Create composite key
    cart_key = f"{product_id}_{size}"
    
    if cart_key in cart:
        cart[cart_key]['quantity'] += quantity
    else:
        cart[cart_key] = {
            'id': product.id,
            'name': product.name,
            'price': format_price(product.price),
            'price_int': product.price,
            'image': product.image.url if product.image else '',
            'quantity': quantity,
            'size': size,
            'key': cart_key
        }
    request.session['cart'] = cart
    
    # Calculate total items for badge
    total_items = sum(item['quantity'] for item in cart.values())

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'status': 'success',
            'message': f'Đã thêm {product.name} (Size: {size}) vào giỏ hàng!',
            'cart_count': total_items
        })
    
    messages.success(request, f'Đã thêm {product.name} vào giỏ hàng!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))

def remove_from_cart(request, cart_key):
    cart = request.session.get('cart', {})
    if cart_key in cart:
        del cart[cart_key]
        request.session['cart'] = cart
    return redirect('cart')

def update_cart(request, cart_key, action):
    cart = request.session.get('cart', {})
    
    if cart_key in cart:
        if action == 'increase':
            cart[cart_key]['quantity'] += 1
        elif action == 'decrease':
            if cart[cart_key]['quantity'] > 1:
                cart[cart_key]['quantity'] -= 1
            else:
                del cart[cart_key]
        request.session['cart'] = cart
        
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = list(cart.values())
    
    total_price_int = 0
    for item in cart_items:
        # Use price_int if available, otherwise parse formatted price (backward compatibility)
        if 'price_int' in item:
            total_price_int += item['price_int'] * item['quantity']
        else:
             # Fallback for old cart items
             total_price_int += int(item['price'].replace('.', '')) * item['quantity']
        
    context = {
        'cart_items': cart_items,
        'total_price': format_price(total_price_int),
        'item_count': sum(item['quantity'] for item in cart_items)
    }
    return render(request, 'cart.html', context)

def checkout_view(request):
    cart = request.session.get('cart', {})
    cart_items = list(cart.values())
    
    total_price_int = 0
    for item in cart_items:
        if 'price_int' in item:
            total_price_int += item['price_int'] * item['quantity']
        else:
             total_price_int += int(item['price'].replace('.', '')) * item['quantity']

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        note = request.POST.get('note')
        
        # Create Order
        order = Order.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address,
            note=note,
            total_price=total_price_int
        )
        
        # Create Order Items
        for item in cart_items:
            product = Product.objects.get(id=item['id'])
            OrderItem.objects.create(
                order=order,
                product=product,
                price=item['price_int'] if 'price_int' in item else int(item['price'].replace('.', '')),
                quantity=item['quantity'],
                size=item.get('size', 'M')
            )
            
        # Clear Cart
        request.session['cart'] = {}
        
        messages.success(request, 'Đặt hàng thành công!')
        return redirect('order_success', order_id=order.id)

    context = {
        'cart_items': cart_items,
        'total_price': format_price(total_price_int),
    }
    return render(request, 'checkout.html', context)

def order_success_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.formatted_price = format_price(order.total_price)
    return render(request, 'order_success.html', {'order': order})

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, 'Mật khẩu không khớp!')
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Tên đăng nhập đã tồn tại!')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email đã tồn tại!')
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Đăng ký thành công! Vui lòng đăng nhập.')
        return redirect('login')

    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Đăng nhập thành công!')
            return redirect('home')
        else:
            messages.error(request, 'Tên đăng nhập hoặc mật khẩu không đúng!')
            
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Đã đăng xuất thành công!')
    return redirect('login')