from importlib.resources import path

from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Product
from django.contrib.auth.decorators import login_required
 
def store(request):
    products = Product.objects.all()
    return render(request, 'store.html', {'products': products})
 
@login_required 
def cart(request):
    order, created = Order.objects.get_or_create(user=request.user,complete=False)
    items = OrderItem.objects.filter(order=order)
 
    total = sum([item.get_total() for item in items])
 
    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })
 
 
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    order, created = Order.objects.get_or_create(complete=False)
 
    item, created = OrderItem.objects.get_or_create(
        product=product,
        order=order
    )
 
    item.quantity += 1
    item.save()
 
    return redirect('cart')
 
 
def checkout(request):
    order = Order.objects.get(complete=False)
    order.complete = True
    order.save()
    return render(request, 'checkout.html')

@login_required
def orders(request):
    orders = Order.objects.filter(user=request.user, complete=True)
    return render(request, 'orders.html', {'orders': orders})

import stripe
from django.conf import settings
from django.http import JsonResponse
 
stripe.api_key = settings.STRIPE_SECRET_KEY
 
def create_checkout_session(request):
    order = Order.objects.get(user=request.user, complete=False)
    total = int(sum([item.get_total() for item in order.orderitem_set.all()]) * 100)
 
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': 'Order Payment'},
                'unit_amount': total,
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url='http://127.0.0.1:8000/success/',
        cancel_url='http://127.0.0.1:8000/cart/',
    )
 
    return JsonResponse({'id': session.id})

from django.shortcuts import render
 
# def store(request):
#     products = [
#         {"id": 1, "name": "Shirts", "price": 150},
#         {"id": 2, "name": "Frocks", "price": 30},
#         {"id": 3, "name": "Jeans", "price": 70},
#     ]
#     return render(request, "store.html", {"products": products})

#from django.shortcuts import redirect
 
# your product list (same as store)
PRODUCTS = [
    {"id": 1, "name": "Shirts", "price": 150, "qty": 20},
    {"id": 2, "name": "Frocks", "price": 30, "qty": 20},
    {"id": 3, "name": "Jeans", "price": 70, "qty": 20},
]
def store(request):
    return render(request, "store.html", {"products": PRODUCTS})

# def add_to_cart(request, id):
#     cart = request.session.get('cart', [])
 
#     # find product
#     product = next((p for p in PRODUCTS if p["id"] == id), None)
 
#     if product:
#         cart.append(product)
 
#     request.session['cart'] = cart
 
#     return redirect('store')

def add_to_cart(request, id):
    cart = request.session.get('cart', [])

    product = next((p for p in PRODUCTS if p["id"] == id), None)

    if product and product["qty"] > 0:
        cart.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"]
        })

        # reduce stock
        product["qty"] -= 1

    request.session['cart'] = cart
    return redirect('store')

from django.shortcuts import render
 
# def cart(request):
#     cart = request.session.get('cart', [])
#     return render(request, "cart.html", {"cart": cart})

def cart(request):
    cart = request.session.get('cart', [])

    grouped = {}

    for item in cart:
        item_id = item["id"]

        if item_id in grouped:
            grouped[item_id]["qty"] += 1
        else:
            grouped[item_id] = {
                "id": item_id,
                "name": item["name"],
                "price": item["price"],
                "qty": 1
            }

    # ✅ FIX TOTAL PER ITEM
    for item in grouped.values():
        item["total"] = item["price"] * item["qty"]

    # ✅ GRAND TOTAL
    total = sum(item["total"] for item in grouped.values())

    return render(request, "cart.html", {
        "cart": grouped,
        "total": total
    })

from django.shortcuts import redirect
 
def place_order(request):
    if request.method == "POST":
        cart = request.session.get('cart', [])
 
        if not cart:
            return redirect('cart')
 
        orders = request.session.get('orders', [])
        orders.append(cart)
 
        request.session['orders'] = orders
        request.session['cart'] = []
 
        return redirect('orders')

def orders(request):
    orders = request.session.get('orders', [])
    return render(request, "orders.html", {"orders": orders})

def checkout(request):
    cart = request.session.get('cart', [])
 
    total = sum(item['price'] for item in cart)
 
    return render(request, "checkout.html", {
        "cart": cart,
        "total": total
    })

def increment_cart(request, id):
    cart = request.session.get('cart', [])

    product = next((p for p in PRODUCTS if p["id"] == id), None)

    if product and product["qty"] > 0:
        cart.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"]
        })

        product["qty"] -= 1

    request.session['cart'] = cart
    return redirect('cart')

def decrement_cart(request, id):
    cart = request.session.get('cart', [])

    # remove ONE item from cart
    for item in cart:
        if item["id"] == id:
            cart.remove(item)

            # restore stock
            product = next((p for p in PRODUCTS if p["id"] == id), None)
            if product:
                product["qty"] += 1

            break

    request.session['cart'] = cart
    return redirect('cart')

def delete_from_cart(request, id):
    cart = request.session.get('cart', [])

    new_cart = []

    for item in cart:
        if item["id"] != id:
            new_cart.append(item)

    request.session['cart'] = new_cart

    return redirect('cart')


def product_list(request):
    # This replaces the "SELECT * FROM users_oracle" query!
    all_products = Product.objects.all() 
    return render(request, 'your_template.html', {'products': all_products})

from django.shortcuts import render
from .models import Product  # This is the model we just created

def product_dashboard(request):
    # This is like running 'SELECT * FROM users_oracle'
    items = Product.objects.all() 
    
    # We pass the 'items' to the HTML file inside a dictionary
    return render(request, 'model.html', {'products': items})

from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer

#This view automatically handles GET (list) and POST (create)
class ProductListAPI(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# from rest_framework import viewsets

# class ProductViewSet(viewsets.ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

# 2. READ (Single), UPDATE, and DELETE
class ProductDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'product_id' # Tells Django to use your Oracle PK
    lookup_url_kwarg = 'product_id'

    



