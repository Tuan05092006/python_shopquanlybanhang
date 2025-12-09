from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('category/', views.category_view, name='category'),
    path('search/', views.search_view, name='search'),
    path('product/<int:product_id>/', views.product_view, name='product'),
    path('cart/', views.cart_view, name='cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<str:cart_key>/', views.remove_from_cart, name='remove_from_cart'),
    path('update-cart/<str:cart_key>/<str:action>/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order-success/<int:order_id>/', views.order_success_view, name='order_success'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
