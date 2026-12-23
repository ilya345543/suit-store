from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Color, Size, Product, ProductImage, ProductVariant, Cart, CartItem, Order, OrderItem
from .forms import RegisterForm, ProductForm

def catalog(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("owner_products")
    qs = Product.objects.filter(is_active=True).select_related("color").prefetch_related("images","variants__size")
    low, high, color, size = request.GET.get("price_from"), request.GET.get("price_to"), request.GET.get("color"), request.GET.get("size")
    if low:
        try: qs = qs.filter(price__gte=Decimal(low))
        except: pass
    if high:
        try: qs = qs.filter(price__lte=Decimal(high))
        except: pass
    if color:
        qs = qs.filter(color_id=color)
    if size:
        qs = qs.filter(variants__size__name=size, variants__stock__gt=0).distinct()
    return render(request,"shop/catalog.html",{"products":qs,"colors":Color.objects.all(),"sizes":Size.objects.all()})

def product(request, pk):
    item = get_object_or_404(Product.objects.prefetch_related("images","variants__size"),pk=pk,is_active=True)
    return render(request,"shop/product.html",{"product":item})

def get_cart(user): return Cart.objects.get_or_create(user=user)[0]

@login_required
def cart(request):
    items = get_cart(request.user).items.select_related("variant__product","variant__size")
    total = sum((x.variant.product.price*x.quantity for x in items),Decimal("0"))
    return render(request,"shop/cart.html",{"items":items,"total":total})

@login_required
@require_POST
def add_cart(request, pk):
    variant = get_object_or_404(ProductVariant.objects.select_related("product"),pk=pk,product__is_active=True)
    try: count = max(1,int(request.POST.get("quantity",1)))
    except: count = 1
    cart_obj = get_cart(request.user)
    entry = CartItem.objects.filter(cart=cart_obj,variant=variant).first()
    old = entry.quantity if entry else 0
    if old+count > variant.stock:
        messages.error(request,"Недостаточно товара выбранного размера.")
    elif entry:
        entry.quantity += count; entry.save()
        messages.success(request,"Товар добавлен в корзину.")
    else:
        CartItem.objects.create(cart=cart_obj,variant=variant,quantity=count)
        messages.success(request,"Товар добавлен в корзину.")
    return redirect("product",pk=variant.product_id)

@login_required
@require_POST
def update_cart(request,pk):
    entry = get_object_or_404(CartItem,pk=pk,cart__user=request.user)
    try: count = int(request.POST.get("quantity",1))
    except: count = 1
    if count < 1: entry.delete()
    elif count <= entry.variant.stock: entry.quantity=count; entry.save()
    else: messages.error(request,"Количество превышает остаток.")
    return redirect("cart")

@login_required
@require_POST
def delete_cart(request,pk):
    get_object_or_404(CartItem,pk=pk,cart__user=request.user).delete()
    return redirect("cart")

@login_required
def checkout(request):
    cart_obj = get_cart(request.user)
    entries = list(cart_obj.items.select_related("variant__product","variant__size"))
    if not entries:
        messages.error(request,"Корзина пуста."); return redirect("cart")
    if request.method == "POST":
        recipient_name = request.POST.get("recipient_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        if not recipient_name or not phone or not address:
            messages.error(request, "Заполните имя получателя, телефон и адрес доставки.")
            total = sum((e.variant.product.price*e.quantity for e in entries),Decimal("0"))
            return render(request,"shop/checkout.html",{"items":entries,"total":total})
        with transaction.atomic():
            variants = {v.pk:v for v in ProductVariant.objects.select_for_update().filter(pk__in=[e.variant_id for e in entries]).select_related("product","size")}
            for e in entries:
                v = variants.get(e.variant_id)
                if not v or not v.product.is_active or e.quantity > v.stock:
                    messages.error(request,"Остаток изменился. Проверьте корзину."); return redirect("cart")
            order = Order.objects.create(user=request.user, recipient_name=recipient_name, phone=phone, address=address)
            total = Decimal("0")
            for e in entries:
                v = variants[e.variant_id]; price = v.product.price
                OrderItem.objects.create(order=order,product=v.product,size=v.size,price=price,quantity=e.quantity)
                total += price*e.quantity; v.stock -= e.quantity; v.save(update_fields=["stock"])
            order.total_price=total; order.save(update_fields=["total_price"])
            cart_obj.items.all().delete()
        messages.success(request,f"Заказ №{order.pk} оформлен.")
        return redirect("orders")
    total = sum((e.variant.product.price*e.quantity for e in entries),Decimal("0"))
    return render(request,"shop/checkout.html",{"items":entries,"total":total})

@login_required
def orders(request):
    return render(request,"shop/orders.html",{"orders":Order.objects.filter(user=request.user).prefetch_related("items__product","items__size")})

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        u=form.save(commit=False); u.set_password(form.cleaned_data["password"]); u.save(); login(request,u); return redirect("catalog")
    return render(request,"shop/form.html",{"form":form,"title":"Регистрация"})

def user_login(request):
    error=""
    if request.method=="POST":
        u=authenticate(request,username=request.POST.get("username"),password=request.POST.get("password"))
        if u: login(request,u); return redirect("owner_products" if u.is_staff else "catalog")
        error="Неверный логин или пароль."
    return render(request,"shop/login.html",{"error":error})

@login_required
def user_logout(request):
    logout(request); return redirect("catalog")

def staff(user): return user.is_authenticated and user.is_staff

@user_passes_test(staff,login_url="login")
def owner(request):
    return redirect("owner_orders")

@user_passes_test(staff,login_url="login")
def owner_products(request):
    query = request.GET.get("q","").strip()
    products = Product.objects.select_related("color").prefetch_related("variants")
    if query:
        products = products.filter(name__icontains=query)
    return render(request,"shop/owner_products.html",{"products":products,"query":query})

@user_passes_test(staff,login_url="login")
def owner_add(request):
    form=ProductForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        p=form.save()
        try: initial_stock=max(0,int(request.POST.get("initial_stock",0)))
        except: initial_stock=0
        for name in ["XS","S","M","L","XL"]:
            s=Size.objects.get_or_create(name=name)[0]; ProductVariant.objects.get_or_create(product=p,size=s,defaults={"stock":initial_stock})
        img=request.FILES.get("image")
        if img: ProductImage.objects.create(product=p,image=img)
        return redirect("owner_products")
    return render(request,"shop/product_form.html",{"form":form,"title":"Добавить костюм"})

@user_passes_test(staff,login_url="login")
def owner_edit(request,pk):
    p=get_object_or_404(Product,pk=pk); form=ProductForm(request.POST or None,instance=p)
    if request.method=="POST" and form.is_valid():
        form.save()
        img=request.FILES.get("image")
        if img: ProductImage.objects.create(product=p,image=img)
        for v in p.variants.all():
            try: v.stock=max(0,int(request.POST.get("stock_"+v.size.name,v.stock)))
            except: pass
            v.save()
        return redirect("owner_products")
    return render(request,"shop/product_form.html",{"form":form,"title":"Изменить костюм","product":p})

@user_passes_test(staff,login_url="login")
@require_POST
def owner_hide(request,pk):
    p=get_object_or_404(Product,pk=pk); p.is_active=not p.is_active; p.save(); return redirect("owner_products")

@user_passes_test(staff,login_url="login")
def owner_orders(request):
    orders = list(Order.objects.select_related("user").prefetch_related("items__product","items__size"))
    groups = [(value, label, [order for order in orders if order.status == value]) for value, label in Order.STATUSES]
    return render(request,"shop/owner_orders.html",{"orders":orders,"statuses":Order.STATUSES,"status_groups":groups})

@user_passes_test(staff,login_url="login")
@require_POST
def owner_status(request,pk):
    o=get_object_or_404(Order,pk=pk); status=request.POST.get("status")
    if status in dict(Order.STATUSES): o.status=status; o.save()
    return redirect("owner_orders")
