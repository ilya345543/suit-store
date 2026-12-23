from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from shop import views
urlpatterns = [
 path("admin/", admin.site.urls), path("", views.catalog, name="catalog"),
 path("product/<int:pk>/", views.product, name="product"),
 path("cart/", views.cart, name="cart"), path("cart/add/<int:pk>/", views.add_cart, name="add_cart"),
 path("cart/update/<int:pk>/", views.update_cart, name="update_cart"), path("cart/delete/<int:pk>/", views.delete_cart, name="delete_cart"),
 path("checkout/", views.checkout, name="checkout"), path("orders/", views.orders, name="orders"),
 path("register/", views.register, name="register"), path("login/", views.user_login, name="login"), path("logout/", views.user_logout, name="logout"),
 path("owner/", views.owner, name="owner"), path("owner/products/", views.owner_products, name="owner_products"),
 path("owner/products/add/", views.owner_add, name="owner_add"), path("owner/products/<int:pk>/edit/", views.owner_edit, name="owner_edit"),
 path("owner/products/<int:pk>/hide/", views.owner_hide, name="owner_hide"), path("owner/orders/", views.owner_orders, name="owner_orders"),
 path("owner/orders/<int:pk>/status/", views.owner_status, name="owner_status"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
