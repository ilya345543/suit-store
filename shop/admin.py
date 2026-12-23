from django.contrib import admin
from .models import *
class PhotoInline(admin.TabularInline):
    model=ProductImage; extra=1
class VariantInline(admin.TabularInline):
    model=ProductVariant; extra=5
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=("name","color","price","is_active")
    list_filter=("color","is_active")
    inlines=[PhotoInline,VariantInline]
class ItemInline(admin.TabularInline):
    model=OrderItem; extra=0; readonly_fields=("product","size","price","quantity")
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=("id","user","created_at","status","total_price")
    list_filter=("status",)
    inlines=[ItemInline]
admin.site.register([Color,Size,ProductImage,ProductVariant,Cart,CartItem])
