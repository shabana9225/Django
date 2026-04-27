from django.urls import include, path
from . import views
from .views import store,add_to_cart,cart,orders,place_order

urlpatterns = [
    #path('', home),
    path('', store, name='store'),
    path('add/<int:id>/', add_to_cart, name='add_to_cart'),
    path('', views.store, name='store'),
    path('cart/', views.cart, name='cart'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('place-order/', place_order, name='place_order'),
    path('orders/', orders, name='orders'),
    path('cart/inc/<int:id>/', views.increment_cart, name='increment_cart'),
    path('cart/dec/<int:id>/', views.decrement_cart, name='decrement_cart'),
    path('cart/delete/<int:id>/', views.delete_from_cart, name='delete_from_cart'),
    path('dashboard/', views.product_dashboard, name='dashboard'),
    path('api/products/', views.ProductListAPI.as_view(), name='product_api'),
    path('api/products/<int:product_id>/', views.ProductDetailAPI.as_view()),
]

from django.contrib.auth import views as auth_views
 
urlpatterns += [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('orders/', views.orders, name='orders'),
]

# from rest_framework.routers import DefaultRouter
# from .views import ProductViewSet

# router = DefaultRouter()
# router.register(r'products', ProductViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
# ]