from django.contrib import admin
from django.utils.html import format_html
from .models import Product, Order, OrderItem

# Customize Admin Site Header
admin.site.site_header = "Quản trị Cửa hàng"
admin.site.site_title = "Admin Shop"
admin.site.index_title = "Chào mừng đến với trang quản trị"

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_preview', 'price_formatted', 'category', 'rating')
    list_filter = ('category', 'rating')
    search_fields = ('name', 'description')
    list_per_page = 20

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = "Hình ảnh"

    def price_formatted(self, obj):
        return f"{obj.price:,} đ".replace(',', '.')
    price_formatted.short_description = "Giá"

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ('product', 'size', 'price', 'quantity', 'total_item_price')
    readonly_fields = ('total_item_price',)
    can_delete = True

    def total_item_price(self, obj):
        if obj.price is not None and obj.quantity is not None:
            return f"{obj.price * obj.quantity:,} đ".replace(',', '.')
        return "0 đ"
    total_item_price.short_description = "Thành tiền"

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'total_price_formatted', 'status_badge', 'created_at', 'item_count')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone', 'email', 'address')
    inlines = [OrderItemInline]
    readonly_fields = ('created_at',)
    list_per_page = 20
    date_hierarchy = 'created_at'
    actions = ['make_processing', 'make_completed', 'make_cancelled']

    @admin.action(description='Đánh dấu là Đang xử lý')
    def make_processing(self, request, queryset):
        updated = queryset.update(status='Processing')
        self.message_user(request, f"Đã cập nhật {updated} đơn hàng sang trạng thái Đang xử lý.")

    @admin.action(description='Đánh dấu là Hoàn thành')
    def make_completed(self, request, queryset):
        updated = queryset.update(status='Completed')
        self.message_user(request, f"Đã cập nhật {updated} đơn hàng sang trạng thái Hoàn thành.")

    @admin.action(description='Đánh dấu là Đã hủy')
    def make_cancelled(self, request, queryset):
        updated = queryset.update(status='Cancelled')
        self.message_user(request, f"Đã cập nhật {updated} đơn hàng sang trạng thái Đã hủy.")

    def total_price_formatted(self, obj):
        return f"{obj.total_price:,} đ".replace(',', '.')
    total_price_formatted.short_description = "Tổng tiền"

    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = "Số lượng SP"

    def status_badge(self, obj):
        colors = {
            'Pending': 'orange',
            'Processing': 'blue',
            'Completed': 'green',
            'Cancelled': 'red',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 10px; font-weight: bold;">{}</span>',
            color, obj.status
        )
    status_badge.short_description = "Trạng thái"

# Register your models here.
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
