
from django.shortcuts import render,redirect
from .models import Product
from .forms import ProductForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart, CartItem
# Create your views here.
def List_Products(request):
    products=Product.objects.all()
    return render(request,"catalogue/product_list.html", {"products":products})
def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, "catalogue/product_detail.html", {"product": product})
def create_product(request):
    if request.method == "POST":
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form=ProductForm()
        return render(request, "catalogue/product_form.html", {'form': form})
    


def _get_cart(request):
    """Get or create a cart stored in session."""
    cart_id = request.session.get("cart_id")
    if cart_id:
        cart = Cart.objects.filter(id=cart_id).first()
        if cart:
            return cart

    cart = Cart.objects.create()
    request.session["cart_id"] = cart.id
    return cart


def cart_details(request):
    cart = _get_cart(request)
    items = cart.items.all()
    total = sum(item.get_total_price() for item in items)
    return render(request, "catalogue/cart_detail.html", {
        "cart": cart,
        "items": items,
        "total": total
    })


def add_to_cart(request, product_id):
    cart = _get_cart(request)
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("cart_detail")


def remove_from_cart(request, item_id):
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return redirect("cart_detail")


def update_quantity(request, item_id, action):
    """Increase or decrease item quantity"""
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)

    if action == "increase":
        item.quantity += 1
        item.save()
    elif action == "decrease":
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

    return redirect("cart_detail")
