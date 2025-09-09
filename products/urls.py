from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('homepage/', views.homepage, name='homepage'),
    path('products/', views.shop_products, name='products'),
    path('offers/', views.offers, name='offers'),
    path('faq/', views.faq, name='faq'),
    path('return_policy/', views.return_policy, name='return_policy'),
    path('contact_us/', views.contact_us, name='contact_us'),
    path('shop_products/', views.shop_products, name='shop_products'),
    path('cart/', views.cart, name='cart'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove_from_cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('shop_goal/', views.shop_goal, name='shop_goal'),
   
]